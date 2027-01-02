# Medieval Fantasy City Generator - JSON Schema Documentation

**Version**: 0.11.5 (from watabou's Medieval Fantasy City Generator)  
**Format**: GeoJSON FeatureCollection  
**Last Updated**: 2026-12-06  

---

## Overview

The Medieval Fantasy City Generator exports cities as **GeoJSON FeatureCollections**. Each city consists of multiple geometric features representing different aspects of the urban layout.

### File Structure
```json
{
  "type": "FeatureCollection",
  "features": [
    // Multiple features listed below
  ]
}
```

---

## Features (Layers)

Each exported city contains the following features (13-14 depending on configuration):

### 1. **values** (Metadata)
**Type**: Feature (not geometric)  
**Purpose**: Global configuration and generation parameters

**Properties**:
```typescript
{
  "type": "Feature",
  "id": "values",
  "generator": "mfcg",           // Generator identifier
  "version": "0.11.5",           // Format version
  "roadWidth": number,           // Road/street width in units
  "wallThickness": number,       // Wall thickness for city boundaries
  "towerRadius": number,         // Tower/wall tower radius
  "riverWidth": number           // Width of rivers/water bodies
}
```

### 2. **earth** (City Boundary)
**Type**: Polygon  
**Purpose**: Outer boundary/perimeter of the city

**Structure**:
```typescript
{
  "type": "Polygon",
  "id": "earth",
  "coordinates": [
    [
      [x1, y1],
      [x2, y2],
      ...
      [xN, yN]
    ]
  ]
}
```

**Coordinates**: Array of [longitude, latitude] pairs forming the city perimeter

### 3. **buildings** (Structures)
**Type**: MultiPolygon  
**Purpose**: Individual buildings and structures

**Structure**:
```typescript
{
  "type": "MultiPolygon",
  "id": "buildings",
  "coordinates": [
    [           // First building
      [[x1, y1], [x2, y2], ..., [xN, yN]]
    ],
    [           // Second building
      [[x1, y1], [x2, y2], ..., [xN, yN]]
    ]
    // ... more buildings
  ]
}
```

**Notes**:
- Each building is a closed polygon
- MultiPolygon means multiple separate buildings in one feature
- Coordinates describe the building footprint/outline

### 4. **roads** (Streets and Paths)
**Type**: MultiLineString  
**Purpose**: Streets, roads, and pathways

**Structure**:
```typescript
{
  "type": "MultiLineString",
  "id": "roads",
  "coordinates": [
    [[x1, y1], [x2, y2], ..., [xN, yN]],  // First road
    [[x1, y1], [x2, y2], ..., [xM, yM]],  // Second road
    // ... more roads
  ]
}
```

**Notes**:
- Roads are lines connecting intersections
- Form a connected network throughout the city
- Width defined by `roadWidth` in metadata

### 5. **water** (Water Bodies)
**Type**: MultiPolygon  
**Purpose**: Water features, lakes, ponds

**Structure**: Similar to buildings - multiple polygons

### 6. **rivers** (Flowing Water)
**Type**: MultiLineString  
**Purpose**: River and stream paths

**Structure**: Similar to roads - multiple line strings

### 7. **walls** (Defensive Walls)
**Type**: MultiLineString  
**Purpose**: City walls, fortifications

**Structure**: Similar to roads - multiple line strings  
**Width**: Defined by `wallThickness` in metadata

### 8. **districts** (Zones/Regions)
**Type**: MultiPolygon  
**Purpose**: Named districts or neighborhoods

**Structure**: Similar to buildings - multiple polygons

**Notes**:
- Larger areas than individual buildings
- May represent neighborhoods or districts

### 9. **greens** (Parks/Green Spaces)
**Type**: MultiPolygon  
**Purpose**: Parks, gardens, public green spaces

**Structure**: Similar to buildings - multiple polygons

### 10. **squares** (Plazas)
**Type**: MultiPolygon  
**Purpose**: Public squares, plazas, open areas

**Structure**: Similar to buildings - multiple polygons

### 11. **trees** (Vegetation)
**Type**: MultiPoint  
**Purpose**: Individual trees or vegetation markers

**Structure**:
```typescript
{
  "type": "MultiPoint",
  "id": "trees",
  "coordinates": [
    [x1, y1],
    [x2, y2],
    // ... more tree locations
  ]
}
```

### 12. **fields** (Agricultural Areas)
**Type**: MultiPolygon  
**Purpose**: Fields, farmland outside city

**Structure**: Similar to buildings - multiple polygons

### 13. **prisms** (3D Building Models - Optional)
**Type**: Can vary  
**Purpose**: 3D representations for visualization

**Notes**:
- May not be present in all exports
- Used by City Viewer for 3D visualization

### 14. **planks** (Platforms/Docks - Optional)
**Type**: MultiPolygon  
**Purpose**: Docks, platforms, or specialized structures

**Notes**:
- Appears when city has water access
- Represents ports or wharfs

---

## Coordinate System

- **Type**: Cartesian coordinates (not latitude/longitude)
- **Origin**: Arbitrary
- **Units**: Relative units (not geographic)
- **Scale**: Defined by city size and generation parameters
- **Example Range**: -1500 to +2000 for coordinates (varies per city)

---

## Data Types Summary

| Feature | Type | Cardinality | Contains |
|---------|------|-------------|----------|
| values | Feature | 1 | Metadata only |
| earth | Polygon | 1 | City boundary |
| buildings | MultiPolygon | 1 | Multiple building footprints |
| roads | MultiLineString | 1 | Multiple street paths |
| water | MultiPolygon | 1 | Multiple water bodies |
| rivers | MultiLineString | 1 | Multiple river paths |
| walls | MultiLineString | 1 | Multiple wall segments |
| districts | MultiPolygon | 1 | Multiple district areas |
| greens | MultiPolygon | 1 | Multiple green spaces |
| squares | MultiPolygon | 1 | Multiple plaza areas |
| trees | MultiPoint | 1 | Multiple tree locations |
| fields | MultiPolygon | 1 | Multiple field areas |
| prisms | Varies | 0-1 | 3D model data (optional) |
| planks | MultiPolygon | 0-1 | Dock/platform areas (optional) |

---

## Example: Complete City Structure

```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "id": "values",
      "generator": "mfcg",
      "version": "0.11.5",
      "roadWidth": 8,
      "wallThickness": 7.6,
      "towerRadius": 7.6,
      "riverWidth": 40.5
    },
    {
      "type": "Polygon",
      "id": "earth",
      "coordinates": [[[-1214.596, 1027.641], ...]]
    },
    {
      "type": "MultiPolygon",
      "id": "buildings",
      "coordinates": [[[[-46.269, 40.606], ...]]]
    },
    {
      "type": "MultiLineString",
      "id": "roads",
      "coordinates": [[[-100, 50], [-50, 60], ...], ...]
    },
    // ... more features
  ]
}
```

---

## Sample Cities Analyzed

| File | Features | Metadata |
|------|----------|----------|
| greenway_wharf.json | 14 | Road: 8, Wall: 7.6, River: 40.5 |
| moonlight.json | 13 | Road: 8, Wall: 7.6, River: 40.5 |
| underhill.json | 14 | Road: 8, Wall: 7.6, River: 40.5 |

---

## Key Insights

1. **GeoJSON Standard**: Uses standard GeoJSON format for geographic data
2. **Modular Design**: Each urban element is a separate feature/layer
3. **Multi-Entity Support**: Uses MultiPolygon and MultiLineString for efficiency
4. **Metadata-Driven**: Configuration parameters stored in "values" feature
5. **Deterministic**: Same seed should produce identical layout
6. **Scalable**: Structure supports cities of various sizes
7. **Visualization-Ready**: Format supports both 2D and 3D visualization

---

## TypeScript Integration

See `src/types/city.types.ts` for complete TypeScript type definitions.

Key interfaces:
- `CityExport` - Root GeoJSON structure
- `CityMetadata` - Values feature properties
- `Feature` - Individual features
- `Coordinate` - [x, y] pairs
- `Polygon`, `MultiPolygon`, `LineString`, `MultiLineString`, `Point`, `MultiPoint`

---

## Usage Examples

### Parse City JSON
```typescript
import { readFileSync } from 'fs';
import { CityExport } from './src/types/city.types';

const cityJson = JSON.parse(readFileSync('samples/greenway_wharf.json', 'utf-8'));
const city: CityExport = cityJson;

// Access metadata
const metadata = city.features.find(f => f.id === 'values');
console.log(`Road width: ${metadata.roadWidth}`);

// Access buildings
const buildings = city.features.find(f => f.id === 'buildings');
console.log(`Building count: ${buildings.coordinates.length}`);

// Access roads
const roads = city.features.find(f => f.id === 'roads');
console.log(`Road segments: ${roads.coordinates.length}`);
```

### Extract All Coordinates
```typescript
function getAllCoordinates(city: CityExport): Array<[number, number]> {
  const coords: Array<[number, number]> = [];
  
  city.features.forEach(feature => {
    if (feature.type === 'Polygon' || feature.type === 'MultiPolygon') {
      // Handle polygon coordinates
    } else if (feature.type === 'LineString' || feature.type === 'MultiLineString') {
      // Handle line coordinates
    } else if (feature.type === 'Point' || feature.type === 'MultiPoint') {
      // Handle point coordinates
    }
  });
  
  return coords;
}
```

---

## The settlement export of `fantasy-lore` (JSON)

This page describes watabou's map. The JSON that `fantasy-lore generate --format json` writes for
the lore of a settlement (`settlement_to_dict`) starts with `settlement_type`, `name`, `seed` and

### Festivals and customs

The settlement has two more lists after `ties` (`customs` is never empty):

```json
"festivals": [
  {
    "key": "lantern_night",
    "name": {"en": "The Night of Lanterns", "es": "La Noche de los Faroles"},
    "season": "autumn",
    "text": {"en": "At dusk every household ...", "es": "Al caer la tarde ..."},
    "leader": {"en": "The Faithful Lamp", "es": "La Lámpara Fiel"},
    "leader_kind": "faction",
    "leader_id": "faction-id",
    "hook": {"en": "This year the lamp oil is short ...", "es": "Este año el aceite ..."},
    "hook_secret": false
  }
],
"customs": [{"key": "salt_greeting", "text": {"en": "Neighbours greet each other ...", "es": "Los vecinos ..."}}]
```

`season` is `spring`, `summer`, `autumn` or `winter`: the calendar of an Azgaar world is not part of the
data the lore reads, so a festival never has a month. The festivals come in the order of the year.
`leader`, `leader_kind` (`person` or `faction`) and `leader_id` (the id of a person or of a public
faction) are present only when someone leads the festival, and `hook` and `hook_secret` only when the
festival has a hook. A hook with `"hook_secret": true` reveals a secret: it is for the game master and
`--players` leaves it (and `hook_secret`) out of the JSON, as it does the truths of the rumours.

### Local legends

The settlement has one more list after `customs`, one legend for each notable
place:

```json
"legends": [
  {
    "place": 0,
    "skeleton": ["flood", "stranger_cloak", "yard_well", "agreed_silence", "no_back_turned", "half_true"],
    "text": {"en": "One spring the water rose ...", "es": "Una primavera el agua subió ..."},
    "saying": {"en": "Nobody turns their back on ...", "es": "Nadie da la espalda ..."},
    "truth": {"en": "It is half true: ...", "es": "Es medio verdad: ..."},
    "also": "Hamon's Tor"
  }
]
```

`place` is the index into `notable_places`. `skeleton` is the keys of the six pieces the legend was
built from: origin, actor, object, outcome, saying and truth (see [LOCAL_LEGENDS.md](LOCAL_LEGENDS.md)).
`text` is what happened, `saying` what people say now and `truth` what is really so. `also` is
present only when the legend wanders: it is the name of another burg of the same world where the
same story is told too (a whole-world run only). `truth` is for the game master: `--players` leaves
out `truth` and `skeleton` (the last piece says what the truth is).

### Prices and market days

The settlement has one more key, `prices`:

```json
"prices": {
  "currency": {"source": "map", "coins": [
    {"kind": "gold", "copper": 100, "name": {"en": "crown", "es": "corona"}, "plural": {"en": "crowns", "es": "coronas"}, "gender": "f"},
    {"kind": "silver", "copper": 10, ...}, {"kind": "copper", "copper": 1, ...}]},
  "items": [
    {"key": "horse", "group": "travel", "name": {"en": "a riding horse", "es": "un caballo de montar"},
     "copper": 6000, "shown": {"en": "60 crowns", "es": "60 coronas"},
     "why": {"en": "cheap: horses are bred and sold here", "es": "precio bajo: aquí se crían y venden caballos"}, "mood": "cheap"}
  ],
  "market": {"rule": "weekly", "when": {"en": "On the third day of every week", "es": "El tercer día de cada semana"},
             "where": {...}, "sells": {...}, "fair": {...}, "fair_festival": "market_great"}
}
```

`currency.source` is `map` (the world names its money: it is the gold coin), `state` (the three coins of
the burg's state) or `neutral` (plain gold, silver and copper); `coins` are gold, silver and copper
with what each is worth in copper (100, 10, 1), their words and the Spanish `gender`. Each item has
its group (`food`, `lodging`, `travel`, `gear`, `services`, `local`), its price in `copper`, the price
as it is shown (`shown`, at most two kinds of coin) and, only when the price is cheap or dear here, `why`
and `mood` (`cheap` or `dear`). `market.rule` is `daily`, `weekly`, `monthly` or `none`; `where`,
`sells` and `fair` are absent when empty, and `fair_festival` is the key of the festival the great fair
is tied to. Nothing of it is secret: a players' copy has it all. See [PRICES_AND_MARKETS.md](PRICES_AND_MARKETS.md).

### Laws and punishments

`laws` has `rules` (each with the `key` of its piece, `law` and `why`), `justice` (a list of lines),
`penalties` (`crime`, `sentence`, `severity` from 1 to 4 and, only when the sentence has money,
`fine` in copper) and `practice` (`text` and, only for who is bought, `secret: true`). Texts are
`{"en", "es"}`. A players' copy has no secret line. See [LAWS.md](LAWS.md).

### A short history

`history` has `founded_ago` (years), `founded_year` (only when the world has a calendar),
`founding`, `events` (oldest first: `key`, `ago`, `year` only with a calendar, `when`, `text` and,
only for an event of the world's Chronicle, `world: true`), `memory` (a list of lines) and, only
for the game master and only when something is hidden, `truth`. Texts are `{"en", "es"}`. See
[HISTORY.md](HISTORY.md).

### The notice board

`notices` has `written` (false when there is no board, only word of mouth), `where` and `items`.
Each item has `key` (its kind), `category` (`job`, `bounty`, `request` or `odd`), `voice`, `title`,
`text`, `signed` (who posted it) and `poster_kind` (`person`, `member`, `faction`, `tavern`,
`office` or `anon`), and, only when they apply, `poster_id` (the person, family or faction),
`reward` (copper), `reward_text` (also alone, for a payment in kind), `deadline`, `town` and
`route` (the neighbour it is about), `seal` (a theocracy's) and, for the game master only, `truth`
and `tie` (`hook` or `faction`). Texts are `{"en", "es"}`. See [NOTICE_BOARD.md](NOTICE_BOARD.md).

### Around the town

`around` is a list of 4 to 8 places within a day's travel. Each has `key` (its kind, or a marker
type), `category`, `level` (`safe`, `wary` or `deadly`), `name`, `where`, `what`, `danger` (texts
are `{"en", "es"}`) and `direction`, and, only when they apply, `hours` of walking (an invented
place), `distance`, `unit` and `marker` (a place of the map), `tie` (`notice`, `legend`, `history`,
`faith` or `trade`) with `tie_text`, `note` (the map author's) and `secret`. The players' copy has
no `note` and no `secret`. A notice may carry `place`, the name of the place it leads to. The
`world.around` of a profile is read but not repeated in `world`. See [AROUND.md](AROUND.md).

### Travel

`travel` (only for a burg of a world with routes) is a list of at most 8 journeys, nearest first:
`id`, `name`, `distance`, `unit`, `by` (`road`, `trail`, `sea`), `border`, `foot_days` and
`horse_days` (by land), `ship_days`, `state` and `inn` when there are, `passage` and `lodging`
(`{en, es}` prices, when there are) and `lines` (`{en, es}` colour). The `world.travel` and
`world.hubs` of a profile are read but not repeated in `world`. See [TRAVEL.md](TRAVEL.md).

### Weather through the year

`weather` has `year_key` (`wet`, `dry` or `ordinary`), `year`, `seasons` (four, spring to winter) and,
for the game master only, `omen`, `adventure` and `worst` (the season of the adventure). Each
season has `season`, `title`, `sky`, `doing` and, only when they apply, `hazard` (its kind) with
`hazard_text` and `tie` (`festival`, `food`, `good`, `place` or `notice`) with `tie_text`. Texts
are `{"en", "es"}`. See [WEATHER.md](WEATHER.md).

### Faith

`faith` has `name`, `form` (`folk`, `organized`, `cult` or `heresy`), `shape` (`one`, `pantheon`,
`dual`, `ancestors`, `spirits`, `saint` or `teaching`), `kind`, `worshipped`, `about`, `tenets`,
`forbids` (and `law`, the key of the law it repeats, when it does), `holy_days` (`name`, `season`,
`when`, `text` and, on a festival of the sheet, `festival`, its key), `clergy` (ids of people),
`clergy_text`, `mood`, `relations`, `signs`, `others` and, for the game master only, `secret` and
`hook`. Texts are `{"en", "es"}`. See [FAITH.md](FAITH.md).

### Encounters

`encounters` has `day`, `night` and `road`, each with `die` (the faces) and `entries`, one for each
face in order: `tone` (`harmless`, `odd`, `trouble` or `danger`), `text` (`{"en", "es"}`) and, only
when they apply, `tie` (the kind of thing of the sheet it names) with `about` (the words that name
it) and `district` (an index into `districts`). The players' copy has no `encounters`. See
[ENCOUNTERS.md](ENCOUNTERS.md).

### Time passed

Only with `--after N` (see [TIME_PASSES.md](TIME_PASSES.md)): `later` has `seasons` (N), `season`
(the season it is now), `year` and `era` (only in a world with a calendar) and `events`, each with
`season` (1 to N), `season_of_year`, `kind`, `text` (`en`, `es`) and `secret` (game master only; an
event nobody knows of has an empty `text`). The players' copy has no `secret` and no such event.
The rest of the document is the settlement as it is after those seasons.

### People at a glance

Every entry of `society.people`, of the `members` of each family and of each household of the census
has `glance`: `{"look": {"en", "es"}, "voice": {...}, "habit": {...}}`. With `players` a habit that
betrays a secret is a harmless one. See [PEOPLE_AT_A_GLANCE.md](PEOPLE_AT_A_GLANCE.md).

### Plan links of the notable places

When the city profile has `districts[].publicBuildings` (optional: `index`, `type` and `plan` of
each public building, see `city-profile.schema.json`), a notable place in a district can carry two
more optional fields after `district`:

```json
"district": 3, "building": 397, "plan": "https://watabou.github.io/dwellings/?seed=631930904&tags=large,basement&floors=3&rooms=tavern&plan=FFFFF7&w=6&h=4"
```

`building` is the index of the place's building in the map's building list and `plan` the URL of
its plan (Dwellings, or One Page Dungeon for a temple), or `null` when the building's type has no
plan tool (a market). Both are absent when the profile has no list or no building of a matching
type is free in the district. `districts[].public_buildings` is read, never exported. Households
carry no building yet.

---

## Related Resources

- **Generator**: https://watabou.itch.io/medieval-fantasy-city-generator
- **City Viewer** (3D): https://watabou.itch.io/city-viewer
- **GeoJSON Spec**: https://geojson.org/
- **Source Code**: https://github.com/watabou/TownGeneratorOS

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 0.11.5 | Current | Base version analyzed |

---

## Notes

- Format is consistent across all tested cities
- Optional features (prisms, planks) may appear or disappear based on generation
- All coordinates are relative (not geographic)
- Features maintain topological relationships (roads connect buildings, etc.)
