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

## 📋 Project Structure (Coming Soon)

```
src/
├── models/           # TypeScript interfaces for city JSON
├── parsers/          # JSON parsing logic
├── services/         # Business logic
├── generators/       # Society generation algorithms
└── types/            # Shared types
tests/
docs/
samples/              # Sample city JSON exports
```

## 🤝 Contributing

This is an active development project. Check the roadmap for contribution opportunities.

## 📄 License

See LICENSE file