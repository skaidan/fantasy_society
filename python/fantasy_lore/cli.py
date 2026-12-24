"""Command-line interface: ``fantasy-lore [--data-dir PATH] <command>``."""

import argparse
import json
import logging
import sys
from collections.abc import Callable
from pathlib import Path

from .city_profile import CityProfile, ProfileError, load_city_profile, read_city_profile
from .content import ContentVersionError, check_content, latest
from .dice import seed_from_text
from .enclave import EnclaveGenerator
from .export import TREE_FORMATS, settlement_markdown, settlement_tree, settlements_html, write_tree
from .formatting import settlement_full, settlement_summary
from .hooks import lore_text
from .i18n import Language, both_languages
from .interactive import InteractiveSession
from .lore_library import LoreLibrary, Place, PlaceType, place_to_dict
from .models import Settlement, SettlementType
from .paths import lore_json
from .society_census import CensusError
from .world_export import export_world
from .world_run import RunError, run_world

FORMATS = ("summary", "full", "json", "lore", "markdown", "html")
# The formats that write a folder (see ``export.TREE_FORMATS``) are not for the web page
FOLDER_FORMATS = ("obsidian", "foundry")
WORLD_FORMATS = ("html", "markdown", "json", *FOLDER_FORMATS)
LANG_CHOICES = ("en", "es", "both")


class CliError(Exception):
    """A user-facing error: the message goes to stderr and ``code`` is the exit status."""

    def __init__(self, message: str, code: int = 1) -> None:
        super().__init__(message)
        self.code = code


def parse_settlement_type(text: str) -> SettlementType:
    """Case-insensitive lookup of a SettlementType by member name (CITY) or value (city)."""
    key = text.strip().lower().replace("-", "_")
    for settlement_type in SettlementType:
        if key in (settlement_type.name.lower(), settlement_type.value):
            return settlement_type
    valid = ", ".join(t.value for t in SettlementType)
    raise CliError(f"unknown settlement type '{text}'. Valid types: {valid}", 2)


def parse_place_type(text: str) -> PlaceType:
    try:
        return PlaceType(text.strip().lower())
    except ValueError:
        valid = ", ".join(t.value for t in PlaceType)
        raise CliError(f"unknown place type '{text}'. Valid types: {valid}", 2) from None


def _add_lang_option(parser: argparse.ArgumentParser, extra: str = "") -> None:
    parser.add_argument(
        "--lang",
        "-l",
        choices=LANG_CHOICES,
        default="both",
        help=f"language of the text: en, es or both (default: both){extra}",
    )


def _languages(choice: str) -> list[Language]:
    """The languages to print for a ``--lang`` value, English first."""
    return list(Language) if choice == "both" else [Language(choice)]


def _content_version(text: str) -> int:
    """``--content``: a whole number from 1 to the latest content version."""
    try:
        number = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"content version must be a whole number, not '{text}'"
        ) from None
    try:
        return check_content(number)
    except ContentVersionError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


_CONTENT_HELP = (
    "content version of the lore (default: the latest, {latest}); an older one gives the "
    "settlement that the same seed gave then, byte for byte"
)


def _non_empty_path(value: str) -> str:
    if not value.strip():
        raise argparse.ArgumentTypeError("must not be empty")
    return value


