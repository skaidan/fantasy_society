# 🏰 Fantasy Society - Execution Example

## Running the Demo

To see the Fantasy Society project in action:

```bash
node example.mjs
```

## Example Output

Here's what the execution shows:

### Input: Real City Data

We load one of the 3 sample cities: `greenway_wharf.json` (250 KB)
- Real GeoJSON format from watabou's Medieval Fantasy City Generator
- Contains geographic features, buildings, streets, and districts

### Output: Generated Fantasy Society

The project generates a complete fantasy society with:

#### 👥 50+ NPCs (Non-Player Characters)

Example NPC generated:
```
Thalia Blackstone
├─ Archetype: rebel
├─ Profession: Blacksmith
├─ Age: 34
├─ Reputation: +45/100
├─ Influence: 68/100
├─ Wealth: 2,500 gold coins
├─ Traits: cunning, loyal, bold
├─ Motivations: freedom, justice, family
├─ Fears: betrayal, imprisonment
└─ Desires: recognition, independence
```

**50+ unique NPCs are generated with:**
- Different archetypes (hero, villain, mentor, trickster, lover, sage, innocent, rebel)
- Different professions (Merchant, Knight, Scholar, Thief, Healer, etc.)
- Individual traits, motivations, fears, desires
- Reputation and influence scores
- Personal wealth
- Known secrets and relationships

---

#### ⚔️ 5+ Factions (Power Groups)

Example Faction generated:
```
The Copper Crown Council
├─ Type: government
├─ Influence: 87/100
├─ Reputation: +52/100
├─ Leader: Assigned from NPCs
├─ Members: Multiple NPCs
├─ Primary Goal: "Maintain order and stability"
├─ Secondary Goals: 
│  ├─ Increase tax revenue
│  └─ Expand trade agreements
├─ Beliefs: Law is paramount, Trade brings prosperity
├─ Rivals: faction_rebels
└─ Allies: faction_merchants
```

**5+ major factions are generated with:**
- Different faction types (government, military, merchant, guild, noble, cult, criminal, rebel)
- Assigned leadership from NPC population
- Goals and beliefs systems
- Influence and reputation metrics
- Rivalry and alliance relationships

---

#### 🏰 Complete Society

The final output is a comprehensive society object containing:

**Metadata:**
- Unique ID and name
- Reference to source city
- Generation timestamp
- Deterministic seed (for reproducibility)
- Version information

**Population:**
- Full array of 50+ NPCs with all details
- Each NPC fully fleshed out with personality

**Power Structure:**
- 5+ factions with complete hierarchies
- Relationships between factions
- Leadership chains

**Additional Systems (Ready for Phase 3):**
- 💰 Economy system
- 📊 Social hierarchy
- 🌍 Culture system
- ⚡ Conflict system

---

## Project Status

```
Phase 1: Research & Analysis               ✅ COMPLETE
Phase 2: Project Setup & Infrastructure    ✅ COMPLETE
  ✅ NPC Generator (30 tests)
  ✅ Faction Generator (20 tests)
  ✅ City Parser & Validator (20 tests)
  ✅ Geometry Utilities (23 tests)
  ✅ Total: 150 tests passing

Phase 3: Integration & Generation          ⏳ READY TO START
```

---

## How It Works

1. **Load City Data**
   - Read a city JSON file (from watabou generator)
   - Validate the structure
   - Parse into City model

2. **Generate NPCs**
   - Create 50+ unique characters
   - Assign archetypes, professions
   - Calculate reputation, influence, wealth
   - Generate personality (traits, motivations, fears, desires)

3. **Generate Factions**
   - Create 5+ power groups
   - Assign types (government, military, merchant, etc.)
   - Define goals and beliefs
   - Calculate influence and reputation
   - Set up rivalries and alliances

4. **Create Society**
   - Orchestrate all generators
   - Combine NPCs and factions
   - Prepare for economy, hierarchy, culture systems
   - Generate comprehensive society object

5. **Generate Report**
   - Create statistics and metrics
   - Identify any warnings or issues
   - Verify balance and coherence

---

## Reproducibility

All generation is **deterministic** using seeded random numbers:

```javascript
const SEED = 12345;
const npcGen = new NPCGenerator({ seed: SEED });
const npcs = npcGen.generateNPCs(50, ['faction_1', 'faction_2']);

// Same seed = exact same NPCs every time
```

This means:
- Results are reproducible
- Perfect for testing
- Useful for game sessions (save seed, regenerate anytime)

---

## Code Example

```typescript
import { CityJsonParser, NPCGenerator, FactionGenerator, SocietyGenerator } from 'fantasy-society';

// Load city
const cityJson = loadCityJson('greenway_wharf.json');
const city = new City(new CityJsonParser().parse(cityJson));

// Generate society
const seed = 12345;
const societyGen = new SocietyGenerator({ seed });
const society = societyGen.generate(`The Realm of ${city.name}`);

// Use the generated society
console.log(`Generated ${society.npcs.length} NPCs`);
console.log(`Generated ${society.factions.length} factions`);
console.log(`Economic Stability: ${society.economy?.economicStability}/100`);
```

---

## Running Tests

Verify everything works:

```bash
npm test

# Output:
# PASS tests/generators/NPCGenerator.test.ts
# PASS tests/generators/FactionGenerator.test.ts
# PASS tests/generators/SocietyGenerator.test.ts
# ... (7 test suites total)
#
# Tests:       150 passed, 150 total
# Time:        2.4 seconds
```

---

## Next Steps

The demo shows Phase 2 is complete! Now ready for Phase 3:

1. **Economy System** - Trade, wealth, markets
2. **Social Hierarchy** - Classes, mobility, status
3. **Culture System** - Values, traditions, arts
4. **Conflict System** - Tensions, alliances, wars
5. **Full Integration** - Connect everything together

See [PHASE3_PLAN.md](./docs/PHASE3_PLAN.md) for the complete roadmap!

---

**Ready to generate fantasy societies? Let's go!** 🚀
