"""Markdown and HTML documents of settlements: the report built once, written by two renderers;
and the folders of the Obsidian and Foundry exports."""

from collections.abc import Mapping, Sequence
from pathlib import Path, PurePosixPath

from .export_foundry import foundry_files
from .export_html import render_html
from .export_markdown import render_markdown
from .export_obsidian import obsidian_files
from .formatting import settlement_report
from .i18n import Language
from .models import Settlement

ALL_LANGUAGES = (Language.EN, Language.ES)


def settlement_markdown(
    settlement: Settlement,
    languages: Sequence[Language] = ALL_LANGUAGES,
    *,
    players: bool = False,
    front_matter: bool = True,
) -> str:
    """One settlement as Markdown with Obsidian front matter; with both languages the Spanish
    part follows the English one under ``# Name (español)``."""
    reports = [settlement_report(settlement, lang, players=players) for lang in languages]
    return render_markdown(reports, with_front_matter=front_matter)


def settlements_html(
    settlements: Sequence[Settlement],
    languages: Sequence[Language] = ALL_LANGUAGES,
    *,
    players: bool = False,
) -> str:
    """One HTML page with every settlement (and each language) as its own article."""
    return render_html(
        [[settlement_report(s, lang, players=players) for lang in languages] for s in settlements]
    )


TREE_FORMATS = {"obsidian": obsidian_files, "foundry": foundry_files}


def settlement_tree(
    settlement: Settlement,
    fmt: str,
    languages: Sequence[Language] = ALL_LANGUAGES,
    *,
    players: bool = False,
) -> dict[str, str]:
    """The files of an ``obsidian`` vault or a ``foundry`` journal as ``{relative path: text}``."""
    return TREE_FORMATS[fmt](settlement, languages, players=players)


def write_tree(out: Path, files: Mapping[str, str], *, force: bool = False) -> None:
    """Write the files under ``out`` (UTF-8, ``\\n`` line ends). The folder must be new or empty
    unless ``force``; nothing is deleted and a path that would leave the folder is refused."""
    if out.exists():
        if not out.is_dir():
            raise ValueError(f"{out} exists and is not a folder")
        if any(out.iterdir()) and not force:
            raise ValueError(
                f"the output folder {out} is not empty: choose another, or use --force to write "
                "into it (nothing in it is deleted)"
            )
    root = out.resolve()
    for name, text in files.items():
        pure = PurePosixPath(name)
        if pure.is_absolute() or ".." in pure.parts:
            raise ValueError(f"refusing to write outside the output folder: {name}")
        target = out.joinpath(*pure.parts)
        if root not in target.resolve().parents or target.is_symlink() or target.is_dir():
            raise ValueError(f"refusing to write over {name}")
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
