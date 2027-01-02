"""A whole world, or one state of it, at once: the settlements and an index written to a folder.

``fantasy-lore world DIR --output OUT`` reads the profiles that ``fantasy-city world --profiles``
wrote and writes one file per burg and an index. It goes in two passes, and never holds more than
one finished page in memory:

1. every settlement is generated exactly as it would be alone, and what the ties need of it (its
   people and factions) is kept;
2. each settlement is generated again (the same seed gives the same settlement), the ties with its
   neighbours that are in the run are added, and its page is written to disk.

The ties come from a plan made from the profiles alone, so one state and the whole world give the
same ties for a pair of towns that are in both runs (``world.ties``). A profile that does not read
or does not generate is reported and skipped, and the run ends with status 1.

Safety: a file name is the profile's own ``<id>-<slug>`` when that is safe, or one made here from
the id and an ASCII slug, never a path built from a name of the map; nothing is written outside the
output folder; a folder that is not empty is refused unless ``force`` is given, and even then
nothing in it is deleted (a file of the same name is overwritten, a link or a folder is not).
"""

import re
import sys
import unicodedata
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path

from ..city_profile import CityProfile, ProfileError, load_city_profile
from ..enclave import EnclaveGenerator, settlement_to_dict
from ..formatting import settlement_report
from ..i18n import Language, translate
from ..legends import WanderEntry, using_world, wander, wanderers, world_key
from ..models import Settlement
from ..trade import partner_ids
from .pages import (
    INDEX_STEM,
    Link,
    Record,
    file_name,
    group_records,
    html_index,
    html_page,
    json_index,
    json_page,
    markdown_index,
    markdown_page,
    nearby_links,
    partner_links,
)
from .province_pages import province_page, province_stems, province_views
from .provinces import RULERS, Civic, Ruler
from .state_pages import index_links, state_page, state_views
from .ties import Plan, PlanEntry, Town, make_plan, make_town, ties_of

FORMATS = ("html", "markdown", "json")

# The shape of a safe file name: the burg's id, then ASCII words joined by hyphens
SAFE_STEM = re.compile(r"[0-9]{1,9}(?:-[a-z0-9]+)+")

MAX_STEM = 60


class RunError(Exception):
    """A problem with the whole run (not with one profile); ``code`` is the exit status."""

    def __init__(self, message: str, code: int = 1) -> None:
        super().__init__(message)
        self.code = code


@dataclass
class Entry:
    """One profile of the folder."""

    id: int
    stem: str
    source: Path
    profile: CityProfile


@dataclass
class Result:
    """What a run did."""

    written: int = 0
    skipped: int = 0
    errors: int = 0
    ties: int = 0


def slug(name: str) -> str:
    """An ASCII slug of a name, at most 40 characters; ``burg`` when nothing is left."""
    text = unicodedata.normalize("NFKD", name)
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40].strip("-")
    return text or "burg"


def safe_stem(profile_stem: str, burg_id: int, name: str, taken: set[str]) -> str:
    """The profile's own ``<id>-<slug>`` when it is safe, else one made from the id and the name;
    never one that is taken (``-2``, ``-3``...)."""
    stem = (
        profile_stem if SAFE_STEM.fullmatch(profile_stem) and len(profile_stem) <= MAX_STEM else ""
    )
    if not stem:
        stem = f"{burg_id}-{slug(name)}"
    candidate, n = stem, 1
    while candidate in taken:
        n += 1
        candidate = f"{stem}-{n}"
    taken.add(candidate)
    return candidate


def burg_id_of(profile: CityProfile, path: Path, spare: int) -> int:
    """The burg's id: the world block's, else the number a file name starts with, else ``spare``."""
    if profile.world is not None and profile.world.id is not None:
        return profile.world.id
    match = re.match(r"([0-9]{1,9})(?:-|$)", path.stem)
    return int(match.group(1)) if match else spare


