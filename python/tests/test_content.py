"""The content version: a later version can append options to any pool and an earlier one never
sees them.

The mechanism test is generic. It finds every pool the lore draws from (the pools the script
``count_lore_variants`` lists, the pools its traced run names, and every dice table and list of
``tables``), appends fake options of a version later than the newest to all of them, and checks that
content 1 and the newest content give byte-identical settlements (every type, many seeds, the map profiles and a whole-world run) while
content 2 can show the fake options. A pool that is read without ``visible`` changes the output
of content 1 and fails the test, with its name.
"""

import dataclasses
import importlib
import importlib.util
import json
import re
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest
from support import profile_of

from fantasy_lore import EnclaveGenerator, SettlementType, content, tables
from fantasy_lore.cli import main
from fantasy_lore.dice import DiceRoller
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.faction_goals import NEW_KINDS
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.world_run import run_world

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "count_lore_variants.py"
spec = importlib.util.spec_from_file_location("count_lore_variants_for_content", SCRIPT)
assert spec and spec.loader
script = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = script
spec.loader.exec_module(script)

WHOLE = Path(__file__).parent / "data" / "whole"
NEWEST = content.CONTENT_VERSION  # the newest real version; the fakes of the tests are one later
FAKE = NEWEST + 1
SEEDS = range(1, 13)
MAPS = ("underhill", "moonlight", "greenway_wharf")


@pytest.fixture(autouse=True)
def _the_version_is_restored():
    saved = content.CONTENT_VERSION, content._newest
    yield
    content.CONTENT_VERSION, content._newest = saved


# -- the API -------------------------------------------------------------------------------------


def test_the_latest_version_is_nineteen_and_version_one_is_still_the_first_release():
    assert content.CONTENT_VERSION == 19
    settlement = EnclaveGenerator().generate_settlement(SettlementType.CITY, seed=3)
    assert settlement.content == 19
    assert settlement_to_dict(settlement)["content"] == 19
    old = EnclaveGenerator().generate_settlement(SettlementType.CITY, seed=3, content=1)
    assert old.content == 1 and settlement_to_dict(old)["content"] == 1


@pytest.mark.parametrize("bad", [0, -1, 20, 99])
def test_a_version_that_does_not_exist_is_an_error_with_a_clear_message(bad):
    with pytest.raises(content.ContentVersionError, match=f"content version {bad} does not exist"):
        EnclaveGenerator().generate_settlement(SettlementType.VILLAGE, seed=1, content=bad)
    with pytest.raises(ValueError, match="choose a number from 1 to 19"):
        EnclaveGenerator().generate_multiple(2, seed=1, content=bad)


@pytest.mark.parametrize("bad", [1.5, "1", True])
def test_a_version_must_be_a_whole_number(bad):
    with pytest.raises(content.ContentVersionError, match="whole number"):
        content.check_content(bad)


def test_the_default_is_the_latest_and_a_block_chooses_a_version():
    assert content.current() == content.latest()
    with content.using_content(1):
        assert content.current() == 1
        with content.using_content(None):  # no change
            assert content.current() == 1
    assert content.current() == content.latest()
    with pytest.raises(content.ContentVersionError), content.using_content(20):
        pass


def test_asking_for_the_latest_version_is_the_default_and_version_one_is_another_text():
    system = EnclaveGenerator()
    differ = 0
    for kind in SettlementType:
        plain = settlement_to_dict(system.generate_settlement(kind, seed=5))
        asked = settlement_to_dict(
            system.generate_settlement(kind, seed=5, content=content.CONTENT_VERSION)
        )
        mid = settlement_to_dict(system.generate_settlement(kind, seed=5, content=2))
        old = settlement_to_dict(system.generate_settlement(kind, seed=5, content=1))
        assert plain == asked
        differ += plain != old and plain != mid and mid != old
    assert differ == len(SettlementType)


