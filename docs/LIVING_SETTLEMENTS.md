# Living settlements: design of phase 5

Status: **design**. Covers proper names, notable places, adventure hooks and, later,
the society. The order of work is in [ROADMAP.md](ROADMAP.md).

## Rules for every part

- **Own random stream.** Each part draws from its own generator, derived from the
  settlement seed and the name of the part (`derived_rng(seed, "names")` in `dice.py`, then
  `"places"`, `"hooks"`, `"society"`; names add the type, `"names:village"`). It never draws from `DiceRoller`, so adding
  a part changes no field that exists today, and no part changes another.
- **Data first, prose second.** Each part stores structured data in `Settlement`; the
  lore is written from that data and draws no dice.
- **English and Spanish together**, from the same draw, with the quality of the current
  prose. The coverage test covers every new field.
- **The map wins.** With a city profile, nothing may contradict it: no tavern is
  described if the map has none, and the profile's name is kept.
- **No data files.** Tables live in the package, so an installed copy works without
  `data/`. The text is original, not copied from `enclaves.md`.

## 1. Proper names

A settlement with no name given gets a proper name instead of "Village #754".

- Built from word parts chosen by settlement type and location (harbour, mountain,
  forest...). It must not suggest a place the settlement is not in.
- A settlement name is a proper name: the same in both languages, like the map names.
- A name given by the user or by the profile is never changed.
- The number that is drawn today is still drawn, so later rolls do not move.

## 2. Notable places

A few of the settlement's shops, services and worship places become places with a name
and a history of their own.

- `Settlement.notable_places`: each has its kind (the existing entry, such as
  "Tavern"), the group it comes from (shop, service or worship), a name, a trait and a
  short story.
- Chosen only from the lists the settlement already has, after the profile is applied.
  The number grows with the settlement type; a settlement with no places has none.
- Names of places are translated ("The Drunken Stag" / "El Ciervo Borracho"), because
  they are common words rather than invented ones.
- The existing place library (`fantasy-lore lore`) stays as it is: it describes kinds of
  places, not the ones of a given settlement.

## 4. Rumours and adventure hooks

- `Settlement.hooks`: each has the rumour as people tell it, what is really behind it,
  and the fields it comes from.
- A hook is available only when its condition on the data holds: high crime, an
  adversity of the village, low morale in a fort, a hostile attitude, a poor district
  next to a rich one, and so on. Some general hooks guarantee that every settlement
  has at least one.
- Hooks can name the notable places, so they come after part 2.
- The truth behind a rumour is for the game master: it goes in its own section and the
  CLI can leave it out to give players a copy without spoilers.

## 3. Society

The full society of a settlement, with its key characters inside it. It comes after the
other three parts because it uses their names and places. It is a new implementation in
Python, where the lore is written; the unfinished TypeScript generators were removed in
phase 3 and TypeScript stays "cities only".

### Data

`Settlement.society`, built from four lists that refer to each other by `id`:

| Item | Fields |
|---|---|
| `Person` | `id`, `name`, `gender`, `age`, `family`, `profession`, `role` (if it holds one), `district` (if there are any), `trait`, `motivation`, `secret` |
| `Family` | `id`, `surname`, `standing` (noble, merchant, craft, common, poor), `head`, `members` with their kinship, `district` |
| `Faction` | `id`, `kind`, `name`, `leader`, `members`, `goal`, `method`, `influence` (1 to 5), `public` (false for a hidden one) |
| `Relation` | `from`, `to`, `kind` (alliance, debt, rivalry, love, blackmail...), `reason`, `known` (false when it is a secret) |

Names and surnames are invented and the same in both languages, like the names of
settlements. Professions, traits, reasons and the rest are written in both, and the Spanish
agrees with the gender of the person.

### Key characters

They follow the fields that exist, and never contradict them:

- **Who rules**, from `leadership` or the government: one ruler, a council of three to
  five, or nobody. With "No leader" or an anarchist commune there is no ruler, but a
  person others listen to.
- **Who keeps order**, from `law_enforcement`; nobody when it is "None".
- **Who leads worship**, only if there is a place of worship.
- **Who runs each notable place.** The owner belongs to a family, and the story of the
  place stays true.
- In a fortification, the commander comes from the commander type, and the rest are
  officers and people who serve the garrison.

### Factions

Their number grows with the type, from none or one in a village to six in a capital. Each
kind has its conditions: a guild needs its trade among the shops, a temple needs a place of
worship, a noble house needs a size or a district that supports it, a criminal group
becomes likelier and stronger with the crime rate. Every faction has a leader who is one of
the people, a goal, and at least one relation with another faction or with who rules.

### Scale

| | Always generated | With `--census` |
|---|---|---|
| Village | Key characters, their families, factions | Every inhabitant |
| Other types | Key characters, their families, factions | Not available |

Without a map, the population of a village is drawn from its size, up to 1,000. With a map
it is the sum of its districts; above 1,000 there is no census. The census is optional
because a full village makes a large JSON. It adds people and changes none of those that are
always generated. The ranges by size are in the table of *The census of a village* in
`python-lore.md`.

### From the map

The households of the TypeScript `PopulationDistributor` are not added to the profile: they
hold sizes and roles, with no names or kinship. Python builds its own families from what the
profile already has, the inhabitants and the wealth of each district and the count of each
kind of building, so the contract does not change. Nobody lives in an empty district.

### Lore

Two sections in both languages: PEOPLE / GENTE, a short paragraph per key character, and
FACTIONS / FACCIONES, with what is publicly known. Secrets, hidden factions and hidden
relations go in the game master section, next to the truth behind the rumours, and
`--players` leaves them out of every format.

### Checks

Every reference points to somebody who exists; ages fit kinship (a parent is at least 16
years older than a child); no person holds two roles that exclude each other; nobody is a
relative of somebody who does not list them; and no secret appears in the players' copy.

### Steps

1. People, families and key characters, with their lore.
2. Factions and relations, with their secrets.
3. Rumours about people and factions.
4. The census of a village.
