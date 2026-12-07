# Fantasy Society

A tool to generate rich fantasy societies based on cities created by [watabou's Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator).

## 🎯 Goal

Export a city from the Medieval Fantasy City Generator as JSON, then generate a complete fantasy society connected to that city—including enclaves, lore, factions, NPCs, cultures, economies, and conflicts.

## 🏗️ System Components

### 1. **Enclave Autobuild System** (Python) ✨ NEW
Procedurally generates fantasy settlements with lore based on `enclaves.md` and `Enclave_analysis.md`.

**Settlement Types**:
- Trading Posts - Commercial hubs
- Pueblos - Small settlements
- Villas - Medium settlements
- Fortresses - Military strongholds
- Cities - Large urban centers
- Fortifications - Defensive structures
- Villages - Rural settlements

**Usage**:
```bash
# Interactive CLI
python3 -m enclave_autobuild_cli

# Generate in Python
from enclave_autobuild import EnclaveLoreGenerator
gen = EnclaveLoreGenerator(seed=12345)
settlement = gen.generate("My Fort", settlement_type="FORTIFICATION")
print(settlement.to_dict())
```

### 2. **City-Enclave Integration** (Python) ✨ NEW
Maps Medieval Fantasy City Generator data to procedurally generated enclaves.

**Features**:
- Load city JSON and extract buildings
- Place enclaves at city coordinates
- Associate city buildings with enclave types
- Export to GeoJSON (for QGIS, geojson.io) or text reports

**Usage**:
```bash
# Generate enclaves in city
python3 city_enclave_integration.py

# Custom generation in Python
from city_enclave_integration import CityEnclaveIntegration
integration = CityEnclaveIntegration(city_json_path="city.json")
integration.generate_enclaves(["FORTIFICATION", "CITY", "VILLAGE"], num_per_type=1, seed=6578)
integration.export_to_geojson("output.geojson")
integration.export_to_text_report("output.txt")
```

### 3. **TypeScript Society Generation** (Planned)
Build upon enclave data to generate complete societies with NPCs, factions, and conflicts.

## 📋 Project Structure

```
src/
├── types/            # TypeScript type definitions
├── models/           # City and Society models
├── parsers/          # JSON parsing logic
├── validators/       # Schema validation
├── generators/       # Generation algorithms
│   ├── NPCGenerator.ts
│   ├── FactionGenerator.ts
│   ├── SocietyGenerator.ts
│   └── index.ts
├── utils/            # Utility functions (geometry, etc.)
└── index.ts
tests/                # Comprehensive test suite (150+ tests)
docs/                 # Documentation
samples/              # Sample city JSON exports
```

## 🚀 Quick Start

### Python: Enclave Generation

```bash
# Interactive CLI
python3 -m enclave_autobuild_cli

# Or generate enclaves in a city
python3 city_enclave_integration.py
```

### TypeScript: Society Generation (Coming Soon)

```bash
# Clone the repository
git clone https://github.com/skaidan/fantasy_society.git
cd fantasy_society

# Install dependencies
npm install

# Build the project
npm run build

# Run tests
npm run test
```

### Basic Usage

**Python - Enclave Generator**:
```python
from enclave_autobuild import EnclaveLoreGenerator

# Generate a settlement
generator = EnclaveLoreGenerator(seed=12345)
settlement = generator.generate(
    name="Fort Blackwood",
    settlement_type="FORTIFICATION",
    seed=12345
)

# Access settlement data
print(f"{settlement.name} ({settlement.settlement_type})")
print(f"Location: {settlement.location}")
print(f"Size: {settlement.size}")
print(f"Specialty: {settlement.specialty}")
print(f"Crime Rate: {settlement.crime_rate}")
print(f"Wealth: {settlement.wealth}")
print(f"Buildings: Shops={settlement.num_shops}, Services={settlement.num_services}, Worship={settlement.num_worship}")
```

**Python - City Integration**:
```python
from city_enclave_integration import CityEnclaveIntegration

# Load a city and generate enclaves
integration = CityEnclaveIntegration(city_json_path="my_city.json")
enclaves = integration.generate_enclaves(
    settlement_types=["FORTIFICATION", "CITY", "VILLAGE"],
    num_per_type=1,
    seed=6578
)

# Export results
integration.export_to_geojson("city_enclaves.geojson")  # For QGIS, geojson.io
integration.export_to_text_report("city_enclaves.txt")
integration.export_to_dict("city_enclaves.json")
```

## 🎮 Examples

### Generate a Society from a City

```typescript
import { City } from './src/models/City';
import { CityEnclavesIntegration } from './src/services/CityEnclavesIntegration';

// Load a city exported from Medieval Fantasy City Generator
const cityData = JSON.parse(fs.readFileSync('my_city.json'));
const city = new City(cityData);

// Generate enclaves for the city
const integration = new CityEnclavesIntegration(city, 42);
const mapping = integration.generateCityEnclaves('My City');

// Access generated enclaves
mapping.enclaves.forEach(enclave => {
  console.log(`${enclave.name}: ${enclave.population} inhabitants`);
  console.log(`- Culture: ${enclave.features.culture}`);
  console.log(`- Prosperity: ${enclave.features.prosperity}`);
  console.log(`- Government: ${enclave.features.governmentType}`);
});
```

### Run Live Examples

```bash
# Generate a society from scratch
npx tsx example.mjs

# Generate trading posts (enclaves)
npx tsx example-enclaves.mjs

# Integrate city with enclaves
npx tsx example-city-integration.js
```

Each example shows different capabilities of the system.

## 📖 Documentation

- **[INTEGRATION_GUIDE.md](./INTEGRATION_GUIDE.md)** - Complete guide to city-enclave integration (Python)
- **[JSON_SCHEMA.md](./docs/JSON_SCHEMA.md)** - Medieval Fantasy City Generator JSON format
- **[enclaves.md](./enclaves.md)** - Settlement type definitions and lore
- **[Enclave_analysis.md](./Enclave_analysis.md)** - Analysis of settlement characteristics

## 📊 Current Implementation Status

### ✅ Completed (Python)
- **Enclave Autobuild System**
  - ✅ 7 settlement types (trading posts, pueblos, villas, fortresses, cities, fortifications, villages)
  - ✅ Procedural lore generation from enclaves.md and Enclave_analysis.md
  - ✅ Interactive CLI with seed control for reproducibility
  - ✅ Rich settlement data (location, size, age, specialty, attitude, crime, wealth, buildings)

- **City-Enclave Integration**
  - ✅ Load Medieval Fantasy City Generator JSON
  - ✅ Extract and categorize buildings (MILITARY, SERVICE, SHOP, WORSHIP, SUPPORT)
  - ✅ Place enclaves at city coordinates
  - ✅ Spatial building association
  - ✅ GeoJSON export (for QGIS, geojson.io, Google Earth)
  - ✅ Text report export
  - ✅ Python dict export

### ⏳ In Progress (TypeScript)
- Build TypeScript integration layer
- Generate NPCs within enclaves
- Create factions based on enclave culture
- Build economy system
- Implement conflict generation

## 🤝 Contributing

This is an active development project. Work on:
- Python: Enclave generation and city integration (✅ Complete)
- TypeScript: Society generation, NPCs, factions, conflicts (In Progress)

For detailed implementation, see:
- [INTEGRATION_GUIDE.md](./INTEGRATION_GUIDE.md) - How to use Python components
- [docs/](./docs/) - Additional documentation

## 📄 License

See LICENSE file