_DATA_DIR_HELP = (
    "directory whose enclave_lore/enclave_lore.json replaces the lore file shipped with the "
    "package (default: $FANTASY_LORE_DATA_DIR, else the packaged file)"
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fantasy-lore",
        description="Procedural enclave settlements and place lore.",
    )
    parser.add_argument("--data-dir", metavar="PATH", type=_non_empty_path, help=_DATA_DIR_HELP)
    # Same option accepted after the subcommand; SUPPRESS keeps a top-level value intact.
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument(
        "--data-dir",
        metavar="PATH",
        type=_non_empty_path,
        default=argparse.SUPPRESS,
        help=argparse.SUPPRESS,
    )
    sub = parser.add_subparsers(dest="command", required=True, metavar="<command>")

    gen = sub.add_parser("generate", parents=[shared], help="generate one or more settlements")
    gen.add_argument(
        "--type", "-t", help="TRADING_POST, VILLAGE, VILLA, CITY, CAPITAL, FORTIFICATION"
    )
    seed = gen.add_mutually_exclusive_group()
    seed.add_argument("--seed", "-s", type=int, help="integer seed for reproducible output")
    seed.add_argument("--seed-text", help="derive the seed from text (stable across runs)")
    gen.add_argument("--name", help="settlement name (single settlement only)")
    gen.add_argument(
        "--profile",
        metavar="FILE",
        help="city profile (from `fantasy-city profile`): the map decides the districts, "
        "worship, inns and location; name, seed and type default to the profile's "
        "(single settlement only); - reads it from standard input",
    )
    gen.add_argument("--count", "-n", type=int, default=1, help="how many to generate (default 1)")
    gen.add_argument(
        "--format",
        "-f",
        choices=(*FORMATS, *FOLDER_FORMATS),
        help="output format (default: full for one settlement, summary for several); markdown "
        "(Obsidian front matter) and html (one printable page) have the content of full; "
        "obsidian (a vault of linked notes) and foundry (a Foundry VTT journal) write a folder: "
        "give it with --output (one settlement)",
    )
    gen.add_argument(
        "--players",
        action="store_true",
        help="a copy for the players: the truths behind the rumours are left out of every "
        "format (text, full, markdown, html and json)",
    )
    gen.add_argument(
        "--census",
        action="store_true",
        help="villages only (the default type with it): add every inhabitant, in households, with their ages and "
        "occupations (up to 1,000 people)",
    )
    gen.add_argument(
        "--coherent",
        action="store_true",
        help="fix odd combinations (a poor town with a bank, a fishing village in the desert...): "
        "the same rolls, a few fields change; the map still wins",
    )
    gen.add_argument(
        "--content",
        metavar="N",
        type=_content_version,
        help=_CONTENT_HELP.format(latest=latest()),
    )
    gen.add_argument(
        "--output",
        "-o",
        metavar="FILE",
        help="write the output to FILE (UTF-8); for obsidian and foundry, the folder to write to "
        "(new or empty)",
    )
    gen.add_argument(
        "--force",
        action="store_true",
        help="obsidian and foundry: write into an output folder that is not empty (nothing in "
        "it is deleted)",
    )
    _add_lang_option(gen, "; json always carries both languages and ignores --lang")
    gen.set_defaults(func=cmd_generate)

    lore = sub.add_parser("lore", parents=[shared], help="query the place lore library")
    lore_sub = lore.add_subparsers(dest="lore_command", required=True, metavar="<lore-command>")

    p = lore_sub.add_parser("list", parents=[shared], help="list all places")
    p.add_argument("--type", "-t", help="only places of this type")
    p.add_argument("--json", action="store_true", help="JSON output (always both languages)")
    _add_lang_option(p)
    p.set_defaults(func=cmd_lore_list)

    p = lore_sub.add_parser(
        "search",
        parents=[shared],
        help="search places by name in either language (partial match, ignores case and accents)",
    )
    p.add_argument("query")
    _add_lang_option(p)
    p.set_defaults(func=cmd_lore_search)

    p = lore_sub.add_parser(
        "show",
        parents=[shared],
        help="show details of one place by its name in either language",
    )
    p.add_argument("name")
    _add_lang_option(p)
    p.set_defaults(func=cmd_lore_show)

    p = lore_sub.add_parser(
        "export-type",
        parents=[shared],
        help="export the places of one type to a JSON file (both languages)",
    )
    p.add_argument("type")
    p.add_argument("file")
    p.set_defaults(func=cmd_lore_export_type)

    p = lore_sub.add_parser(
        "stats", parents=[shared], help="show statistics about the extracted places"
    )
    _add_lang_option(p)
    p.set_defaults(func=cmd_lore_stats)

    world = sub.add_parser(
        "world",
        parents=[shared],
        help="a whole world, or one state, at once: a file per burg and an index",
    )
    world.add_argument(
        "directory",
        metavar="DIR",
        help="the folder of profiles that `fantasy-city world --profiles` wrote",
    )
    world.add_argument(
        "--output",
        "-o",
        metavar="DIR",
        required=True,
        help="the folder to write to: it must be new or empty (--force to use one that is not; "
        "nothing in it is deleted)",
    )
    world.add_argument(
        "--format",
        "-f",
        choices=WORLD_FORMATS,
        default="html",
        help="html (plain pages, no script), markdown (Obsidian front matter) or json "
        "(default: html); the index is index.html, index.md or index.json; obsidian (one vault "
        "of linked notes: a folder per state and town) or foundry (one journal of linked "
        "entries and an import macro) write a folder tree",
    )
    world.add_argument(
        "--lang",
        "-l",
        choices=LANG_CHOICES,
        default="en",
        help="language of the pages: en or es (default: en); json carries both and ignores it; "
        "obsidian and foundry also take both (en/ and es/)",
    )
    world.add_argument(
        "--state",
        metavar="NAME",
        help="only the burgs of this state (its name or full name); the ties are the same as in "
        "a run of the whole world",
    )
    world.add_argument(
        "--players",
        action="store_true",
        help="a copy for the players: no secrets of the rumours, the people, the factions or "
        "the ties",
    )
    world.add_argument(
        "--coherent",
        action="store_true",
        help="fix odd combinations in every settlement, as `generate --coherent` does",
    )
    world.add_argument(
        "--content",
        metavar="N",
        type=_content_version,
        help=_CONTENT_HELP.format(latest=latest()),
    )
    world.add_argument(
        "--force",
        action="store_true",
        help="write into an output folder that is not empty (nothing in it is deleted)",
    )
    world.set_defaults(func=cmd_world)

    inter = sub.add_parser(
        "interactive", parents=[shared], help="interactive settlement generator menu"
    )
    inter.set_defaults(func=cmd_interactive)

    return parser


