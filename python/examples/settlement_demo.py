#!/usr/bin/env python3
"""Demo of the settlement generator: one settlement of each type, exports and batch stats.

Run from ``python/``: ``python examples/settlement_demo.py``
"""

from fantasy_lore import EnclaveGenerator, SettlementType, seed_from_text


def main() -> None:
    """Test the system with all 6 settlement types"""
    print("=" * 70)
    print("ENCLAVE SETTLEMENT GENERATOR - Complete Implementation Demo")
    print("=" * 70)
    print()

    # Create system
    system = EnclaveGenerator()

    # Generate one settlement of each type
    print("GENERATING ALL 6 SETTLEMENT TYPES")
    print("=" * 70)

    settlements_by_type = {}
    for settlement_type in SettlementType:
        settlement = system.generate_settlement(
            settlement_type=settlement_type,
            seed=42000 + seed_from_text(settlement_type.value) % 1000,
        )
        settlements_by_type[settlement_type] = settlement
        print(f"\n✓ {settlement_type.name:15} | {settlement.name}")

    # Demonstrate detailed output for key types
    print("\n" + "=" * 70)
    print("DETAILED EXAMPLES")
    print("=" * 70)

    # Trading Post detail
    post = settlements_by_type[SettlementType.TRADING_POST]
    print(f"\n--- TRADING POST: {post.name} ---")
    print(f"Location: {post.location}")
    print(f"Size: {post.size}")
    print(f"Shops: {', '.join(post.shops[:5])}...")
    print(f"Lore:\n{post.lore.en[:300]}...")

    # City detail (with districts)
    city = settlements_by_type[SettlementType.CITY]
    print(f"\n--- CITY: {city.name} ---")
    print(f"Location: {city.location}")
    print(f"Size: {city.size}")
    if hasattr(city, "districts"):
        print(f"Districts: {len(city.districts)}")
        for i, district in enumerate(city.districts[:3], 1):
            print(f"  {i}. {district.get('name', 'Unknown')}")
    print(f"Lore:\n{city.lore.en[:300]}...")

    # Fortification detail (with garrison)
    fort = settlements_by_type[SettlementType.FORTIFICATION]
    print(f"\n--- FORTIFICATION: {fort.name} ---")
    print(f"Location: {fort.location}")
    print(f"Size: {fort.size}")
    if hasattr(fort, "garrison_size"):
        print(f"Garrison: {fort.garrison_size}")
    if hasattr(fort, "purpose"):
        print(f"Purpose: {fort.purpose}")
    print(f"Lore:\n{fort.lore.en[:300]}...")

    # Export demonstration
    print("\n" + "=" * 70)
    print("EXPORT FORMATS")
    print("=" * 70)

    # JSON export
    print("\n--- JSON EXPORT (Trading Post) ---")
    json_str = system.export_to_json(post)
    print(json_str[:500] + "...")

    # Text export
    print("\n--- TEXT EXPORT (City) ---")
    text_str = system.export_to_text(city)
    print(text_str[:300] + "...")

    # Batch generation statistics
    print("\n" + "=" * 70)
    print("BATCH GENERATION STATISTICS")
    print("=" * 70)

    print("\nGenerating 30 mixed settlements...")
    types_list = list(SettlementType)
    type_counts = {t: 0 for t in types_list}

    for i in range(30):
        stype = types_list[i % len(types_list)]
        system.generate_settlement(settlement_type=stype, seed=5000 + i)
        type_counts[stype] += 1

    print("\nGenerated settlements by type:")
    for stype, count in sorted(type_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {stype.name:15} : {count:2} settlements")

    print("\n" + "=" * 70)
    print("✅ SYSTEM OPERATIONAL - All 6 settlement types working!")
    print("=" * 70)


if __name__ == "__main__":
    main()
