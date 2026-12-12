#!/usr/bin/env python3
"""
Enclave Lore Builder - Usage Examples

This file demonstrates various ways to use the Enclave Lore Builder
in your Python code for world building and campaign preparation.
"""

import json
from pathlib import Path

from fantasy_lore.lore_builder import (
    DEFAULT_LORE_SEED,
    LoreLibrary,
    PlaceType,
    normalize,
    place_to_dict,
)
from fantasy_lore.paths import analysis_md, enclaves_md, lore_output_dir


def example_1_basic_usage():
    """Example 1: Basic usage - build and get all places"""
    print("=" * 60)
    print("EXAMPLE 1: Basic Usage - Build and Export")
    print("=" * 60 + "\n")

    # Create the library
    lib = LoreLibrary(str(analysis_md()), str(enclaves_md()), seed=DEFAULT_LORE_SEED)

    # Build the lore
    places = lib.build()

    # Export in all formats
    lib.export_json(str(lore_output_dir() / "enclave_lore.json"))
    lib.export_markdown(str(lore_output_dir() / "enclave_lore.md"))

    # Print summary
    print(lib.summary())

    return places


def example_2_filter_places(places):
    """Example 2: Filter places by type"""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Filter Places by Type")
    print("=" * 60 + "\n")

    # Get only shops
    shops = [p for p in places if p.place_type == PlaceType.SHOP]
    print(f"Found {len(shops)} shops:\n")
    for shop in shops:
        print(f"  • {shop.name.en} / {shop.name.es}")
        print(f"    {shop.lore.en[:60]}...\n")

    # Get only services
    services = [p for p in places if p.place_type == PlaceType.SERVICE]
    print(f"\nFound {len(services)} services:\n")
    for service in services:
        print(f"  • {service.name.en} / {service.name.es}")


def example_3_search_places(places):
    """Example 3: Search for specific places"""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Search for Places")
    print("=" * 60 + "\n")

    # Names are searched in either language, ignoring case and accents
    search_terms = ["inn", "templo", "smith", "medico"]

    for search_term in search_terms:
        wanted = normalize(search_term)
        results = [
            p for p in places if wanted in normalize(p.name.en) or wanted in normalize(p.name.es)
        ]
        print(f"Search results for '{search_term}': {len(results)} found")
        for place in results:
            print(f"  • {place.name.en} / {place.name.es} ({place.place_type.value})")
        print()


def example_4_get_place_details(places):
    """Example 4: Get detailed information about a place"""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Place Details")
    print("=" * 60 + "\n")

    # Find a specific place
    blacksmith = next((p for p in places if p.name.en == "Blacksmith"), None)

    if blacksmith:
        print(f"Name: {blacksmith.name.en} / {blacksmith.name.es}")
        print(f"Type: {blacksmith.place_type.value}")
        print(f"Description: {blacksmith.description.en}")
        print(f"Descripción: {blacksmith.description.es}")
        print(f"Enclave Type: {blacksmith.enclave_type}")
        print(f"Characteristics: {', '.join(blacksmith.related_characteristics.en)}")
        print(f"\nLore:\n{blacksmith.lore.en}")
        print(f"\nLore (español):\n{blacksmith.lore.es}")


def example_5_group_by_type(places):
    """Example 5: Group places by type"""
    print("\n" + "=" * 60)
    print("EXAMPLE 5: Group Places by Type")
    print("=" * 60 + "\n")

    # Group by type
    by_type = {}
    for place in places:
        ptype = place.place_type.value
        if ptype not in by_type:
            by_type[ptype] = []
        by_type[ptype].append(place)

    # Print grouped results
    for ptype in sorted(by_type.keys()):
        places_of_type = by_type[ptype]
        print(f"\n{ptype.upper()} ({len(places_of_type)})")
        print("-" * 40)
        for place in sorted(places_of_type, key=lambda p: p.name.en)[:5]:
            print(f"  • {place.name.en} / {place.name.es}")
        if len(places_of_type) > 5:
            print(f"  ... and {len(places_of_type) - 5} more")