def test_the_city_profile_does_not_carry_the_version():
    """A profile is the map; the version is the reader's choice, so it is in no profile."""
    profile = profile_of("underhill")
    assert "content" not in dataclasses.asdict(profile)
    assert "content" not in json.dumps(
        json.loads(
            (Path(__file__).parents[2] / "data" / "city_profiles" / "underhill.json").read_text(
                "utf-8"
            )
        )
    )
    system = EnclaveGenerator()
    first = system.generate_settlement(profile=profile, content=1)
    assert first.content == 1


def test_a_marked_option_keeps_its_value_and_states_its_version():
    pair = content.added(2, ("traits en", "traits es"))
    assert pair == ("traits en", "traits es") and content.since(pair) == 2
    word = content.added(3, "word")
    assert word == "word" and content.since(word) == 3 and content.since("plain") == 1
    with pytest.raises(content.ContentVersionError):
        content.added(1, "version one is the first release")
    with pytest.raises(TypeError):
        content.added(2, 5)


@contextmanager
def _version_two() -> Iterator[None]:
    saved = content.CONTENT_VERSION, content._newest
    content.CONTENT_VERSION = 2
    try:
        yield
    finally:
        content.CONTENT_VERSION, content._newest = saved


def test_visible_hides_later_options_and_returns_the_pool_itself_when_nothing_is_hidden():
    with _version_two():
        pool = ["a", "b", content.added(2, "c"), content.added(3, "d")]
        assert content.visible(pool, 1) == ["a", "b"]
        assert content.visible(pool, 2) == ["a", "b", "c"]
        assert content.visible(pool, 3) == pool
        plain = ["a", "b"]
        assert content.visible(plain, 1) is plain
        assert content.visible(plain, 2) is plain


def test_counted_uses_the_length_the_version_sees_not_a_literal():
    with _version_two():
        frames = ["x", "y", "z", content.added(2, "w")]
        assert [content.counted(frames, n, 1) for n in range(6)] == ["x", "y", "z", "x", "y", "z"]
        assert [content.counted(frames, n, 2) for n in range(5)] == ["x", "y", "z", "w", "x"]


def test_the_die_of_a_table_is_the_top_roll_of_what_the_version_sees():
    with _version_two():
        table = [(5, "low"), (10, "high"), content.added(2, (12, "higher"))]
        assert content.top(table, 1) == 10 and content.top(table, 2) == 12
        assert {DiceRoller(seed=n).roll_on(table) for n in range(300)} == {"low", "high", "higher"}
        with content.using_content(1):
            assert {DiceRoller(seed=n).roll_on(table) for n in range(300)} == {"low", "high"}


# -- the CLI -------------------------------------------------------------------------------------


def test_cli_content_option(capsys):
    assert main(["generate", "-t", "village", "-s", "4", "--content", "1", "-f", "json"]) == 0
    assert json.loads(capsys.readouterr().out)["content"] == 1
    assert main(["generate", "-t", "village", "-s", "4", "--lang", "es"]) == 0
    assert "Contenido:" in capsys.readouterr().out
    assert main(["generate", "-t", "village", "-s", "4"]) == 0
    assert "Content:" in capsys.readouterr().out


@pytest.mark.parametrize("command", [["generate"], ["world", str(WHOLE), "-o", "unused"]])
@pytest.mark.parametrize("bad", ["0", "20", "-3", "one", "1.5"])
def test_cli_rejects_a_version_that_does_not_exist(capsys, command, bad):
    assert main([*command, "--content", bad]) == 2
    error = capsys.readouterr().err
    assert "--content" in error and ("does not exist" in error or "whole number" in error)


def test_cli_world_accepts_content(tmp_path, capsys):
    out = tmp_path / "w"
    assert main(["world", str(WHOLE), "-o", str(out), "-f", "json", "--content", "1"]) == 0
    capsys.readouterr()
    pages = [p for p in out.glob("*.json") if p.stem != "index"]
    assert pages and all(json.loads(p.read_text("utf-8"))["content"] == 1 for p in pages)