# -- generate --------------------------------------------------------------


def _settlements_to_json(
    settlements: list[Settlement], generator: EnclaveGenerator, players: bool = False
) -> str:
    if len(settlements) == 1:
        return generator.export_to_json(settlements[0], players=players)
    data = [json.loads(generator.export_to_json(s, players=players)) for s in settlements]
    return json.dumps(data, indent=2, ensure_ascii=False)


def _render(settlement: Settlement, fmt: str, lang: str, players: bool = False) -> str:
    """One settlement as ``fmt`` text in the chosen language(s); both: English, then Spanish."""
    texts = {}
    for language in _languages(lang):
        if fmt == "lore":
            texts[language] = lore_text(settlement, language, players=players)
        elif fmt == "full":
            texts[language] = settlement_full(settlement, language, players=players)
        else:
            texts[language] = settlement_summary(settlement, language)
    if len(texts) == 1:
        return next(iter(texts.values()))
    return both_languages(texts[Language.EN], texts[Language.ES])


def _read_stdin() -> str:
    """Standard input as UTF-8 text, whatever the console encoding (a BOM is dropped)."""
    try:
        return sys.stdin.buffer.read().decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ProfileError(f"the profile on standard input is not UTF-8: {exc}") from exc


def _check_generate_args(args: argparse.Namespace) -> None:
    if args.count < 1:
        raise CliError("--count must be at least 1", 2)
    if args.name and args.count > 1:
        raise CliError("--name can only be used with a single settlement", 2)

    if args.profile and args.count > 1:
        raise CliError("--profile can only be used with a single settlement", 2)


def _generate_profile(spec: str | None) -> CityProfile | None:
    if not spec:
        return None
    try:
        if spec == "-":
            # a pipe from `fantasy-city profile`: the map to the lore in one command line
            return read_city_profile(_read_stdin(), "the profile on standard input")
        return load_city_profile(spec)
    except ProfileError as exc:
        raise CliError(f"invalid city profile: {exc}") from exc


def _generate_settlements(
    args: argparse.Namespace,
    generator: EnclaveGenerator,
    stype: SettlementType | None,
    seed: int | None,
    profile: CityProfile | None,
) -> list[Settlement]:
    try:
        if args.count == 1:
            return [
                generator.generate_settlement(
                    stype,
                    name=args.name,
                    seed=seed,
                    profile=profile,
                    census=args.census,
                    coherent=args.coherent,
                    content=args.content,
                )
            ]
        return generator.generate_multiple(
            args.count,
            stype,
            seed=seed,
            census=args.census,
            coherent=args.coherent,
            content=args.content,
        )
    except CensusError as exc:
        raise CliError(f"--census: {exc}", 2) from exc


