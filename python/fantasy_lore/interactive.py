"""Interactive menu for generating, viewing and exporting settlements."""

import json
import re
import unicodedata
from pathlib import Path

from .dice import seed_from_text
from .enclave import EnclaveGenerator
from .export import settlement_markdown, settlements_html
from .formatting import settlement_full, settlement_line
from .i18n import Language, both_languages
from .models import Settlement, SettlementType

RULE = "=" * 70
MAX_BATCH = 100


def file_stem(name: str) -> str:
    """A name as a safe ASCII file name ("Aldhaven" -> "aldhaven", "Ñuñoa Alta" -> "nunoa_alta")."""
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9-]+", "_", ascii_name.lower()).strip("_") or "settlement"


class InteractiveSession:
    """Menu-driven settlement generator.

    Reads answers with the built-in ``input`` and prints to stdout, so it can be
    driven in tests by patching ``builtins.input``.
    """

    def __init__(
        self,
        generator: EnclaveGenerator | None = None,
        export_dir: str | Path = "enclave_autobuild",
    ) -> None:
        self.generator = generator or EnclaveGenerator()
        self.export_dir = Path(export_dir)
        self.last_settlement: Settlement | None = None

    # -- prompts -----------------------------------------------------------

    def _ask(self, prompt: str) -> str:
        return input(prompt).strip()

    def _choose_type(self) -> tuple[bool, SettlementType | None]:
        """Ask for a settlement type; returns (confirmed, type) where None means random."""
        types = list(SettlementType)
        print("\nSETTLEMENT TYPES:")
        for i, stype in enumerate(types, 1):
            print(f"  {i}. {stype.name.replace('_', ' ').title()}")
        print(f"  {len(types) + 1}. Random")
        print("  0. Cancel")
        while True:
            raw = self._ask("\nSelect settlement type: ")
            if raw == "0":
                return False, None
            if raw.isdigit():
                choice = int(raw)
                if 1 <= choice <= len(types):
                    return True, types[choice - 1]
                if choice == len(types) + 1:
                    return True, None
            print("Invalid selection. Please try again.")

    def _ask_seed(self) -> int | None:
        """Ask for a seed: a number, any text (hashed) or Enter for random."""
        raw = self._ask("Seed - number or text (Enter for random): ")
        if not raw:
            return None
        try:
            return int(raw)
        except ValueError:
            seed = seed_from_text(raw)
            print(f"Using seed {seed} (from text '{raw}')")
            return seed

    # -- output ------------------------------------------------------------

    @staticmethod
    def _show(settlement: Settlement) -> str:
        """The full report in English followed by the Spanish one."""
        return both_languages(
            settlement_full(settlement, Language.EN), settlement_full(settlement, Language.ES)
        )

    # -- actions -----------------------------------------------------------

    def generate_single(self) -> None:
        print(f"\n{RULE}\nGENERATE SINGLE SETTLEMENT\n{RULE}")
        confirmed, stype = self._choose_type()
        if not confirmed:
            return
        name = self._ask("Settlement name (Enter for random): ") or None
        seed = self._ask_seed()
        self.last_settlement = self.generator.generate_settlement(
            settlement_type=stype, name=name, seed=seed
        )
        print()
        print(self._show(self.last_settlement))

    def generate_batch(self) -> None:
        print(f"\n{RULE}\nGENERATE MULTIPLE SETTLEMENTS\n{RULE}")
        confirmed, stype = self._choose_type()
        if not confirmed:
            return
        try:
            count = int(self._ask(f"How many settlements? (1-{MAX_BATCH}): "))
        except ValueError:
            print("Invalid number.")
            return
        if not 1 <= count <= MAX_BATCH:
            print(f"Please enter a number between 1 and {MAX_BATCH}.")
            return
        seed = self._ask_seed()
        batch = self.generator.generate_multiple(count, stype, seed=seed)
        self.last_settlement = batch[-1]
        print(f"\nGenerated {len(batch)} settlements:")
        for i, settlement in enumerate(batch, 1):
            print(f"{i:3d}. {settlement_line(settlement, Language.EN)}")
            print(f"     {settlement_line(settlement, Language.ES)}")
        if self._ask("\nExport batch to JSON file? (y/n): ").lower() == "y":
            data = [json.loads(self.generator.export_to_json(s)) for s in batch]
            path = self._write(
                f"settlements_batch_{count}.json", json.dumps(data, indent=2, ensure_ascii=False)
            )
            print(f"Exported to {path}")

    def view_last(self) -> None:
        if self.last_settlement is None:
            print("\nNo settlement generated yet. Generate one first.")
            return
        print()
        print(self._show(self.last_settlement))

    def export_last(self) -> None:
        settlement = self.last_settlement
        if settlement is None:
            print("\nNo settlement to export. Generate one first.")
            return
        print(
            "\nEXPORT FORMAT (the lore is exported in English and Spanish):\n"
            "  1. JSON\n  2. Text (lore)\n  3. Both\n  4. Markdown (full report)\n"
            "  5. HTML (full report)\n  0. Cancel"
        )
        choice = self._ask("Select format (0-5): ")
        stem = file_stem(settlement.name)
        written: list[Path] = []
        if choice in ("1", "3"):
            written.append(self._write(f"{stem}.json", self.generator.export_to_json(settlement)))
        if choice in ("2", "3"):
            written.append(self._write(f"{stem}.txt", self.generator.export_to_text(settlement)))
        if choice == "4":
            written.append(self._write(f"{stem}.md", settlement_markdown(settlement)))
        if choice == "5":
            written.append(self._write(f"{stem}.html", settlements_html([settlement])))
        if not written:
            print("Cancelled." if choice == "0" else "Invalid selection.")
            return
        for path in written:
            print(f"Exported to {path}")

    def _write(self, filename: str, content: str) -> Path:
        self.export_dir.mkdir(parents=True, exist_ok=True)
        path = self.export_dir / filename
        path.write_text(content, encoding="utf-8")
        return path

    # -- main loop ---------------------------------------------------------

    def run(self) -> None:
        print(f"\n{RULE}\n{'FANTASY LORE - Interactive Generator'.center(70)}\n{RULE}")
        actions = {
            "1": self.generate_single,
            "2": self.generate_batch,
            "3": self.view_last,
            "4": self.export_last,
        }
        while True:
            print(
                "\nMAIN MENU:\n"
                "  1. Generate single settlement\n"
                "  2. Generate multiple settlements\n"
                "  3. View last settlement\n"
                "  4. Export last settlement\n"
                "  0. Exit"
            )
            try:
                choice = self._ask("\nSelect an option (0-4): ")
            except EOFError:
                choice = "0"
            if choice == "0":
                print("\nGoodbye!")
                return
            action = actions.get(choice)
            if action is None:
                print("\nInvalid selection. Please try again.")
                continue
            try:
                action()
            except EOFError:
                print("\n\nInput closed. Goodbye!")
                return
