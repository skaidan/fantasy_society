# Fantasy Society - Examples

This document shows real examples of using the Fantasy Society system.

## Example 1: Interactive CLI Settlement Generation

### Command
```bash
$ python3 -m enclave_autobuild_cli
```

### Session
```
======================================================================
           ENCLAVE AUTOBUILD SYSTEM - Interactive Generator           
======================================================================

Enter settlement name (or press Enter for random): Fort Blackwood
Enter seed for reproducibility (or press Enter for random): 6578

Generating settlement...

✓ Settlement generated successfully!

Settlement: Fort Blackwood
Type: FORTIFICATION
Location: Plains Fort
Size: Small
Age: Recent
Specialty: Trade checkpoint
Visitor Flow: High - Open to merchants/officials
Attitude: Tense
Crime Rate: Moderate - Some petty crime
Wealth: Poor - Basic supplies only
Shops: 1 | Services: 5 | Worship: 2
```

## Example 2: Python Generation with Full Details

### Code
```python
from enclave_autobuild import EnclaveLoreGenerator

# Create generator with seed
generator = EnclaveLoreGenerator(seed=6578)

# Generate settlement
settlement = generator.generate(
    name="Fort Blackwood",
    settlement_type="FORTIFICATION",
    seed=6578
)

# Print all details
data = settlement.to_dict()
for key, value in data.items():
    print(f"{key}: {value}")
```

### Output
```python
{
    'name': 'Fort Blackwood',
    'settlement_type': 'FORTIFICATION',
    'location': 'Plains Fort',
    'size': 'Small',
    'age': 'Recent',
    'specialty': 'Trade checkpoint',
    'visitor_flow': 'High - Open to merchants/officials',
    'attitude': 'Tense',
    'crime_rate': 'Moderate - Some petty crime',
    'wealth': 'Poor - Basic supplies only',
    'num_shops': 1,
    'num_services': 5,
    'num_worship': 2,
    'description': '...'  # Full lore description
}
```

## Example 3: City-Enclave Integration

### Command
```bash
$ python3 city_enclave_integration.py
```

### Output Console
```
City map bounds: ((-4377.401, -4416.264), (4546.282, 2660.499))
City map center: MapCoordinate(x=84.44050000000016, y=-877.8825000000002, district=None)
Added Fort #648 with 19 buildings
Added City #648 with 33 buildings
Added Village #648 with 15 buildings

Exported to:
  - city_enclaves.geojson (view in QGIS or geojson.io)
  - city_enclaves_report.txt (text report)
```

### Generated Files

#### city_enclaves_report.txt (excerpt)
```
==========================================================================================
CITY-ENCLAVE INTEGRATION REPORT
==========================================================================================

MAP INFORMATION
------------------------------------------------------------------------------------------
Bounds: ((-4377.401, -4416.264), (4546.282, 2660.499))
Center: (84.44, -877.88)
City Buildings on map: 4861

GENERATED ENCLAVES
------------------------------------------------------------------------------------------

1. Fort #648
   Type: FORTIFICATION
   Location: (84.44, -877.88)
   Buildings: 19

   Buildings in this enclave:
   MILITARY (7):
     • Barracks                       (96.1, -866.2)
     • Armory                         (181.3, -781.1)
     • Training Grounds               (110.9, -851.4)
     • Watchtowers                    (90.4, -871.9)
     • Walls                          (89.2, -873.1)
     • Stables                        (114.3, -848.5)
     • Guard Posts                    (103.2, -858.1)
   
   SERVICE (5):
     • Quartermaster                  (166.1, -796.2)
     • Tavern                         (114.7, -847.6)
     • Healer                         (129.7, -832.6)
     • Armorer                        (131.8, -830.5)
     • Blacksmith                     (100.9, -861.5)
   
   SHOP (1):
     • Herbalist                      (139.5, -822.8)
   
   SUPPORT (4):
     • Chapel                         (126.7, -835.6)
     • Infirmary                      (86.9, -875.4)
     • Kitchen                        (115.9, -846.4)
     • Command Center                 (145.5, -816.8)
   
   WORSHIP (2):
     • Chapel                         (120.6, -841.8)
     • Shrine                         (131.1, -831.2)

2. City #648
   Type: CITY
   Location: (84.44, -877.88)
   Buildings: 33

   Buildings in this enclave:
   SERVICE (8):
     • Healers                        (139.0, -823.3)
     • Mages Guild                    (98.7, -863.6)
     • Stables                        (183.0, -779.3)
     • Blacksmith                     (132.0, -830.3)
     • Caravan Master                 (86.2, -876.1)
     • Courier Service                (95.1, -865.4)
     • Water Carriers                 (108.5, -852.8)
     • Bookbinder                     (142.3, -820.0)
   
   SHOP (20):
     • Carpenter                      (165.6, -796.7)
     • Armor Smith                    (140.2, -822.1)
     • Potter                         (187.3, -775.0)
     • Bank                           (97.4, -864.9)
     • Library                        (99.0, -863.3)
     ... (15 more shops)
   
   WORSHIP (5):
     • Shrines                        (143.1, -819.3)
     • Altars                         (140.9, -821.4)
     • Sacred Sites                   (137.5, -824.8)
     • Great Temple                   (128.5, -833.9)
     • Cathedral                      (130.6, -831.7)

3. Village #648
   Type: VILLAGE
   Location: (84.44, -877.88)
   Buildings: 15
   ...
```

