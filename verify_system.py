#!/usr/bin/env python3
"""
Final verification script for Enclave Autobuild System
"""

from enclave_autobuild_system import EnclavAutobuildSystem, SettlementType
import json

def verify_system():
    """Verify all system components"""
    print("\n" + "=" * 70)
    print("ENCLAVE AUTOBUILD SYSTEM - FINAL VERIFICATION")
    print("=" * 70)
    
    system = EnclavAutobuildSystem()
    errors = []
    
    # Check 1: All types in registry
    print("\n✓ Checking generator registry...")
    expected_types = {
        'TRADING_POST', 'VILLAGE', 'VILLA', 'CITY', 'CAPITAL', 'FORTIFICATION'
    }
    registered_types = {t.name for t in system.generators.keys()}
    if registered_types == expected_types:
        print(f"  ✅ All 6 settlement types registered")
    else:
        errors.append(f"Missing types: {expected_types - registered_types}")
    
    # Check 2: Each type generates
    print("\n✓ Checking settlement generation...")
    for stype in SettlementType:
        try:
            s = system.generate_settlement(stype, seed=42)
            if not s.name or not s.lore:
                errors.append(f"{stype.name}: Missing name or lore")
            else:
                print(f"  ✅ {stype.name:15} → {s.name}")
        except Exception as e:
            errors.append(f"{stype.name}: {e}")
    
    # Check 3: Export formats
    print("\n✓ Checking export formats...")
    test_settlement = system.generate_settlement(SettlementType.CITY, seed=42)
    
    try:
        json_str = system.export_to_json(test_settlement)
        json.loads(json_str)
        print(f"  ✅ JSON export works ({len(json_str)} bytes)")
    except Exception as e:
        errors.append(f"JSON export: {e}")
    
    try:
        text_str = system.export_to_text(test_settlement)
        if len(text_str) > 0:
            print(f"  ✅ Text export works ({len(text_str)} bytes)")
        else:
            errors.append("Text export empty")
    except Exception as e:
        errors.append(f"Text export: {e}")
    
    try:
        both = system.export_to_both(test_settlement)
        if 'json' in both and 'text' in both:
            print(f"  ✅ Dual export works")
        else:
            errors.append("Dual export missing formats")
    except Exception as e:
        errors.append(f"Dual export: {e}")
    
    # Check 4: Batch generation
    print("\n✓ Checking batch operations...")
    try:
        batch = system.generate_multiple(10, SettlementType.VILLAGE)
        if len(batch) == 10:
            print(f"  ✅ Batch generation works (10 villages)")
        else:
            errors.append(f"Batch returned {len(batch)} instead of 10")
    except Exception as e:
        errors.append(f"Batch generation: {e}")
    
    # Check 5: Reproducibility
    print("\n✓ Checking reproducibility...")
    try:
        s1 = system.generate_settlement(SettlementType.CITY, seed=99999)
        s2 = system.generate_settlement(SettlementType.CITY, seed=99999)
        if s1.name == s2.name and s1.lore == s2.lore:
            print(f"  ✅ Reproducibility verified (same seed = same settlement)")
        else:
            errors.append("Reproducibility failed")
    except Exception as e:
        errors.append(f"Reproducibility: {e}")
    
    # Check 6: Type-specific features
    print("\n✓ Checking type-specific features...")
    features_ok = True
    
    # City should have districts
    city = system.generate_settlement(SettlementType.CITY, seed=42)
    if hasattr(city, 'districts') and len(city.districts) > 0:
        print(f"  ✅ City has {len(city.districts)} districts")
    else:
        features_ok = False
        errors.append("City missing districts")
    
    # Fortification should have garrison
    fort = system.generate_settlement(SettlementType.FORTIFICATION, seed=42)
    if hasattr(fort, 'garrison_size'):
        print(f"  ✅ Fortification has garrison size: {fort.garrison_size}")
    else:
        features_ok = False
        errors.append("Fortification missing garrison")
    
    # Trading Post should have shops
    post = system.generate_settlement(SettlementType.TRADING_POST, seed=42)
    if hasattr(post, 'shops') and len(post.shops) > 0:
        print(f"  ✅ Trading Post has {len(post.shops)} shops")
    else:
        features_ok = False
        errors.append("Trading Post missing shops")
    
    # Summary
    print("\n" + "=" * 70)
    if not errors:
        print("✅ VERIFICATION COMPLETE - ALL SYSTEMS OPERATIONAL")
        print("=" * 70)
        print(f"""
System Status:
  ✓ 6/6 settlement types working
  ✓ Export formats operational
  ✓ Batch generation functional
  ✓ Reproducibility verified
  ✓ Type-specific features present
  
Ready for production use!
""")
        return True
    else:
        print("❌ VERIFICATION FAILED")
        print("=" * 70)
        print("Errors found:")
        for error in errors:
            print(f"  - {error}")
        return False

if __name__ == '__main__':
    success = verify_system()
    exit(0 if success else 1)