def test_run_world_rejects_a_version_that_does_not_exist(tmp_path):
    with pytest.raises(content.ContentVersionError):
        run_world(WHOLE, tmp_path / "w", content=20, say=lambda _line: None)
    assert not (tmp_path / "w").exists()


# -- the pools -----------------------------------------------------------------------------------

MARK = "zfk"


@dataclass
class Slot:
    """One pool: where it is held, and how to read and replace it."""

    name: str
    holder: Any
    key: Any  # attribute name, dict key or list index
    twin: str = ""  # the other language of a counted frame, extended with the same count

    def get(self) -> Any:
        if isinstance(self.holder, (dict, list)):
            return self.holder[self.key]
        return getattr(self.holder, self.key)

    def put(self, value: Any) -> None:
        if isinstance(self.holder, (dict, list)):
            self.holder[self.key] = value
        elif dataclasses.is_dataclass(self.holder):
            object.__setattr__(self.holder, self.key, value)  # frozen dataclasses
        else:
            setattr(self.holder, self.key, value)


def _module(name: str) -> Any:
    return importlib.import_module(f"fantasy_lore.{name}")


def _walk(path: str) -> list[Slot]:
    """The pools a name of the traced run stands for (``faction_goals.GOALS[*]``,
    ``names.THEMES[*].prefixes``, ``hook_general.GENERAL.variants``...)."""
    module_name, _, rest = path.partition(".")
    found: list[tuple[Any, Any, Any]] = [(None, None, _module(module_name))]  # holder, key, value
    for step in rest.split("."):
        attr = step.removesuffix("[*]")
        following: list[tuple[Any, Any, Any]] = []
        for _holder, _key, value in found:
            for target in value if isinstance(value, (list, tuple)) else [value]:
                if target is None:
                    continue
                held = getattr(target, attr)
                if step.endswith("[*]"):
                    following += [(held, k, v) for k, v in held.items()]
                else:
                    following.append((target, attr, held))
        found = following
    return [
        Slot(path, holder, key)
        for holder, key, value in found
        if isinstance(value, (list, tuple)) and value
    ]


def pool_slots() -> list[Slot]:
    """Every pool, found from the script: its list of pools, the pools its traced run names and
    all the dice tables and lists of ``tables``."""
    found: dict[int, Slot] = {}

    def add(slot: Slot) -> None:
        found.setdefault(id(slot.get()), slot)

    for pool in script.pools():
        module = _module(pool.module)
        if pool.shape in ("pairs", "strings"):
            add(Slot(f"{pool.module}.{pool.attr}", module, pool.attr))
        elif pool.shape in ("keyed", "wordings"):
            table = getattr(module, pool.attr)
            for key in table:
                add(Slot(f"{pool.module}.{pool.attr}[{script._key(key)}]", table, key))
        elif pool.shape == "lists":
            twin = pool.attr.replace("_EN", "_ES")
            slot = Slot(f"{pool.module}.{pool.attr}", module, pool.attr, twin)
            add(slot)
            found.setdefault(id(getattr(module, twin)), Slot(f"{pool.module}.{twin}", module, twin))
        elif pool.shape == "hooks":
            add(Slot(f"{pool.module}.{pool.attr}", module, pool.attr))
    run = script.run_mixed(120, 1, list(SettlementType))
    for _where, _kind, _stream, name in run.sites:
        if name and not name.startswith("tables.") and not name.startswith("hook_"):
            for slot in _walk(name):
                add(slot)
    hooks = _module("hooks")
    add(Slot("hooks.CATALOG", hooks, "CATALOG"))
    for template in hooks.CATALOG:
        add(Slot(f"hooks.CATALOG[{template.key}].variants", template, "variants"))
    for template in _module("hook_society_catalog").TEMPLATES:
        add(Slot(f"hook_society_catalog.TEMPLATES[{template.key}].variants", template, "variants"))
    for name, value in vars(tables).items():
        if isinstance(value, list) and value and not name.startswith("_"):
            add(Slot(f"tables.{name}", tables, name))
    return list(found.values())