def example_6_export_filtered(places):
    """Example 6: Export only specific types"""
    print("\n" + "=" * 60)
    print("EXAMPLE 6: Export Filtered Data")
    print("=" * 60 + "\n")

    # Export only shops
    shops = [p for p in places if p.place_type == PlaceType.SHOP]

    shops_data = {
        "type": "shops",
        "count": len(shops),
        "places": [place_to_dict(p) for p in shops],
    }

    output_path = str(lore_output_dir() / "shops_only.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(shops_data, f, indent=2, ensure_ascii=False)

    print(f"Exported {len(shops)} shops to {output_path}")
    print(f"File size: {Path(output_path).stat().st_size} bytes\n")

    # Print sample
    print("Sample shops:")
    for shop in shops[:3]:
        print(f"\n{shop.name.en} / {shop.name.es}:")
        print(f"  {shop.lore.en[:80]}...")


def example_7_analyze_characteristics(places):
    """Example 7: Analyze place characteristics"""
    print("\n" + "=" * 60)
    print("EXAMPLE 7: Analyze Characteristics")
    print("=" * 60 + "\n")

    # Collect all characteristics
    all_chars = {}
    for place in places:
        for char in place.related_characteristics.en:
            if char not in all_chars:
                all_chars[char] = 0
            all_chars[char] += 1

    # Sort and print
    print("Most common characteristics:\n")
    for char, count in sorted(all_chars.items(), key=lambda x: x[1], reverse=True)[:10]:
        percentage = (count / len(places)) * 100
        print(f"  {char:.<40} {count:>3} places ({percentage:.1f}%)")


def example_8_create_place_guide(places):
    """Example 8: Create a player-friendly guide"""
    print("\n" + "=" * 60)
    print("EXAMPLE 8: Create Player Guide")
    print("=" * 60 + "\n")

    # Create a guide for services
    services = [p for p in places if p.place_type == PlaceType.SERVICE]

    guide = "# Enclave Services Guide / Guía de servicios del enclave\n\n"
    guide += "Welcome to our enclave! Here's where you can find essential services:\n\n"
    guide += "¡Bienvenido a nuestro enclave! Aquí encontrarás los servicios esenciales:\n\n"

    for service in sorted(services, key=lambda p: p.name.en):
        guide += f"## {service.name.en} / {service.name.es}\n\n"
        guide += f"{service.lore.en}\n\n"
        guide += f"{service.lore.es}\n\n"

    output_path = str(lore_output_dir() / "services_guide.md")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(guide)

    print(f"Created player guide: {output_path}")
    print(f"Services documented: {len(services)}\n")
    print("Preview:")
    print(guide[:300] + "...\n")


def example_9_programmatic_access(places):
    """Example 9: Use places in your own code"""
    print("\n" + "=" * 60)
    print("EXAMPLE 9: Programmatic Access")
    print("=" * 60 + "\n")

    # Example: Create a tavern encounter hook
    inns = [p for p in places if p.name.en == "Inn"]

    if inns:
        inn = inns[0]
        print("TAVERN ENCOUNTER HOOK\n")
        print(f"Location: {inn.name.en} / {inn.name.es}")
        print(f"Established Lore: {inn.lore.en}\n")

        encounter = f"""
When the party enters the {inn.name.en} ({inn.name.es}), they notice:
- The atmosphere is shaped by the place's history
- {inn.lore.en}
- Potential patrons might include merchants, travelers, or locals

What hooks might connect the party to this location?
        """
        print(encounter)

    # Example: Create a shopping expedition
    shops = [p for p in places if p.place_type == PlaceType.SHOP][:3]
    print("\nSHOPPING DISTRICT EXPLORATION\n")
    for i, shop in enumerate(shops, 1):
        print(f"{i}. {shop.name.en} / {shop.name.es}")
        print(f"   {shop.description.en}")
        print(f"   Atmosphere: {shop.lore.en[:60]}...\n")


def example_10_statistics(places):
    """Example 10: Generate statistics"""
    print("\n" + "=" * 60)
    print("EXAMPLE 10: Statistics & Analysis")
    print("=" * 60 + "\n")

    # Type distribution
    type_dist = {}
    for place in places:
        ptype = place.place_type.value
        type_dist[ptype] = type_dist.get(ptype, 0) + 1

    print("DISTRIBUTION BY TYPE:")
    total = len(places)
    for ptype in sorted(type_dist.keys()):
        count = type_dist[ptype]
        percent = (count / total) * 100
        bar = "█" * int(percent / 2)
        print(f"  {ptype:12} {count:3}  {bar} {percent:.1f}%")

    # Enclave type distribution
    print("\nDISTRIBUTION BY ENCLAVE TYPE:")
    enclave_dist = {}
    for place in places:
        etype = place.enclave_type
        enclave_dist[etype] = enclave_dist.get(etype, 0) + 1

    for etype in sorted(enclave_dist.keys()):
        count = enclave_dist[etype]
        percent = (count / total) * 100
        print(f"  {etype:15} {count:3} places ({percent:.1f}%)")

    # Average characteristic count
    avg_chars = sum(len(p.related_characteristics.en) for p in places) / len(places)
    print(f"\nAverage characteristics per place: {avg_chars:.1f}")

    # Total lore length
    total_lore = sum(len(p.lore.en) + len(p.lore.es) for p in places)
    print(f"Total lore generated: {total_lore:,} characters")
    print(f"Average lore per place: {total_lore // len(places)} characters")


def main():
    """Run all examples"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + "ENCLAVE LORE BUILDER - USAGE EXAMPLES".center(58) + "║")
    print("╚" + "=" * 58 + "╝\n")

    # Build initial data
    places = example_1_basic_usage()

    # Run examples
    example_2_filter_places(places)
    example_3_search_places(places)
    example_4_get_place_details(places)
    example_5_group_by_type(places)
    example_6_export_filtered(places)
    example_7_analyze_characteristics(places)
    example_8_create_place_guide(places)
    example_9_programmatic_access(places)
    example_10_statistics(places)

    print("\n" + "=" * 60)
    print("ALL EXAMPLES COMPLETED ✓")
    print("=" * 60 + "\n")
    print("Generated files:")
    print("  • data/enclave_lore/enclave_lore.json")
    print("  • data/enclave_lore/enclave_lore.md")
    print("  • data/enclave_lore/shops_only.json")
    print("  • data/enclave_lore/services_guide.md\n")


if __name__ == "__main__":
    main()
