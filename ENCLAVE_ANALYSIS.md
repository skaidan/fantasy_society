# Enclave Generation Algorithm Analysis

## Document Summary
The `enclaves.md` file is a comprehensive guide for generating fantasy role-playing game settlements. It uses a **dice-rolling system** with lookup tables and modifiers to procedurally generate settlements.

## Settlement Types & Population Ranges

### 1. Trading Posts (Puestos Comerciales)
- **Population**: Few tens to couple hundred residents
- **Function**: Way stations for travelers on trade routes
- **Characteristics**: Basic inn and shop, usually located at crossroads

### 2. Towns/Villages (Pueblos)
- **Population**: "A few families to around 1,000 inhabitants"
- **Function**: Small rural communities centered on resource production
- **Characteristics**: Agricultural focus, tight-knit community

### 3. Villas/Settlements (Villas)
- **Population**: "Thousands of inhabitants"
- **Function**: Mid-sized settlements between villages and cities
- **Characteristics**: More developed, can support specialized services

### 4. Cities (Ciudades)
- **Population**: 15,000 - 20,000 inhabitants (can exceed 200,000)
- **Function**: Large urban centers
- **Characteristics**: Multiple districts, organized government

### 5. Capitals (Capitales)
- **Population**: 100,000+ (can exceed 1,000,000)
- **Function**: Major political/economic centers
- **Characteristics**: Multiple districts, strong governance, significant defenses

---

## Generation Process Overview

### Three Main Steps (Pasos)
Each settlement type follows a similar pattern:

1. **Step 1: Basic Information**
   - Origin/Age (Antigüedad)
   - Specialization/Specialty
   - Visitor Flow (Afluencia)
   - Condition/State (Estado)
   - Size
   - Other base characteristics

2. **Step 2: Community**
   - Population Density (Densidad de la población)
   - Leadership (Liderazgo)
   - Law Enforcement (Fuerzas del orden)
   - Crime Rate (Delincuencia)
   - Wealth of Population (Riqueza de la población)
   - Attitude toward visitors (Actitud)

3. **Step 3: Places of Interest**
   - Shops/Stores (Tiendas) - sell goods
   - Services (Servicios) - offer services (inns, stables, etc.)
   - Places of Worship (Lugares de culto) - temples, shrines

4. **Additional Intrigue (Optional)**
   - Special encounters
   - Rumors
   - Hooks for adventures

---

## Modifier System

### Key Concept
- **Modifiers affect FUTURE rolls only** (always forward in the generation)
- Modifiers NEVER affect previous characteristics
- Results are clamped to table min/max values
- Modifiers are OPTIONAL

### Example Modifier Flow
```
Roll Age → Get "+2 to Visitor Flow"
Roll Visitor Flow (with +2) → Get "+3 to Population Density"
Roll Population Density (with +3) → affects Crime Rate
```

---

## Detailed Tables for Trading Posts

### PASO 1: INFORMACIÓN BÁSICA

#### Origin (d8)
1. Accidental (caravana accident)
2. Commercial venture
3. Crossroads
4. Military post
5. Neutral ground
6. Native
7. Rest stop
8. Nature expert

#### Age/Antigüedad (d20)
1-3: Recent (Reciente) → Visitor Flow -1
4-8: Established (Asentado) → Visitor Flow +0
9-13: Long-lived (Longevo) → Visitor Flow +1
14-17: Old (Viejo) → Visitor Flow +2
18-19: Ancient (Antiguo) → Visitor Flow +3
20: Unknown (Desconocido) → Visitor Flow +4

#### Specialty (d6)
1. Unusual shipping methods
2. Food & Beverage
3. Hospitality (Inn quality)
4. Information
5. Connections/Finders
6. Unscrupulous Contractors → Free Mercenary Service

#### Visitor Flow/Afluencia (d20, modified by Age)
1-2: Desert (Desierto) → Size +0, Crime +2
3-6: Groups (Grupos) → Size +1, Crime +1
7-14: Clusters (Aglomeraciones) → Size +2, Crime +0
15-18: Crowds (Multitudes) → Size +3, Crime -1
19-20: Masses (Masas) → Size +4, Crime -2

#### Condition/Estado (d20)
1-3: Pristine (Prístino) → Wealth +6
4-8: Good (Bueno) → Wealth +3
9-13: Worn (Desgastado) → Wealth +0
14-18: Poor (Pobre) → Wealth -3
19-20: Ruin (Ruina) → Wealth -6

#### Size/Tamaño (d20, modified by Visitor Flow & Condition)
1-3: Tiny (Diminuto)
4-7: Minute (Minúsculo)
8-11: Small (Pequeño)
12-15: Medium (Mediano)
16-18: Large (Grande)
19-20: Huge (Enorme)

---

### PASO 2: COMUNIDAD

#### Population Density (d20)
1-2: Deserted → Size +0, Crime +2
3-6: Solitary → Size +1, Crime +1
7-14: Balanced → Size +2, Crime +0
15-18: Crowded → Size +3, Crime -1
19-20: Overwhelming → Size +4, Crime -2

#### Leadership (d20)
1: No leader
2-4: Hereditary
5-7: Merchant prince
8-10: Criminal/Underworld
11-13: Oligarchy (d4): Merchants/Mages/Priests/Other
14-16: Local council
17-19: Elected leader
20: Anarcho-syndicalist commune