def _is_dice_table(options: Any) -> bool:
    return bool(options) and all(
        isinstance(o, tuple) and o and isinstance(o[0], int) and not isinstance(o[0], bool)
        for o in options
    )


def _fake(option: Any, tag: str) -> Any:
    """A different option of the same shape, whose text says which pool it is a fake of."""
    if isinstance(option, str):
        return f"{tag} {option}"
    if isinstance(option, tuple):
        # a word on its own in a row (a theme, a kind of person) is a key that other code reads
        return tuple(
            part if isinstance(part, str) and " " not in part else _fake(part, tag)
            for part in option
        )
    if dataclasses.is_dataclass(option) and not isinstance(option, type):
        if isinstance(option, content_types()["hook"]):
            return dataclasses.replace(
                option,
                key=f"{tag}_{option.key}",
                variants=tuple(_fake(v, tag) for v in option.variants),
            )
        if isinstance(option, content_types()["society"]):
            return dataclasses.replace(
                option,
                key=f"{tag}_{option.key}",
                variants=tuple(_fake(v, tag) for v in option.variants),
            )
        changes = {
            f.name: _fake(getattr(option, f.name), tag)
            for f in dataclasses.fields(option)
            if f.name != "since" and isinstance(getattr(option, f.name), (str, tuple))
        }
        return dataclasses.replace(option, **changes)
    return option


def content_types() -> dict[str, type]:
    from fantasy_lore.hook_society import SocietyTemplate
    from fantasy_lore.hook_types import HookTemplate

    return {"hook": HookTemplate, "society": SocietyTemplate}


def _many(options: Any) -> int:
    return max(3, len(options))


class Fakes:
    """Fakes of a later version appended to pools, and the way to take them out again."""

    def __init__(self, slots: list[Slot]) -> None:
        self.slots = slots
        self.tags: dict[str, str] = {}
        self.dice: dict[str, tuple[Any, int, int]] = {}
        self.sized: dict[str, tuple[Any, int, int]] = {}
        self._undo: list[Callable[[], None]] = []

    def apply(self) -> None:
        names = {id(s.get()): s.name for s in self.slots}
        counts: dict[str, int] = {}
        for index, slot in enumerate(self.slots):
            options = slot.get()
            tag = f"{MARK}{index}x"
            self.tags[slot.name] = tag
            if slot.twin:  # the twin of a counted frame gets as many, so the frames stay in step
                counts[slot.twin] = _many(options)
            extra = counts.get(slot.name, _many(options))
            if slot.name.startswith("tables.") and _is_dice_table(options):
                old_top = max(o[0] for o in options)
                rows = [(old_top + 1 + k, options[-1][1]) for k in range(2)]
                new = [content.added(FAKE, row) for row in rows]
                self.dice[slot.name] = (slot, old_top, 2)
            elif slot.name.startswith("tables.") and isinstance(options[0], str):
                # a label of the settlement: the tables that read it know only real labels
                new = [content.added(FAKE, options[k % len(options)]) for k in range(extra)]
                self.sized[slot.name] = (slot, len(options), extra)
            else:
                new = [
                    content.added(FAKE, _fake(options[k % len(options)], tag)) for k in range(extra)
                ]
            self._extend(slot, new, names)

    def _extend(self, slot: Slot, new: list[Any], names: dict[int, str]) -> None:
        options = slot.get()
        if isinstance(options, list):
            size = len(options)
            options.extend(new)
            self._undo.append(
                lambda options=options, size=size: options.__delitem__(slice(size, None))
            )
            return
        grown = (*options, *new)
        # every module that imported the tuple by name sees the longer one
        holders = [slot]
        for module in list(sys.modules.values()):
            if getattr(module, "__name__", "").startswith("fantasy_lore"):
                holders += [
                    Slot(slot.name, module, attr)
                    for attr, value in list(vars(module).items())
                    if value is options and not (module is slot.holder and attr == slot.key)
                ]
        for holder in holders:
            holder.put(grown)
        self._undo.append(
            lambda holders=holders, options=options: [h.put(options) for h in holders]
        )

    def restore(self) -> None:
        while self._undo:
            self._undo.pop()()


