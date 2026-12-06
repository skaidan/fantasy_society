# City Configuration Analysis & Planning

## Current Data Available

From the Medieval Fantasy City Generator JSON export:

### Geometric Data
- **4,861 Buildings**: Individual building polygons with coordinates
- **15 Districts**: Named zones (neighborhoods) with properties
- **1 Prism**: 3D building data
- **Roads, walls, rivers**: Geographic features

### Missing: Building Metadata
Currently, we have:
- ✅ Location (polygon coordinates)
- ✅ District membership (which district contains each building)
- ❌ Type (noble house, merchant, commoner, tavern, etc.)
- ❌ Size (number of floors, inhabitants capacity)
- ❌ Purpose (residential, commercial, administrative)
- ❌ Wealth level (poor, moderate, wealthy)

---

## Proposed City Configuration Model

### 1. Building Classification System

Each building should have a **type** and **category**:

```
RESIDENCE BUILDINGS
├── Noble Estate (1-2 buildings per district)
│   ├─ 2-4 floors
│   ├─ 15-40 inhabitants (extended family + servants)
│   ├─ 1-3 NPCs of high status
│   └─ Servants/retainers
│
├── Merchant House (5-10% of buildings)
│   ├─ 2-3 floors
│   ├─ 8-20 inhabitants (family + apprentices)
│   ├─ Ground floor: shop/warehouse
│   └─ Upper floors: living quarters
│
├── Craftsman Workshop (10-15% of buildings)
│   ├─ 1-2 floors
│   ├─ 4-12 inhabitants (master + family + apprentices)
│   ├─ Ground floor: workshop
│   └─ Upper floors: living quarters
│
└── Common Housing (60-70% of buildings)
    ├─ 1-2 floors
    ├─ 4-8 inhabitants per building
    └─ Single family or multiple families

PUBLIC BUILDINGS
├── Temples (1-3 per district)
│   └─ 2-8 priests/monks + pilgrims
├── Taverns/Inns (5-10% of buildings)
│   └─ 1-4 staff + variable guests
├── Market (1 per district or central)
│   └─ 20-100 vendors/staff
└── Administrative (1-2 per city)
    └─ Officials + guards
```

### 2. Population Distribution Algorithm

**Input**: Total enclave population, district count, building data

**Process**:
```
1. Assign building types based on:
   - Location (central vs peripheral)
   - District characteristics
   - Random distribution within constraints

2. Calculate inhabitants per building:
   - Noble houses: 15-40
   - Merchant houses: 8-20
   - Craftsman workshops: 4-12
   - Common housing: 4-8
   - Public buildings: variable

3. Distribute population:
   - 10-15% in noble/merchant houses
   - 20-30% in craftsman workshops
   - 55-70% in common housing
   - Remainder in public buildings/floating
```

**Example for Underhill (5,600 inhabitants, 15 districts)**:
- Average 373 people per district
- ~324 buildings per district (average)
- Population per building: ~1.8 people (accounting for public buildings)
- But with our classification:
  - 1 noble estate (20 people)
  - 20 merchant houses (200 people)
  - 50 craftsman workshops (400 people)
  - ~250 common houses (1,500 people)
  - Remaining in public/floating

### 3. District Characteristics

Districts should have attributes:

```typescript
interface District {
  name: string;
  wealth: 'poor' | 'moderate' | 'wealthy' | 'mixed';
  type: 'noble' | 'merchant' | 'craftsman' | 'residential' | 'mixed';
  buildingTypes: {
    nobleSeries: number;      // 0-2
    merchantHouses: number;   // 0-30
    craftsmans: number;       // 0-80
    commonHouses: number;     // 50-300
    publicBuildings: number;  // 2-10
  };
  population: number;
  guards: number;
  majorNPCs: NPC[];
  businesses: Business[];
}
```

### 4. Building-to-NPC Mapping

Each significant building has:

```typescript
interface BuildingOccupancy {
  buildingId: string;
  buildingType: 'noble' | 'merchant' | 'craftsman' | 'common' | 'public';
  districtName: string;
  inhabitants: number;
  owner: NPC | null;         // Noble, merchant master, craftsman master
  occupants: NPC[];          // Family members, servants, apprentices
  profession: string | null; // 'blacksmith', 'baker', 'soldier', etc.
  businesses: Business[];    // If commercial
}
```

### 5. Profession Distribution by Building Type

**Noble Estates**:
- Nobles, Knights, Administrative officials
- Advisors, Scholars, Clerics

**Merchant Houses**:
- Merchants, Traders, Negotiators
- Clerks, Accountants, Bookkeepers

**Craftsman Workshops**:
- Blacksmiths, Tailors, Carpenters, Masons, Alchemists
- Apprentices, Journeymen, Helpers

**Common Housing**:
- Laborers, Farmers, Servants, Soldiers
- Street vendors, Messengers, Clerics
- Prostitutes, Beggars, Criminals

**Public Buildings**:
- Priests, Monks, Clerics (temples)
- Innkeepers, Servants (inns)
- Merchants, Vendors (markets)
- Guards, Officers (administrative)

---

## Implementation Strategy

### Phase 4a: City Configuration
1. **Analyze city layout**
   - Identify districts from GeoJSON
   - Calculate building density per district
   - Assign district wealth/type

2. **Classify buildings**
   - Assign type to each building
   - Calculate occupancy capacity
   - Determine profession/purpose

3. **Distribute population**
   - Calculate inhabitants per building
   - Create building occupancy records
   - Generate profession distribution

### Phase 4b: NPC Generation
1. Create NPCs for each significant building
2. Generate families, servants, apprentices
3. Create relationships and conflicts
4. Build social network

### Phase 4c: Economy Integration
1. Create businesses from craftsman/merchant buildings
2. Build supply chains
3. Create trade routes between districts
4. Generate wealth distribution

---

## Questions to Answer

1. **Should districts have different characteristics?**
   - Yes - noble districts vs common districts
   - Different wealth, building types, professions

2. **How many NPCs should we generate?**
   - Proposal: 1 NPC per 20-50 inhabitants
   - Underhill (5,600): 112-280 NPCs
   - Focus on significant buildings (noble, merchant, craftsman)

3. **How do we handle migration/change?**
   - Track birth/death rates
   - Allow seasonal migration
   - Track business closures/openings

4. **How to model family structures?**
   - Family trees within buildings
   - Servants and apprentices
   - Extended families in noble estates

---

## Data Flow

```
City JSON
    ↓
[Analyze Districts & Buildings]
    ↓
[Classify Buildings by Type]
    ↓
[Calculate Building Capacity]
    ↓
[Distribute Population]
    ↓
[Assign Professions]
    ↓
[Generate NPCs for Significant Buildings]
    ↓
[Create Social Relationships]
    ↓
[Generate Economy/Businesses]
    ↓
Configured City with NPCs & Economy
```

---

## Next Steps

1. Create `CityAnalyzer` to extract district & building data
2. Create `BuildingClassifier` to assign types
3. Create `PopulationDistributor` to place inhabitants
4. Create `ProfessionAssigner` for jobs/skills
5. Create `NPCPlacementService` to generate NPCs in buildings

Each step should be testable and work with the existing city data.
