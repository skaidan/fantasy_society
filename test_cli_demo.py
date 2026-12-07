#!/usr/bin/env python3
"""
Demo script showing CLI output without interactive input
"""

from enclave_cli import EnclaveCLI
from enclave_autobuild_system import SettlementType

def demo_simple_generation():
    """Demo: Simple settlement generation"""
    print("\n" + "=" * 70)
    print("DEMO 1: FORTIFICATION GENERATION (Seed 6578)")
    print("=" * 70)
    
    cli = EnclaveCLI()
    
    # Generate fortification with seed 6578
    settlement = cli.system.generate_settlement(SettlementType.FORTIFICATION, seed=6578)
    
    cli.last_settlement = settlement
    cli.display_settlement(settlement, show_full=True)


def demo_batch_generation():
    """Demo: Batch generation"""
    print("\n" + "=" * 70)
    print("DEMO 2: BATCH GENERATION (3 Fortifications)")
    print("=" * 70)
    
    cli = EnclaveCLI()
    
    settlements = cli.system.generate_multiple(3, SettlementType.FORTIFICATION)
    
    print(f"\nGenerated {len(settlements)} fortifications:\n")
    for i, settlement in enumerate(settlements, 1):
        print(f"{i}. {settlement.name}")
        print(f"   Location: {settlement.location}")
        print(f"   Garrison: {settlement.garrison_size} ({settlement.garrison_soldiers} soldiers)")
        print(f"   Purpose: {settlement.purpose}")
        print()


def demo_all_types():
    """Demo: All settlement types"""
    print("\n" + "=" * 70)
    print("DEMO 3: ALL 6 SETTLEMENT TYPES")
    print("=" * 70)
    
    cli = EnclaveCLI()
    
    for stype in SettlementType:
        settlement = cli.system.generate_settlement(stype, seed=42)
        print(f"\n{stype.name}:")
        print(f"  Name: {settlement.name}")
        print(f"  Location: {settlement.location}")
        
        # Type-specific info
        if hasattr(settlement, 'districts'):
            print(f"  Districts: {len(settlement.districts)}")
        if hasattr(settlement, 'garrison_size'):
            print(f"  Garrison: {settlement.garrison_size}")
        if hasattr(settlement, 'shops'):
            print(f"  Shops: {len(settlement.shops)}")


def demo_comparison():
    """Demo: Compare fortifications with different seeds"""
    print("\n" + "=" * 70)
    print("DEMO 4: FORTIFICATION COMPARISON (Different Seeds)")
    print("=" * 70)
    
    cli = EnclaveCLI()
    
    for seed in [6578, 1234, 999]:
        fort = cli.system.generate_settlement(SettlementType.FORTIFICATION, seed=seed)
        print(f"\n--- Seed {seed} ---")
        print(f"Name: {fort.name}")
        print(f"Garrison: {fort.garrison_size} ({fort.garrison_soldiers} soldiers)")
        print(f"Purpose: {fort.purpose}")
        print(f"Morale: {fort.morale} | Condition: {fort.condition}")
        print(f"\nNarrative preview:")
        print(f"  {fort.lore[:250]}...\n")


if __name__ == '__main__':
    print("\n" + "🎯 " * 20)
    print("ENCLAVE AUTOBUILD SYSTEM - CLI DEMONSTRATION")
    print("🎯 " * 20)
    
    demo_simple_generation()
    demo_batch_generation()
    demo_all_types()
    demo_comparison()
    
    print("\n" + "=" * 70)
    print("✅ DEMO COMPLETE")
    print("=" * 70)
    print("\nTo use the interactive CLI:")
    print("  python3 enclave_cli.py")
    print()