#### Law Enforcement (d20)
1-2: None → Crime -8
3-6: Sheriff → Crime -4
7-14: Small guard → Crime +0
15-18: Well-equipped → Crime +4
19-20: Overwhelming presence → Crime +8

#### Crime Rate/Delincuencia (d20, with modifiers)
Modified by: Population Density, Visitor Flow, Law Enforcement, Wealth
1-2: Constant (Constante) → Urban Encounter +4
3-6: Habitual (Habitual) → Urban Encounter +3
7-14: Average (Media) → Urban Encounter +2
15-18: Infrequent (Infrecuente) → Urban Encounter +1
19-20: Scarce (Escasa) → Urban Encounter +0

#### Wealth of Population (d20)
Modified by: Condition/Estado
1-2: No resources → Crime -4, Quality -2
3-6: Impoverished → Crime -2, Quality -1
7-14: Average → Crime +0, Quality +0
15-17: Prosperous → Crime -1, Quality +0
18-19: Wealthy → Crime -2, Quality +2
20: Rich → Crime -4, Quality +3

---

### PASO 3: LUGARES DE INTERÉS

#### Shops (d100)
Default: Bazaar (1 free)
Examples: Baker, Butcher, Cooper, Carpenter, Herbalist, Blacksmith, Tailor, Alchemist, Artist, Bank, Jeweler, Mage, Armor Smith, etc.

**Shop Quantity by Size**:
- Tiny: 1d8+2
- Minute: 1d8+4
- Small: 1d8+6
- Medium: 1d8+8
- Large: 1d8+10
- Huge: 1d8+12

#### Services (d20+)
Default: Inn (1 free)
Examples: Stables, Moneylenders, Hired Blades, Healers, Lodging, Guides, etc.

#### Places of Worship (d4+)
Examples: Temple, Shrine, Cult location

---

## Detailed Tables for Villages (Pueblos)

### PASO 1: INFORMACIÓN BÁSICA

#### Age (d20)
1-5: Recent → Population -5, Adversity -4
6-10: Established → Population -2, Adversity -2
11-14: Long-lived → Population +0, Adversity +0
15-18: Old → Population +0, Adversity +2
19-20: Ancient → Population +0, Adversity +4

#### Production (d6)
1. Grain
2. Livestock
3. Forest product
4. Crafts
5. Mining
6. Specialized trade

#### Adversities
Determined by Age modifier → Can have 0-4 adversities
Each adversity has Type (d8) and Result (d10)

**Types**:
1. Plague → Population/Resources -X
2. War/Conflict
3. Natural disaster
4. Famine
5. Monster threat
6. Internal conflict
7. External pressure
8. Economic collapse

**Results**:
1-2: Catastrophic → Characteristic -5
3-4: Terrible → Characteristic -4
5-6: Severe → Characteristic -3
7-8: Moderate → Characteristic -2
9-10: Minimal → Characteristic -1

#### Population Density (d20)
1-2: Deserted → Crime +2
3-6: Sparse → Crime +1
7-14: Animated → Crime +0
15-18: Crowded → Crime -1
19-20: Packed → Crime -2

---

## Algorithm Framework

### Input
- Settlement Type (Trading Post, Village, Villa, City, Capital)
- Desired characteristics (optional overrides)

### Process
1. Roll Initial Characteristics (using Step 1 tables)
2. Apply Modifiers to Next Rolls (Step 2 tables)
3. Roll Community Characteristics (using Step 2 tables with modifiers)
4. Roll Places of Interest (using Step 3 tables)
5. Optional: Roll Additional Intrigue
6. Compile final settlement description

### Output
Complete settlement with:
- Basic properties (age, size, population, wealth)
- Community details (leadership, law, crime)
- Physical locations (shops, services, temples)
- Interesting hooks (rumors, encounters)
- NPCs implied by the structure

---

## Implementation Strategy

### Phase 1: Core Algorithm
- Parse all tables from enclaves.md into structured data
- Implement basic dice-rolling system
- Handle modifier application logic
- Support lookup tables for each settlement type

### Phase 2: Settlement Generators
- Trading Post Generator
- Village Generator
- Villa Generator
- City Generator
- Capital Generator

### Phase 3: Integration with City JSON
- Extract city structure from watabou JSON
- Map city features to settlement parameters
- Generate NPCs/Factions from settlement structure
- Create complete medieval society from city + enclaves data

### Phase 4: Enhancements
- Add caching for reproducible generation
- Support seed-based randomization
- Create visualization/export formats
- Add validation and consistency checks

---

## Key Insights

1. **Modifier Chain**: Each modifier affects the next roll, creating a cascade of consequences. This is NOT cumulative within a step - each roll stands alone but feeds forward.

2. **Population Estimation**:
   - Trading Post: 20-200 residents
   - Village: 50-1,000 residents  
   - Villa: 1,000-10,000 residents
   - City: 15,000-200,000 residents
   - Capital: 100,000+ residents

3. **Relationship to City Features**:
   - City size → Settlement type
   - City wealth → Settlement wealth
   - City districts → Settlement sections
   - City locations → Settlement Places of Interest

4. **Settlement Personality**:
   - Age + Condition + Leadership style = character
   - Wealth + Crime + Visitor Flow = safety level
   - Specialty + Services = what attracts visitors
   - Adversities + Leadership = current conflicts/opportunities

---

## Next Steps
1. Create TypeScript interfaces for all tables
2. Build lookup table data structure
3. Implement dice-rolling with seed support
4. Build first generator (Trading Posts)
5. Test with actual city data from watabou
