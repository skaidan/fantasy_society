"""Exports of a package that are imported when they are asked for.

Subjects import each other (hooks read trade, trade reads festivals, festivals read hooks), so a
package ``__init__`` that imported its modules at once would make import cycles. Asking for a name
imports only the module that defines it.
"""

from collections.abc import Callable
from importlib import import_module
from typing import Any


def lazy_exports(package: str, exports: dict[str, tuple[str, ...]]) -> Callable[[str], Any]:
    """The ``__getattr__`` of ``package``: ``exports`` maps a submodule to the names it gives."""
    sources = {name: module for module, names in exports.items() for name in names}

    def get(name: str) -> Any:
        if name not in sources:
            raise AttributeError(f"module {package!r} has no attribute {name!r}")
        return getattr(import_module(f"{package}.{sources[name]}"), name)

    return get
