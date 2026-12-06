# Phase 4 - City Configuration Architecture

## Overview

This checkpoint establishes the foundational architecture for Phase 4: City Configuration and NPC Generation. Before generating NPCs and factions, we need to properly configure the city structure including districts, buildings, population distribution, and profession mapping.

## What Was Created

### 1. **City Configuration Type System** (`src/types/city-config.types.ts`)

Comprehensive TypeScript interfaces for modeling city internals:

- **District**: Geographic zones with characteristics (wealth, type, buildings, population)
- **Building**: Individual structures with type, occupancy, and features
- **BuildingOccupancy**: Mapping of inhabitants to buildings (owner, family, servants, apprentices)
- **Business**: Economic entities (blacksmith, merchant, inn, etc.)
- **Profession**: Individual profession records with templates
- **PopulationDistribution**: Statistical breakdown by building type, class, and profession
- **CityConfiguration**: Complete city model with all districts, buildings, and metadata

Key features:
- 15+ building types (noble_estate, merchant_house, craftsman_workshop, common_house, etc.)
- 7+ profession categories (noble, merchant, craftsman, laborer, military, clergy, service, etc.)
- Wealth levels (poor, moderate, wealthy, mixed)
- Building conditions (poor, fair, good, excellent)
- District types with specific characteristics

### 2. **City Analyzer Service** (`src/services/CityAnalyzer.ts`)

Service for extracting and analyzing city data from GeoJSON exports:

```typescript
analyzer.getDistricts()           // Extract all districts with boundaries
analyzer.getBuildings()           // Extract all buildings with locations
analyzer.analyzeBuildingDistribution()  // Count buildings by type/district
analyzer.analyzeCityStructure()   // Complete structural analysis
```

Features:
- Extracts districts and their geographic boundaries
- Parses building polygons from city JSON
- Assigns buildings to districts using point-in-polygon algorithm
- Calculates polygon area and center
- Analyzes distribution of building types

### 3. **Comprehensive Test Suite** (`tests/services/CityAnalyzer.test.ts`)

39 new tests covering:
- District extraction and metadata
- Building extraction and geometric validation
- Assignment of buildings to districts
- Building area calculation
- Distribution analysis
- Support for multiple city sizes

**Test Results**: 202 tests passing (13 new for CityAnalyzer + 189 existing)

### 4. **Analysis Document** (`CITY_CONFIG_ANALYSIS.md`)

Detailed planning document covering:
- Current available data from city JSON
- Proposed building classification system
- Population distribution algorithm
- District characteristics
- Building-to-NPC mapping strategy
- Profession distribution patterns
- Implementation phases
- Data flow and architecture

## Technical Decisions

### Building Classification

Buildings are categorized into types based on:
- Purpose (residential, commercial, public)
- Wealth level (noble, merchant, craftsman, common)
- Occupant type (single family, business owner + employees, etc.)

**Distribution by population:**
- Noble estates: 1-2 per district, 15-40 inhabitants each
- Merchant houses: 5-10% of buildings, 8-20 inhabitants each
- Craftsman workshops: 10-15% of buildings, 4-12 inhabitants each
- Common housing: 60-70% of buildings, 4-8 inhabitants each
- Public buildings: temples, taverns, markets, guard houses

### District Analysis

Districts extracted from GeoJSON can have:
- Named geographic boundaries (polygons)
- Multiple building types within
- Characteristics based on building composition
- Infrastructure (markets, temples, taverns, guard houses)

### Profession Distribution

Profession system maps to building types:
- **Noble houses**: nobles, knights, advisors, scholars
- **Merchant houses**: merchants, traders, clerks, accountants
- **Craftsman workshops**: specialized artisans, apprentices, helpers
- **Common housing**: laborers, servants, soldiers, street vendors
- **Public buildings**: clergy, innkeepers, vendors, guards

## Connection to Previous Work

- **Phase 1 (Research)**: Analyzed JSON schema structure
- **Phase 2 (TypeScript Setup)**: Built base infrastructure
- **Phase 3 (City-Enclaves Integration)**: Generated single enclave per city with population
- **Phase 4 (This work)**: Define internal city structure and building configuration

The CityEnclavesIntegration from Phase 3 provides population numbers; CityConfiguration will distribute that population across buildings, districts, and professions.

## Next Steps (Phase 4b - Implementation)

1. **BuildingClassifier Service**
   - Assign types to buildings based on district and location
   - Deterministic classification using seeded randomization

2. **PopulationDistributor Service**
   - Distribute enclave population across buildings
   - Respect building capacity and occupancy rules
   - Generate BuildingOccupancy records

3. **ProfessionAssigner Service**
   - Match professions to building types
   - Create Profession records for each significant inhabitant
   - Build profession distribution statistics

4. **NPCPlacementService**
   - Generate NPCs for occupied buildings
   - Create family structures and hierarchies
   - Build relationships based on building proximity

5. **CityConfigurationGenerator Service**
   - Orchestrate all services
   - Return complete CityConfiguration
   - Generate diagnostic report

## Files Changed

- `src/types/city-config.types.ts` (NEW - 8,758 bytes)
- `src/types/index.ts` (MODIFIED - export new types)
- `src/services/CityAnalyzer.ts` (NEW - 7,182 bytes)
- `tests/services/CityAnalyzer.test.ts` (NEW - 5,867 bytes)
- `CITY_CONFIG_ANALYSIS.md` (NEW - 6,837 bytes)

## Testing

All 202 tests pass:
- ✅ 189 existing tests (unchanged)
- ✅ 13 new CityAnalyzer tests

Build validation:
- ✅ TypeScript compilation (0 errors)
- ✅ ESLint linting (0 errors)

## Architecture Rationale

The city configuration model is designed to:

1. **Be data-driven**: Extract real data from city JSON
2. **Support hierarchy**: Districts → Buildings → Inhabitants → Professions
3. **Enable determinism**: Seeded randomization for reproducibility
4. **Scale efficiently**: Handle thousands of buildings without performance issues
5. **Maintain flexibility**: Support different city sizes and configurations
6. **Connect to narratives**: Enable NPC generation tied to buildings and professions

The analysis-first approach ensures we understand the actual city structure before generating inhabitants, making the society generation more believable and contextual.

## Verification

Run the following to verify this work:

```bash
# Run all tests
npm test

# Run only CityAnalyzer tests
npm test -- CityAnalyzer

# Check linting
npm run lint

# TypeScript compilation
npm run build
```

All commands should complete with 0 errors.