#### city_enclaves.geojson (snippet)
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {
        "type": "Point",
        "coordinates": [84.44, -877.88]
      },
      "properties": {
        "name": "Fort #648",
        "type": "FORTIFICATION",
        "size": "Small",
        "population": 150,
        "prosperity": "Poor",
        "government": "Military Command",
        "buildings_count": 19,
        "building_categories": {
          "MILITARY": 7,
          "SERVICE": 5,
          "SHOP": 1,
          "SUPPORT": 4,
          "WORSHIP": 2
        }
      }
    },
    ...
  ]
}
```

## Example 4: Custom Python Integration Workflow

### Code
```python
from city_enclave_integration import CityEnclaveIntegration
from city_loader import CityData

# Step 1: Load city data
city = CityData.load_from_json("my_city.json")
print(f"City loaded: {len(city.buildings)} buildings")
print(f"Map bounds: {city.get_map_bounds()}")

# Step 2: Create integration
integration = CityEnclaveIntegration(city_data=city)

# Step 3: Generate enclaves with specific types
enclaves = integration.generate_enclaves(
    settlement_types=["FORTIFICATION", "CITY", "VILLAGE"],
    num_per_type=2,  # 2 of each type
    seed=6578
)

print(f"\nGenerated {len(enclaves)} enclaves:")

# Step 4: Access enclave details
for enclave in enclaves:
    print(f"\n{enclave.name} ({enclave.settlement_type})")
    print(f"  Location: ({enclave.location.x}, {enclave.location.y})")
    print(f"  Size: {enclave.size}")
    print(f"  Population: {enclave.population}")
    print(f"  Specialty: {enclave.specialty}")
    print(f"  Crime Rate: {enclave.crime_rate}")
    print(f"  Wealth: {enclave.wealth}")
    print(f"  Buildings: {len(enclave.buildings)}")
    
    # Print building details
    if enclave.buildings:
        print(f"  Building categories:")
        from collections import Counter
        categories = Counter(b.category for b in enclave.buildings)
        for category, count in categories.items():
            print(f"    - {category}: {count}")

# Step 5: Export to multiple formats
integration.export_to_geojson("my_city_enclaves.geojson")
integration.export_to_text_report("my_city_enclaves.txt")
integration.export_to_dict("my_city_enclaves.json")

print("\nExported to:")
print("  - my_city_enclaves.geojson (open in QGIS)")
print("  - my_city_enclaves.txt (view in text editor)")
print("  - my_city_enclaves.json (use in Python/JS)")
```

### Output
```
City loaded: 4861 buildings
Map bounds: ((-4377.401, -4416.264), (4546.282, 2660.499))

Generated 6 enclaves:

Fort #648 (FORTIFICATION)
  Location: (84.44, -877.88)
  Size: Small
  Population: 150
  Specialty: Trade checkpoint
  Crime Rate: Moderate
  Wealth: Poor
  Buildings: 19
  Building categories:
    - MILITARY: 7
    - SERVICE: 5
    - SHOP: 1
    - SUPPORT: 4
    - WORSHIP: 2

[... more enclaves ...]

Exported to:
  - my_city_enclaves.geojson (open in QGIS)
  - my_city_enclaves.txt (view in text editor)
  - my_city_enclaves.json (use in Python/JS)
```

## Example 5: Visualizing in QGIS

1. Open QGIS
2. Click Layer → Add Layer → Add Vector Layer
3. Select `city_enclaves.geojson`
4. Enclaves appear as points on the map with:
   - Settlement name and type
   - Building counts by category
   - Prosperity and government info

## Example 6: Visualizing in geojson.io

1. Visit https://geojson.io
2. Click "Open" and select `city_enclaves.geojson`
3. Or paste the GeoJSON directly in the editor
4. View enclaves on interactive map

## Example 7: Different Settlement Types

### TRADING_POST
```
Type: TRADING_POST
Location: Forest Outpost
Size: Tiny
Specialty: Exotic goods
Wealth: Moderate
Shops: 8
```

### PUEBLO
```
Type: PUEBLO
Location: River Settlement
Size: Small
Specialty: Agriculture
Wealth: Poor
Shops: 3
```

### VILLA
```
Type: VILLA
Location: Hillside Manor
Size: Medium
Specialty: Craftsmanship
Wealth: Moderate
Shops: 12
```

### FORTRESS
```
Type: FORTRESS
Location: Mountain Peak
Size: Large
Specialty: Defense
Wealth: Rich
Shops: 2
Services: 15
```

### CITY
```
Type: CITY
Location: Crossroads
Size: Large
Specialty: Commerce
Wealth: Rich
Shops: 50+
Services: 30+
```

## Tips & Tricks

### Generate reproducible results with seeds
```bash
# Same seed = same settlement
python3 -m enclave_autobuild_cli
# Enter: "My Fort"
# Enter: "12345"
```

### Batch generate enclaves
```python
integration = CityEnclaveIntegration("city.json")
for i in range(10):
    enclaves = integration.generate_enclaves(
        settlement_types=["TRADING_POST"],
        num_per_type=1,
        seed=1000 + i  # Different seed for variation
    )
```

### Filter buildings by type
```python
city = CityData.load_from_json("city.json")

# Get only military buildings
military = city.get_buildings_by_category("MILITARY")

# Get only shops
shops = city.get_buildings_by_type("SHOP")

# Find buildings near a location
nearby = city.get_buildings_near((x, y), radius=200)
```

## Next Steps

1. **Generate your city** - Export from Medieval Fantasy City Generator as JSON
2. **Run integration** - `python3 city_enclave_integration.py`
3. **View in QGIS** - Open the GeoJSON in QGIS for spatial analysis
4. **Customize** - Edit `enclaves.md` to adjust settlement descriptions
5. **Extend** - Use the Python API to build on top of this system

For complete documentation, see [INTEGRATION_GUIDE.md](./INTEGRATION_GUIDE.md)