def load_entries(folder: Path, say: Callable[[str], None]) -> tuple[list[Entry], int]:
    """Every profile of a folder, in file-name order; a broken one is reported and left out.
    Returns the entries and the number of problems."""
    if not folder.is_dir():
        raise RunError(f"{folder} is not a folder of profiles", 2)
    files = sorted(
        (p for p in folder.iterdir() if p.suffix == ".json" and p.is_file()), key=lambda p: p.name
    )
    if not files:
        raise RunError(f"no profile (*.json) in {folder}", 2)
    loaded: list[tuple[Path, CityProfile | ProfileError]] = []
    for path in files:
        try:
            loaded.append((path, load_city_profile(path)))
        except ProfileError as exc:
            loaded.append((path, exc))
    return make_entries(loaded, say)


def make_entries(
    loaded: Iterable[tuple[Path, CityProfile | ProfileError]], say: Callable[[str], None]
) -> tuple[list[Entry], int]:
    """The entries of profiles that were read (``Path`` is the file name each came from, which
    gives the stem of its page); one that did not read, or whose burg id repeats, is reported and
    left out. Returns the entries and the number of problems."""
    entries: list[Entry] = []
    seen: dict[int, Path] = {}
    taken: set[str] = {INDEX_STEM}
    problems = 0
    spare = 1_000_000_000
    for path, profile in loaded:
        if isinstance(profile, ProfileError):
            say(f"Error: {path.name}: {profile}")
            problems += 1
            continue
        burg_id = burg_id_of(profile, path, spare)
        spare += 1
        if burg_id in seen:
            say(f"Error: {path.name}: burg id {burg_id} is also in {seen[burg_id].name}")
            problems += 1
            continue
        seen[burg_id] = path
        stem = safe_stem(path.stem, burg_id, profile.name, taken)
        entries.append(Entry(burg_id, stem, path, profile))
    return entries, problems


def in_state(entry: Entry, wanted: str) -> bool:
    world = entry.profile.world
    if world is None or world.state is None:
        return False
    names = {world.state.name.casefold()}
    if world.state.full_name:
        names.add(world.state.full_name.casefold())
    return wanted.strip().casefold() in names


def state_names(entries: list[Entry]) -> list[str]:
    names = {
        e.profile.world.state.name
        for e in entries
        if e.profile.world is not None and e.profile.world.state is not None
    }
    return sorted(names, key=str.casefold)


def prepare_output(out: Path, force: bool) -> None:
    """Create the folder, or check that it can be used; nothing is ever deleted."""
    if out.exists():
        if not out.is_dir():
            raise RunError(f"{out} exists and is not a folder", 2)
        if any(out.iterdir()) and not force:
            raise RunError(
                f"the output folder {out} is not empty: choose another, or use --force to write "
                "into it (nothing in it is deleted)",
                2,
            )
    else:
        out.mkdir(parents=True)


def write_file(out: Path, name: str, text: str) -> None:
    """Write a page into the output folder; refuses a name that would leave it and never follows a
    link or replaces a folder."""
    target = out / name
    if target.parent.resolve() != out.resolve() or Path(name).name != name:
        raise RunError(f"refusing to write outside the output folder: {name}")
    if target.is_symlink() or target.is_dir():
        raise RunError(f"refusing to write over {name}: it is a link or a folder")
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def generate(
    generator: EnclaveGenerator,
    entry: Entry,
    coherent: bool,
    key: str | None = None,
) -> Settlement:
    """The settlement of an entry; its legends belong to the world with this ``key``."""
    with using_world(key, entry.id):
        return generator.generate_settlement(profile=entry.profile, coherent=coherent)


class Legends:
    """What the legends of a world need, from the profiles alone: the key of the world and the
    burgs that tell a wandering legend, each with the burgs it may have the story from."""

    def __init__(self, entries: list[Entry]) -> None:
        self.key = world_key([(e.id, e.profile.seed) for e in entries])
        self.wanderers = wanderers(self.key, [_wander_entry(e) for e in entries])

    def tell(self, settlement: Settlement, burg: int, towns: dict[int, Town]) -> None:
        """Make the legend of ``burg`` a wandering one, when the burg is one that wanders and a
        burg it takes the story from is in ``towns``."""
        sources = [
            (towns[i].name, towns[i].legends) for i in self.wanderers.get(burg, ()) if i in towns
        ]
        if sources:
            wander(settlement, sources)


