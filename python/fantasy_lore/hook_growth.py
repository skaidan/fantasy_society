"""How the rumour catalogue grows: the variants and templates of content version 4.

The texts are written one variant a line, in a block per catalogue module::

    == template_key
    rumour in English || rumour in Spanish || truth in English || truth in Spanish

A block line that follows the key of a template that exists adds a variant to it; the key of a
template that does not exist yet is made with ``Growth.new``, which wraps the whole template in
``added(version, ...)``. Nothing of an earlier version is edited: a variant is appended after the
old ones, and ``visible`` hides it from a settlement of an earlier content version.
"""

import dataclasses
from collections.abc import Callable
from random import Random

from .content import added
from .hook_types import Cond, HookTemplate, Variant, hook
from .models import Settlement, SettlementType

VERSION = 4
SEPARATOR = " || "


def parse_block(block: str, version: int = VERSION) -> dict[str, list[Variant]]:
    """The variants of a block of text, by template key, each marked as added in ``version``."""
    found: dict[str, list[Variant]] = {}
    key = ""
    for number, line in enumerate(block.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("== "):
            key = line[3:].strip()
            found.setdefault(key, [])
            continue
        parts = [part.strip() for part in line.split(SEPARATOR)]
        if not key or len(parts) != 4 or not all(parts):
            raise ValueError(f"line {number} is not 'rumour EN || ES || truth EN || ES': {line!r}")
        found[key].append(added(version, Variant((parts[0], parts[1]), (parts[2], parts[3]))))
    return found


class Growth:
    """The block of one catalogue module: grow its templates, then make its new ones."""

    def __init__(self, block: str) -> None:
        self.variants = parse_block(block)

    def grow(self, templates: tuple[HookTemplate, ...]) -> tuple[HookTemplate, ...]:
        """The templates with the new variants of the block appended after the old ones."""
        grown = []
        for template in templates:
            more = tuple(self.variants.pop(template.key, ()))
            grown.append(
                dataclasses.replace(template, variants=template.variants + more)
                if more
                else template
            )
        return tuple(grown)

    def new(
        self,
        key: str,
        types: frozenset[SettlementType],
        *,
        when: tuple[Cond, ...] = (),
        sources: tuple[str, ...] | None = None,
        check: Callable[[Settlement], bool] | None = None,
        slots: Callable[[Settlement, Random], dict] | None = None,
        place_family: str = "",
        families: tuple[str, ...] = (),
    ) -> HookTemplate:
        """A new template of version 4 with the variants the block holds for ``key``."""
        template = hook(
            key,
            types,
            *self.variants.pop(key),
            when=when,
            sources=sources,
            check=check,
            slots=slots,
            place_family=place_family,
            families=families,
        )
        return added(VERSION, template)

    def finish(self) -> None:
        """Every key of the block was used."""
        if self.variants:
            raise ValueError(
                f"the block names templates that do not exist: {sorted(self.variants)}"
            )
