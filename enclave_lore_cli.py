#!/usr/bin/env python3
"""
Enclave Lore CLI - Command-line interface for the Enclave Lore Builder
Provides easy access to lore generation, filtering, and export capabilities
"""

import sys
import json
from pathlib import Path
from typing import Optional
from build_enclave_lore import (
    EnclaveLorelibrary, 
    PlaceType, 
    Place
)


class EnclaveLoreCLI:
    """Command-line interface for enclave lore operations"""
    
    def __init__(self, base_path: str = "/workspaces/fantasy_society"):
        self.base_path = Path(base_path)
        self.analysis_path = self.base_path / "ENCLAVE_ANALYSIS.md"
        self.enclaves_path = self.base_path / "enclaves" / "enclaves.md"
        self.output_dir = self.base_path / "enclave_lore"
        self.library = None
    
    def build(self, verbose: bool = True) -> None:
        """Build lore from both source files"""
        if verbose:
            print("Building enclave lore library...")
        
        self.library = EnclaveLorelibrary(
            str(self.analysis_path),
            str(self.enclaves_path)
        )
        self.library.build()
    
    def export_all(self) -> None:
        """Export to all formats"""
        if not self.library:
            self.build(verbose=False)
        
        self.output_dir.mkdir(exist_ok=True)
        self.library.export_json(str(self.output_dir / "enclave_lore.json"))
        self.library.export_markdown(str(self.output_dir / "enclave_lore.md"))
    
    def filter_by_type(self, place_type: str) -> list:
        """Get places filtered by type"""
        if not self.library:
            self.build(verbose=False)
        
        try:
            ptype = PlaceType(place_type.lower())
            return [p for p in self.library.all_places if p.place_type == ptype]
        except ValueError:
            print(f"Invalid place type. Valid options: {', '.join([t.value for t in PlaceType])}")
            return []
    
    def search_by_name(self, query: str) -> list:
        """Search places by name (partial match)"""
        if not self.library:
            self.build(verbose=False)
        
        query_lower = query.lower()
        return [p for p in self.library.all_places if query_lower in p.name.lower()]
    
    def get_place_details(self, name: str) -> Optional[Place]:
        """Get detailed information about a specific place"""
        if not self.library:
            self.build(verbose=False)
        
        for place in self.library.all_places:
            if place.name.lower() == name.lower():
                return place
        return None
    
    def list_all(self, format: str = "text") -> None:
        """List all places"""
        if not self.library:
            self.build(verbose=False)
        
        if format == "json":
            data = {
                "total": len(self.library.all_places),
                "places": [
                    {
                        "name": p.name,
                        "type": p.place_type.value,
                        "enclave_type": p.enclave_type
                    }
                    for p in self.library.all_places
                ]
            }
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            by_type = {}
            for place in self.library.all_places:
                ptype = place.place_type.value
                if ptype not in by_type:
                    by_type[ptype] = []
                by_type[ptype].append(place)
            
            for ptype in sorted(by_type.keys()):
                places = by_type[ptype]
                print(f"\n{ptype.upper()} ({len(places)})")
                for place in sorted(places, key=lambda p: p.name):
                    print(f"  - {place.name}")
    
    def export_by_type(self, place_type: str, output_file: str) -> None:
        """Export only places of a specific type"""
        places = self.filter_by_type(place_type)
        
        if not places:
            print(f"No places found for type: {place_type}")
            return
        
        data = {
            "type": place_type,
            "count": len(places),
            "places": [
                {
                    "name": p.name,
                    "description": p.description,
                    "characteristics": p.related_characteristics,
                    "lore": p.lore
                }
                for p in places
            ]
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"Exported {len(places)} places to {output_file}")
    
    def print_help(self) -> None:
        """Print usage information"""
        help_text = """
Enclave Lore CLI - Generate and manage fantasy enclave place lore

USAGE:
  enclave_lore_cli.py [COMMAND] [ARGS]

COMMANDS:

  build [--verbose]
    Build lore from source documents
    Options:
      --verbose    Show detailed progress (default)
      --quiet      Suppress output

  export
    Export lore to all formats (JSON + Markdown)
    Creates enclave_lore/ directory with output files

  list [FORMAT]
    List all places
    Format: text (default) or json

  search <QUERY>
    Search for places by name (partial match)
    Example: search blacksmith

  details <NAME>
    Show detailed information about a place
    Example: details Blacksmith

  filter <TYPE>
    List all places of a specific type
    Valid types: shop, service, worship, location, district, fortification
    Example: filter shop

  export-type <TYPE> <FILE>
    Export only places of a specific type to file
    Example: export-type shop shops.json

  stats
    Show statistics about extracted places

  help
    Show this help message

EXAMPLES:

  # Full workflow
  python3 enclave_lore_cli.py build
  python3 enclave_lore_cli.py export
  
  # Search for a place
  python3 enclave_lore_cli.py search inn
  
  # Get details
  python3 enclave_lore_cli.py details Blacksmith
  
  # Filter by type
  python3 enclave_lore_cli.py filter shop
  
  # Export shops only
  python3 enclave_lore_cli.py export-type shop shops.json

OUTPUT:
  enclave_lore/
    ├── enclave_lore.json      # Structured data
    └── enclave_lore.md        # Formatted markdown

For more information, see ENCLAVE_LORE_BUILDER.md
        """
        print(help_text)
    
    def print_stats(self) -> None:
        """Print statistics"""
        if not self.library:
            self.build(verbose=False)
        
        self.library.print_summary()