def _wander_entry(entry: Entry) -> WanderEntry:
    world = entry.profile.world
    state = world.state.name if world is not None and world.state is not None else None
    nearby = tuple(n.id for n in world.nearby) if world is not None else ()
    return WanderEntry(entry.id, state, nearby)


def _progress(say: Callable[[str], None], label: str, number: int, total: int) -> None:
    if number == 1 or number == total or number % 50 == 0:
        say(f"{label}: {number}/{total}")


def plan_of(entries: list[Entry]) -> Plan:
    """The plan of the ties, made from the profiles of every entry."""
    return make_plan(
        [
            PlanEntry(
                e.id,
                e.profile.seed,
                tuple(n.id for n in e.profile.world.nearby) if e.profile.world else (),
            )
            for e in entries
        ]
    )


def record_of(entry: Entry, settlement: Settlement, language: Language) -> Record:
    """What the index and the nearby links say of a generated settlement."""
    return Record(
        entry.id,
        entry.stem,
        settlement.name,
        settlement.settlement_type.value,
        type_word(settlement, language),
        entry.profile.population,
        settlement.world,
        settlement.history.founded_year if settlement.history is not None else None,
        civic_of(settlement),
    )


def civic_of(settlement: Settlement) -> Civic:
    """What the page of a province reads of a sheet: wealth, crime and who rules."""
    ruler = None
    for role in RULERS:
        found = next((p for p in settlement.society.people if p.role == role), None)
        if found is not None:
            ruler = Ruler(found.name, found.gender, found.profession)
            break
    return Civic(settlement.wealth.label, settlement.crime_rate.label, ruler)


def run_world(
    folder: Path,
    out: Path,
    *,
    fmt: str = "html",
    language: Language = Language.EN,
    state: str | None = None,
    players: bool = False,
    coherent: bool = False,
    force: bool = False,
    say: Callable[[str], None] | None = None,
) -> Result:
    """Write the settlements of a folder of profiles and their index to ``out``.

    is written.
    """

    def tell(line: str) -> None:
        print(line, file=sys.stderr)

    say = say or tell
    entries, problems = load_entries(folder, say)
    chosen = [e for e in entries if state is None or in_state(e, state)]
    if state is not None and not chosen:
        known = ", ".join(state_names(entries)) or "none"
        raise RunError(f"no burg of a state named '{state}' (the states are: {known})", 2)
    prepare_output(out, force)

    # The plan reads the profiles alone, all of them: the same pairs whatever the run selects
    plan = plan_of(entries)
    result = Result(errors=problems)
    generator = EnclaveGenerator()
    legends = Legends(entries)

    # Pass 1: every settlement as it is alone; keep what the ties read
    towns: dict[int, Town] = {}
    records: dict[int, Record] = {}
    for number, entry in enumerate(chosen, 1):
        _progress(say, "generating", number, len(chosen))
        try:
            settlement = generate(generator, entry, coherent, legends.key)
        except Exception as exc:  # one burg must not stop the world
            say(f"Error: {entry.source.name}: {exc}")
            result.errors += 1
            result.skipped += 1
            continue
        towns[entry.id] = make_town(settlement, entry.id, plan)
        records[entry.id] = record_of(entry, settlement, language)

    # Pass 2: the ties, and each page written as soon as it is done
    done: list[Record] = []
    todo = [e for e in chosen if e.id in towns]
    for number, entry in enumerate(todo, 1):
        _progress(say, "writing", number, len(todo))
        try:
            settlement = generate(generator, entry, coherent, legends.key)
            settlement.ties = ties_of(towns[entry.id], towns, plan)
            legends.tell(settlement, entry.id, towns)
            links = nearby_links(records, settlement.world, language)
            links += partner_links(records, partner_ids(settlement.trade), entry.id)
            write_file(
                out,
                file_name(entry.stem, fmt),
                render_page(settlement, fmt, language, players, links),
            )
        except RunError:
            raise
        except Exception as exc:
            say(f"Error: {entry.source.name}: {exc}")
            result.errors += 1
            result.skipped += 1
            continue
        result.written += 1
        result.ties += len(settlement.ties)
        done.append(records[entry.id])

    if done:
        groups = group_records(done)
        views = state_views(groups, entries, language)
        pages = province_views(groups, entries, language, views)
        for province in pages.values():
            text = province_page(province, fmt, language, players)
            write_file(out, file_name(province.stem, fmt), text)
        for view in views.values():
            write_file(out, file_name(view.stem, fmt), state_page(view, fmt, language, players))
        index = {"html": html_index, "markdown": markdown_index, "json": json_index}[fmt]
        text = index(groups, language, state, index_links(views, language), province_stems(pages))
        write_file(out, file_name(INDEX_STEM, fmt), text)
    say(
        f"{result.written} settlements written to {out} with {result.ties} ties"
        + (f"; {result.skipped} skipped" if result.skipped else "")
    )
    return result


