# fantasy_society
Society generator for fantasy worlds.

## Watabou city connector

Export a city from the [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator) as GeoJSON, then:

```python
from fantasy_society import load_city
city = load_city("my_city.json")
print(city.name, len(city.buildings), city.has_walls)
```
# Fantasy Society

A tool to generate rich fantasy societies based on cities created by [watabou's Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator).

## 🎯 Goal

Export a city from the Medieval Fantasy City Generator as JSON, then generate a complete fantasy society connected to that city—including factions, NPCs, cultures, economies, and conflicts.

## 🛣️ Integration Roadmap

This project is currently in the planning phase. We're building integration with the Medieval Fantasy City Generator through 4 phases:

### Phase 1: Research & Analysis 🔍
Understand the JSON format exported by the city generator.
- Research the watabou generator's JSON export format
- Generate sample cities and analyze their structure
- Document the complete JSON schema

### Phase 2: Project Setup & Infrastructure 🏗️
Build the TypeScript foundation.
- Initialize project with TypeScript, testing, linting
- Create TypeScript models for city entities
- Build a robust JSON parser

### Phase 3: Integration & Generation 🎭
Create the society generation engine.
- Design society data model
- Map city data to society structures
- Implement generation algorithms

### Phase 4: Polish & Release ✨
Complete testing, documentation, and examples.
- Comprehensive test suite
- User documentation
- Example outputs and showcase

**Estimated Timeline**: 2-3 weeks

For detailed roadmap, see [INTEGRATION_ROADMAP.md](./docs/INTEGRATION_ROADMAP.md) (coming soon)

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

### Installation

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

```typescript
import { NPCGenerator, FactionGenerator, SocietyGenerator } from './src/generators';

// Generate NPCs
const npcGen = new NPCGenerator({ seed: 12345 });
const npcs = npcGen.generateNPCs(50, ['faction_1', 'faction_2']);

// Generate factions
const factionGen = new FactionGenerator({ seed: 12345 });
const factions = factionGen.generateFactions(5);

// Generate complete society
const societyGen = new SocietyGenerator({ seed: 12345 });
const society = societyGen.generate('The Great Kingdom');
const report = societyGen.generateReport(society);

console.log(`Generated society: ${society.name}`);
console.log(`NPCs: ${society.npcs.length}`);
console.log(`Factions: ${society.factions.length}`);
console.log(`Conflicts: ${society.conflicts.length}`);
```

### Available Commands

```bash
npm run build        # Compile TypeScript to JavaScript
npm run test         # Run all tests (Jest)
npm run test:watch   # Watch mode for tests
npm run lint         # Check code quality (ESLint)
npm run format       # Auto-format code (Prettier)
npm run dev          # Run with ts-node
npm run docs         # Generate API documentation
```

## 📖 Documentation

- **[JSON_SCHEMA.md](./docs/JSON_SCHEMA.md)** - Medieval Fantasy City Generator JSON format
- **[INTEGRATION_ROADMAP.md](./docs/INTEGRATION_ROADMAP.md)** - Detailed project roadmap
- **[PHASE2_COMPLETE.md](./docs/PHASE2_COMPLETE.md)** - Phase 2 completion details

## 🧪 Testing

The project includes comprehensive test coverage:

```bash
# Run all tests
npm run test

# Run specific test suite
npm test -- NPCGenerator

# Watch mode
npm run test:watch
```

**Current Status**: ✅ 150/150 tests passing

## 📊 Current Implementation Status

### ✅ Completed
- **Phase 1**: Research & JSON format analysis
- **Phase 2**: TypeScript infrastructure & base generators
  - ✅ NPCGenerator (30 tests)
  - ✅ FactionGenerator (20 tests)
  - ✅ City parser & validator (20 tests)
  - ✅ Geometry utilities (23 tests)

### ⏳ In Progress
- **Phase 3**: Society generation systems
  - Economy system
  - Social hierarchy
  - Culture system
  - Conflict generation
  - City→Society integration

## 🤝 Contributing

This is an active development project. For Phase 3 implementation details, see:
- [docs/PHASE3_PLAN.md](./docs/PHASE3_PLAN.md)
- [docs/PHASE3_QUICKSTART.md](./docs/PHASE3_QUICKSTART.md)

## 📄 License

See LICENSE file