def main():
    """Main CLI entry point"""
    cli = EnclaveLoreCLI()
    
    if len(sys.argv) < 2:
        cli.print_help()
        return
    
    command = sys.argv[1].lower()
    args = sys.argv[2:] if len(sys.argv) > 2 else []
    
    try:
        if command == "build":
            verbose = "--verbose" in args or "--quiet" not in args
            cli.build(verbose=verbose)
            if verbose:
                print("\n✓ Build complete!")
        
        elif command == "export":
            cli.build(verbose=False)
            cli.export_all()
            print("\n✓ Export complete!")
        
        elif command == "list":
            fmt = args[0] if args else "text"
            cli.list_all(format=fmt)
        
        elif command == "search":
            if not args:
                print("Error: search requires a query")
                return
            results = cli.search_by_name(args[0])
            if results:
                print(f"\nFound {len(results)} place(s):\n")
                for place in results:
                    print(f"  • {place.name} ({place.place_type.value})")
                    print(f"    {place.lore[:80]}...\n")
            else:
                print(f"No places found matching: {args[0]}")
        
        elif command == "details":
            if not args:
                print("Error: details requires a place name")
                return
            place = cli.get_place_details(args[0])
            if place:
                print(f"\n{'='*60}")
                print(f"PLACE DETAILS: {place.name}")
                print(f"{'='*60}\n")
                print(f"Type: {place.place_type.value}")
                print(f"Description: {place.description}")
                print(f"Enclave Type: {place.enclave_type}")
                print(f"Characteristics: {', '.join(place.related_characteristics)}")
                print(f"\nLore:\n{place.lore}\n")
            else:
                print(f"Place not found: {args[0]}")
        
        elif command == "filter":
            if not args:
                print("Error: filter requires a type")
                return
            results = cli.filter_by_type(args[0])
            if results:
                print(f"\n{args[0].upper()} ({len(results)} places):\n")
                for place in sorted(results, key=lambda p: p.name):
                    print(f"  • {place.name}")
            else:
                print(f"No places found for type: {args[0]}")
        
        elif command == "export-type":
            if len(args) < 2:
                print("Error: export-type requires TYPE and FILE arguments")
                return
            cli.build(verbose=False)
            cli.export_by_type(args[0], args[1])
        
        elif command == "stats":
            cli.build(verbose=False)
            cli.print_stats()
        
        elif command == "help":
            cli.print_help()
        
        else:
            print(f"Unknown command: {command}")
            print("Use 'help' for available commands")
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
