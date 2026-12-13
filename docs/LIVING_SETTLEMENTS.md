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

The full society, with its key characters inside it. It comes after the other three
because it uses their names and places.

- **People:** name, age, profession, trait, motivation and home district.
- **Families:** households with their kinship, wealth and standing.
- **Key characters:** the ruler (matching `leadership`), the head of the guard
  (matching `law_enforcement`), the priest, and the owners of the notable places.
- **Factions:** guilds, noble houses, temples and criminal groups, each with a leader,
  a goal, resources and influence, depending on the type, wealth and crime rate.
- **Relations:** alliances, debts, rivalries and secrets between people, families and
  factions. Every reference must point to somebody who exists.
- **Scale:** a village can hold everybody; in a city only the notable people are
  generated and the rest is given as figures.
- **Hooks** gain rumours about people and factions.

To decide before starting:

- Whether the households of the map (TypeScript `PopulationDistributor`) travel in the
  profile or Python generates its own from the district figures.
- From what size only notable people are generated.

The unfinished TypeScript society generators were removed in phase 3. This is a new
implementation in Python, where the lore is written; TypeScript stays "cities only".