@contextmanager
def fake_options(slots: list[Slot]) -> Iterator[Fakes]:
    saved = content.CONTENT_VERSION, content._newest
    fakes = Fakes(slots)
    fakes.apply()
    content.CONTENT_VERSION = FAKE
    try:
        yield fakes
    finally:
        fakes.restore()
        content.CONTENT_VERSION, content._newest = saved


@pytest.fixture(scope="module")
def slots() -> list[Slot]:
    return pool_slots()


# What the settlements look like: every type, many seeds, the three map profiles and a whole world


def panel(version: int) -> dict[str, str]:
    system = EnclaveGenerator()
    out: dict[str, str] = {}
    for kind in SettlementType:
        for seed in SEEDS:
            s = system.generate_settlement(kind, seed=seed, content=version)
            out[f"{kind.name}-{seed}"] = json.dumps(settlement_to_dict(s), ensure_ascii=False)
            out[f"{kind.name}-{seed}-full"] = settlement_full(s, Language.EN)
    for name in MAPS:
        profile = profile_of(name)
        for seed in (None, 7):
            s = system.generate_settlement(
                profile=profile, seed=seed, content=version, coherent=True
            )
            out[f"{name}-{seed}"] = json.dumps(settlement_to_dict(s), ensure_ascii=False)
    for seed in range(40, 46):
        s = system.generate_settlement(
            SettlementType.VILLAGE, seed=seed, content=version, census=True
        )
        out[f"census-{seed}"] = json.dumps(settlement_to_dict(s), ensure_ascii=False)
    return out


def world(version: int, folder: Path) -> dict[str, str]:
    run_world(WHOLE, folder, fmt="json", content=version, say=lambda _line: None)
    return {p.name: p.read_text("utf-8") for p in sorted(folder.glob("*.json"))}


def differing(a: dict[str, str], b: dict[str, str]) -> list[str]:
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def test_the_pools_found_are_the_pools_the_lore_draws_from(slots):
    names = {s.name for s in slots}
    assert len(slots) > 150
    for must in (
        "society_traits.TRAITS",
        "society_wants.SECRETS",
        "tables.CITY_LOCATION",
        "tables.CITY_SHOPS",
        "hooks.CATALOG",
        "faction_goals.GOALS[guild]",
        "relation_reasons.REASONS[alliance/pp]",
        "world_ties_text.WORDINGS[cousins]",
        "society_lore.OPENINGS_EN",
        "society_lore.OPENINGS_ES",
        "places_names.NAMES[tavern]",
        "names.STEMS",
        "district_lore.BODIES[mixed/Moderate]",
    ):
        assert must in names, must
    assert all(not isinstance(s.get(), str) for s in slots)


def test_content_one_is_byte_identical_with_fake_options_of_a_later_version(slots, tmp_path):
    before = panel(1)
    before_world = world(1, tmp_path / "before")
    before_newest = panel(NEWEST)
    with fake_options(slots):
        after = panel(1)
        after_world = world(1, tmp_path / "after")
        after_newest = panel(NEWEST)
        assert content._newest == FAKE
    assert differing(before, after) == []
    assert differing(before_world, after_world) == []
    assert differing(before_newest, after_newest) == []  # a later version moves no earlier one