def burg_settlement(
    entries: list[Entry],
    burg_id: int,
    *,
    language: Language = Language.EN,
    state: str | None = None,
    coherent: bool = False,
) -> tuple[Settlement, list[Link]]:
    """The settlement of one burg, with its ties, and the links to its nearby burgs.

    Only the burg and the towns it has ties with are generated, so a world of hundreds of burgs
    costs a handful of settlements. The plan is made from every entry and the ties and the links to
    nearby burgs are those of the towns of the run (the ``state`` when it is given). Raises
    ``RunError`` for a burg that is not in the run or a state that has no burg, and
    """
    chosen = [e for e in entries if state is None or in_state(e, state)]
    if state is not None and not chosen:
        known = ", ".join(state_names(entries)) or "none"
        raise RunError(f"no burg of a state named '{state}' (the states are: {known})", 2)
    entry = next((e for e in chosen if e.id == burg_id), None)
    if entry is None:
        where = f" of the state '{state}'" if state is not None else ""
        raise RunError(f"no burg {burg_id}{where} in the world", 2)
    plan = plan_of(entries)
    generator = EnclaveGenerator()
    legends = Legends(entries)
    by_id = {e.id: e for e in chosen}
    needed = [entry] + [by_id[i] for i in plan.partners.get(entry.id, ()) if i in by_id]
    # a burg that tells a wandering legend needs the burgs it takes the story from
    needed += [by_id[i] for i in legends.wanderers.get(entry.id, ()) if i in by_id]
    towns: dict[int, Town] = {}
    for other in dict.fromkeys(e.id for e in needed):
        towns[other] = make_town(
            generate(generator, by_id[other], coherent, legends.key), other, plan
        )
    # A link says the stem and the name of a nearby burg, and a settlement is named as its profile
    records = {
        e.id: Record(e.id, e.stem, e.profile.name, "", "", e.profile.population, e.profile.world)
        for e in chosen
    }
    settlement = generate(generator, entry, coherent, legends.key)
    settlement.ties = ties_of(towns[entry.id], towns, plan)
    legends.tell(settlement, entry.id, towns)
    links = nearby_links(records, settlement.world, language)
    return settlement, links + partner_links(records, partner_ids(settlement.trade), entry.id)


def burg_page(
    entries: list[Entry],
    burg_id: int,
    *,
    fmt: str = "html",
    language: Language = Language.EN,
    state: str | None = None,
    players: bool = False,
    coherent: bool = False,
) -> str:
    """The text of the page that ``run_world`` writes for one burg, without running the world
    (see ``burg_settlement``), byte for byte."""
    settlement, links = burg_settlement(
        entries, burg_id, language=language, state=state, coherent=coherent
    )
    return render_page(settlement, fmt, language, players, links)


def type_word(settlement: Settlement, language: Language) -> str:
    """The settlement type as a word of the index: "City", "Trading post" / "Ciudad"."""
    if language is Language.ES:
        return translate(settlement.settlement_type.name, language)
    return settlement.settlement_type.value.replace("_", " ").capitalize()


def render_page(settlement: Settlement, fmt: str, language: Language, players: bool, links) -> str:
    """One settlement as the text of its file."""
    if fmt == "json":
        return json_page(settlement_to_dict(settlement, players=players), links)
    report = settlement_report(settlement, language, players=players)
    if fmt == "markdown":
        return markdown_page(report, language, links)
    return html_page(report, language, links)
