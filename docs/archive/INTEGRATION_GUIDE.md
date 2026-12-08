# City-Enclave Integration Guide

This guide explains how the Fantasy Society system integrates Medieval Fantasy City Generator data with the Enclave autobuild system.

## Overview

The system consists of three main components:

1. **City Generator** - Loads JSON data from Medieval Fantasy City Generator
2. **Enclave Autobuild** - Generates fantasy settlements with rich lore
3. **Integration Layer** - Maps enclaves to city buildings and coordinates

## Components

### 1. City Data (`city_loader.py`)

Loads city data from JSON files exported by the Medieval Fantasy City Generator.

```python
from city_loader import CityData

# Load a city
city = CityData.load_from_json("path/to/city.json")

# Access city properties
print(f"Buildings: {len(city.buildings)}")
print(f"Map bounds: {city.get_map_bounds()}")
print(f"Map center: {city.get_center()}")

# Find buildings by type
shops = city.get_buildings_by_type("SHOP")
military = city.get_buildings_by_category("MILITARY")

# Find buildings near a location
nearby = city.get_buildings_near((x, y), radius=200)
```

### 2. Enclave Autobuild (`enclave_autobuild.py`)

Generates settlements with procedurally generated lore from enclaves.md and Enclave_analysis.md.

Settlement types:
- **TRADING_POST** - Commercial hubs
- **PUEBLO** - Small settlements
- **VILLA** - Medium settlements
- **FORTRESS** - Military strongholds
- **CITY** - Large urban centers
- **FORTIFICATION** - Defensive structures
- **VILLAGE** - Rural settlements

```python
from enclave_autobuild import EnclaveLoreGenerator

# Generate a settlement
generator = EnclaveLoreGenerator(seed=12345)
settlement = generator.generate(
    name="My Settlement",
    settlement_type="FORTIFICATION",
    seed=12345
)

print(settlement.to_dict())
```

### 3. Integration System (`city_enclave_integration.py`)

Maps enclaves into city coordinates and generates comprehensive reports.

```python
from city_enclave_integration import CityEnclaveIntegration

# Create integration
integration = CityEnclaveIntegration(
    city_json_path="path/to/city.json",
    output_format="both"  # or "geojson", "text", "dict"
)

# Generate enclaves at city locations
enclaves = integration.generate_enclaves(
    settlement_types=["FORTIFICATION", "CITY", "VILLAGE"],
    num_per_type=1,
    seed=12345
)

# Export to GeoJSON (for QGIS, geojson.io)
integration.export_to_geojson("output.geojson")

# Export text report
integration.export_to_text_report("output.txt")
```

## Usage Examples

### Quick Start: Generate Enclaves in a City

```bash
python3 city_enclave_integration.py
```

This will:
1. Load city data from `city.json` (if exists)
2. Generate 3 default enclaves (Fort, City, Village)
3. Export to `city_enclaves.geojson` and `city_enclaves_report.txt`

### CLI: Interactive Settlement Generator

```bash
python3 -m enclave_autobuild_cli
```

The CLI shows:
- Settlement name and type
- Location and size information
- Age and specialty
- Visitor flow and attitude
- Crime rate and wealth
- Detailed building counts by category

### Python: Full Integration Workflow

```python
from city_enclave_integration import CityEnclaveIntegration
from city_loader import CityData

# Load city
city = CityData.load_from_json("city.json")

# Create integration
integration = CityEnclaveIntegration(city_data=city)

# Generate enclaves
enclaves = integration.generate_enclaves(
    settlement_types=["FORTIFICATION", "CITY", "VILLAGE"],
    num_per_type=2,
    seed=6578
)

# Generate reports
integration.export_to_geojson("my_city_enclaves.geojson")
integration.export_to_text_report("my_city_enclaves.txt")
integration.export_to_dict("my_city_enclaves.json")

# Access enclave details
for enclave in enclaves:
    print(f"{enclave.name} ({enclave.settlement_type})")
    print(f"  Location: {enclave.location}")
    print(f"  Buildings: {len(enclave.buildings)}")
    print(f"  Specialty: {enclave.specialty}")
```

## File Formats

### Output: GeoJSON

Compatible with:
- **QGIS** - GIS analysis and visualization
- **geojson.io** - Web-based visualization
- **Google Earth** - 3D visualization
- **ArcGIS** - Professional GIS tools

Each enclave is a GeoJSON Feature with:
- `geometry`: Point coordinates or Polygon boundaries
- `properties`: Settlement data (name, type, size, age, lore, etc.)

### Output: Text Report

Human-readable format with:
- Map information and bounds
- Settlement summary for each enclave
- Building listings by category
- Coordinates for each building

### Output: Dictionary (Python)

Programmatic access to all enclave data:
```python
{
    "enclaves": [
        {
            "name": "Fort #648",
            "type": "FORTIFICATION",
            "location": {"x": 84.44, "y": -877.88},
            "buildings": [...],
            "lore": {...}
        },
        ...
    ],
    "map": {
        "bounds": {...},
        "center": {...}
    }
}
```

## Building Categories

Buildings from the city are organized by category:

- **MILITARY** - Barracks, Watchtowers, Training Grounds, Walls, etc.
- **SERVICE** - Healers, Blacksmiths, Stables, Taverns, Inns, etc.
- **SHOP** - Merchants, Libraries, Banks, Carpenters, Alchemists, etc.
- **WORSHIP** - Temples, Shrines, Altars, Sacred Sites, Cathedrals, etc.
- **SUPPORT** - Kitchens, Infirmaries, Quartermaster, Command Centers, etc.

## Lore Sources

Settlement lore is generated from:

1. **enclaves.md** - Base settlement descriptions and attributes
2. **Enclave_analysis.md** - Analysis of settlement types and characteristics
3. **Procedural generation** - Combines data with randomization (seeded for reproducibility)

## Integration Features

✅ **Spatial Integration** - Places enclaves at city coordinates
✅ **Building Mapping** - Associates city buildings with enclave types
✅ **Seed Control** - Reproducible generation with consistent seeds
✅ **Multiple Formats** - GeoJSON, text, and Python dict outputs
✅ **Lore-Based** - All settlement details from fantasy lore documents
✅ **Scalable** - Generate multiple enclaves per type
✅ **GIS-Compatible** - Export for professional geospatial tools

## Troubleshooting

### No buildings in enclave?

Check:
- City JSON is valid and contains building data
- Building radius is not too small
- Seed is generating proper building selection

### Coordinates not matching map?

Verify:
- City JSON has correct coordinate bounds
- Map center calculation is accurate
- Building coordinates are in city's coordinate system

### Poor lore quality?

Try:
- Different seed values
- Checking enclaves.md for settlement type definitions
- Increasing settlement size for more building variety

## Next Steps

- Visualize in QGIS: Open `city_enclaves.geojson` as a new layer
- Analyze in GeoJSON.io: Visit https://geojson.io and paste the file content
- Extend lore: Edit `enclaves.md` to customize settlement descriptions
- Customize building selection: Modify building radius or category filters

## Development

### Adding New Settlement Types

Edit `enclave_autobuild.py` and add to `SETTLEMENT_TYPES` dictionary.

### Custom Building Categories

Edit `city_loader.py` to add building type patterns.

### Integration Extensions

Subclass `CityEnclaveIntegration` to add custom export formats or analysis.