def _write_settlement_tree(
    args: argparse.Namespace, settlements: list[Settlement], fmt: str
) -> int:
    if len(settlements) != 1:
        raise CliError(f"--format {fmt} writes one settlement (leave out --count)", 2)
    if not args.output:
        raise CliError(f"--format {fmt} writes a folder: give it with --output DIR", 2)
    try:
        write_tree(
            Path(args.output),
            settlement_tree(settlements[0], fmt, _languages(args.lang), players=args.players),
            force=args.force,
        )
    except (ValueError, OSError) as exc:
        raise CliError(str(exc), 2) from exc
    print(f"{fmt} export written to {args.output}", file=sys.stderr)
    return 0


def _settlements_text(
    args: argparse.Namespace, settlements: list[Settlement], generator: EnclaveGenerator, fmt: str
) -> str:
    if fmt == "json":
        # JSON always carries both languages: --lang does not apply to it
        return _settlements_to_json(settlements, generator, args.players)
    if fmt == "lore" and len(settlements) > 1:
        return "\n\n".join(
            f"# {s.name}\n{_render(s, fmt, args.lang, args.players)}" for s in settlements
        )
    if fmt == "markdown":
        # one settlement: front matter first; several: each under its own heading, none
        return "\n".join(
            settlement_markdown(
                s, _languages(args.lang), players=args.players, front_matter=len(settlements) == 1
            )
            for s in settlements
        ).rstrip("\n")
    if fmt == "html":
        return settlements_html(settlements, _languages(args.lang), players=args.players).rstrip(
            "\n"
        )
    return "\n\n".join(_render(s, fmt, args.lang, args.players) for s in settlements)


def cmd_generate(args: argparse.Namespace) -> int:
    _check_generate_args(args)

    stype = parse_settlement_type(args.type) if args.type else None
    if stype is None and args.census and not args.profile:
        stype = SettlementType.VILLAGE  # only villages have a census
    seed = seed_from_text(args.seed_text) if args.seed_text is not None else args.seed
    fmt = args.format or ("full" if args.count == 1 else "summary")

    profile = _generate_profile(args.profile)
    generator = EnclaveGenerator()
    settlements = _generate_settlements(args, generator, stype, seed, profile)

    if fmt in TREE_FORMATS:
        return _write_settlement_tree(args, settlements, fmt)

    text = _settlements_text(args, settlements, generator, fmt)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)
    return 0


# -- world -----------------------------------------------------------------


def cmd_world(args: argparse.Namespace) -> int:
    try:
        if args.format in FOLDER_FORMATS:
            result = export_world(
                Path(args.directory),
                Path(args.output),
                fmt=args.format,
                languages=_languages(args.lang),
                state=args.state,
                players=args.players,
                coherent=args.coherent,
                force=args.force,
                content=args.content,
            )
            return 1 if result.errors else 0
        if args.lang == "both":
            raise CliError(f"--lang both is for --format obsidian or foundry, not {args.format}", 2)
        result = run_world(
            Path(args.directory),
            Path(args.output),
            fmt=args.format,
            language=Language(args.lang),
            state=args.state,
            players=args.players,
            coherent=args.coherent,
            force=args.force,
            content=args.content,
        )
    except RunError as exc:
        raise CliError(str(exc), exc.code) from exc
    return 1 if result.errors else 0


# -- lore ------------------------------------------------------------------


def _build_library(args: argparse.Namespace) -> LoreLibrary:
    path = lore_json(args.data_dir)
    if not path.is_file():
        raise CliError(
            f"file not found: {path}\n"
            "Point --data-dir (or FANTASY_LORE_DATA_DIR) at a folder with "
            "enclave_lore/enclave_lore.json, or leave it unset to use the lore file shipped "
            "with fantasy-lore."
        )
    try:
        return LoreLibrary.load(path)
    except ValueError as exc:
        raise CliError(str(exc)) from exc