def _escaping_pools(slots: list[Slot], baseline: dict[str, str]) -> list[str]:
    """The pools whose fake options change content 1: they are read without the filter."""
    culprits = []
    for slot in slots:
        with fake_options([slot]):
            try:
                changed = panel(1) != baseline
            except Exception:  # a fake read where only real options are known: also an escape
                changed = True
            if changed:
                culprits.append(slot.name)
    return culprits


def test_a_pool_that_escapes_the_filter_is_named(slots, monkeypatch):
    """The generic test is able to fail: take the filter away from one pool and it is named."""
    target = next(s for s in slots if s.name == "society_wants.SECRETS")
    baseline = panel(1)
    original = content.visible

    def leaky(options, version=None):
        if options is target.get():
            return options
        return original(options, version)

    monkeypatch.setattr("fantasy_lore.society.visible", leaky)
    assert _escaping_pools([target], baseline) == ["society_wants.SECRETS"]


def test_content_two_can_show_the_fake_options(slots, tmp_path):
    with fake_options(slots) as fakes:
        text = "\n".join(panel(FAKE).values()) + "\n".join(world(FAKE, tmp_path / "w").values())
        text = text.lower()
        # a die as large as the table says
        for name, (slot, old_top, extra) in fakes.dice.items():
            assert content.top(slot.get(), 1) == old_top, name
            assert content.top(slot.get(), FAKE) == old_top + extra, name
        for name, (slot, size, extra) in fakes.sized.items():
            assert len(content.visible(slot.get(), 1)) == size, name
            assert len(content.visible(slot.get(), FAKE)) == size + extra, name
        shown = {name for name, tag in fakes.tags.items() if tag.lower() in text}
        markable = set(fakes.tags) - set(fakes.dice) - set(fakes.sized)
    # one pool of each kind shows its fake option, and so do most of the others
    for must in (
        "society_traits.TRAITS",
        "society_wants.SECRETS",
        "society_traits.ROLE_TRAITS[ruler]",
        "society_family.SURNAMES",
        "society_lore.OPENINGS_EN",
        "society_lore.WANT_ES",
        "faction_goals.GOALS[guild]",
        "faction_names.NAMES[guild]",
        "relation_reasons.REASONS[alliance/pp]",
        "places_text.TRAITS[tavern]",
        "places_names.NAMES[tavern]",
        "hooks.CATALOG",
        "hook_society_catalog.TEMPLATES",
    ):
        assert must in shown, must
    assert any(n.startswith("world_ties_text.WORDINGS") for n in shown)
    assert any(n.startswith("society_roles.LEADERSHIP") for n in shown)
    assert len(shown) >= len(markable) * 0.4, sorted(markable - shown)


def test_every_pool_lists_its_versions_in_order_and_starts_in_version_one(slots):
    """Appending is the rule: what a version sees is always a prefix of the pool."""
    for slot in slots:
        versions = [content.since(option) for option in slot.get()]
        assert versions == sorted(versions), slot.name
        # the variants of a template that a later version added start in that version
        start = content.since(slot.holder) if dataclasses.is_dataclass(slot.holder) else 1
        if re.match(r"faction_goals\.(GOALS|METHODS)\[(\w+)\]", slot.name):
            kind = slot.name.split("[")[1].rstrip("]")
            start = 10 if kind in NEW_KINDS else 1  # a kind of version 10 has no older option
        if slot.name.startswith("festivals."):
            start = 18  # the section of version 18 has no option of an older version
        assert versions[0] == start, slot.name
        assert max(versions) <= content.CONTENT_VERSION, slot.name


def test_content_one_still_has_no_fake_after_the_test_took_them_out(slots):
    # the names of version 14 are plain strings (``society_names.pool_for``), not ``added(...)``, and
    # versions 15 and 16 read their words through tables of agreement: none is an ``added`` option
    assert content.CONTENT_VERSION == NEWEST and content._newest in range(NEWEST - 3, NEWEST + 1)
    assert MARK not in "\n".join(panel(1).values()).lower()
    assert MARK not in "\n".join(panel(NEWEST).values()).lower()