def _print_places_by_type(places: list[Place], languages: list[Language]) -> None:
    by_type: dict[str, list[Place]] = {}
    for place in places:
        by_type.setdefault(place.place_type.value, []).append(place)
    for ptype in sorted(by_type):
        group = by_type[ptype]
        print(f"\n{ptype.upper()} ({len(group)})")
        for place in sorted(group, key=lambda p: p.name.en):
            print(f"  - {' / '.join(place.name.get(lang) for lang in languages)}")


def _summary(library: LoreLibrary, lang: str) -> str:
    return library.summary(None if lang == "both" else Language(lang))


def cmd_lore_list(args: argparse.Namespace) -> int:
    places = _build_library(args).all_places
    if args.type:
        ptype = parse_place_type(args.type)
        places = [p for p in places if p.place_type == ptype]
    if args.json:
        data = {
            "total": len(places),
            "places": [place_to_dict(p, with_lore=False) for p in places],
        }
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        _print_places_by_type(places, _languages(args.lang))
    return 0


def cmd_lore_search(args: argparse.Namespace) -> int:
    results = _build_library(args).find(args.query)
    if not results:
        print(f"No places found matching: {args.query}")
        return 0
    languages = _languages(args.lang)
    print(f"\nFound {len(results)} place(s):\n")
    for place in results:
        print(
            f"  - {' / '.join(place.name.get(lang) for lang in languages)} ({place.place_type.value})"
        )
        for lang in languages:
            print(f"    [{lang.value}] {place.lore.get(lang)[:80]}...")
        print()
    return 0


def cmd_lore_show(args: argparse.Namespace) -> int:
    place = _build_library(args).get(args.name)
    if place is None:
        raise CliError(f"place not found: {args.name}")
    languages = _languages(args.lang)
    print(f"\n{'=' * 60}")
    print(f"PLACE DETAILS: {' / '.join(place.name.get(lang) for lang in languages)}")
    print(f"{'=' * 60}\n")
    print(f"Type: {place.place_type.value}")
    print(f"Enclave Type: {place.enclave_type}")
    for lang in languages:
        label = "English" if lang is Language.EN else "Español"
        print(f"\n--- {label} ---")
        print(f"Description: {place.description.get(lang)}")
        print(f"Characteristics: {', '.join(place.related_characteristics.get(lang))}")
        print(f"Lore:\n{place.lore.get(lang)}")
    print()
    return 0


def cmd_lore_export_type(args: argparse.Namespace) -> int:
    ptype = parse_place_type(args.type)
    places = [p for p in _build_library(args).all_places if p.place_type == ptype]
    if not places:
        print(f"No places found for type: {args.type}")
        return 0
    data = {
        "type": args.type,
        "count": len(places),
        "places": [place_to_dict(p) for p in places],
    }
    with open(args.file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Exported {len(places)} places to {args.file}")
    return 0


def cmd_lore_stats(args: argparse.Namespace) -> int:
    print(_summary(_build_library(args), args.lang))
    return 0


# -- interactive -----------------------------------------------------------


def cmd_interactive(args: argparse.Namespace) -> int:
    try:
        InteractiveSession().run()
    except (KeyboardInterrupt, EOFError):
        print("\n\nInterrupted. Goodbye!")
    return 0


# -- entry points ----------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    """Run the CLI and return the process exit status."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:  # argparse: --help (0) or usage error (2)
        return exc.code if isinstance(exc.code, int) else 0

    func: Callable[[argparse.Namespace], int] = args.func
    try:
        return func(args)
    except CliError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return exc.code
    except OSError as exc:
        name = exc.filename if exc.filename else "a file"
        print(f"Error: could not read or write {name}: {exc.strerror or exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
    except Exception as exc:  # last resort: no traceback for users
        print(f"Error: {exc}", file=sys.stderr)
        return 1


def run() -> None:
    """Console-script entry point (``fantasy-lore``)."""
    # The Spanish lore has accents, ñ and ¿¡: write UTF-8 to the console, pipes and files
    # whatever the Windows code page is.
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    sys.exit(main())
