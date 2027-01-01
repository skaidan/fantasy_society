# Encounter tables

Every settlement has a section **Encounters** / **Encuentros**, after "Faith", with three tables a
game master rolls on: the streets by day, the streets by night and the roads within a day. The code
is in `python/fantasy_lore/encounters/`; all the texts are original.

## The die

One entry for each face, by the size of the settlement.

| Village | Trading post | Fortification | Villa | City | Capital |
|---|---|---|---|---|---|
| d6 | d8 | d8 | d10 | d12 | d20 |

## The entries

Each entry is one or two short sentences with a hook or a choice, and a tone: harmless, odd,
trouble or danger. At most a quarter of a table is dangerous, and no entry is repeated inside one
settlement.

- **Ties** (2 to 4 in each table) name a thing of the same sheet: a person, a public faction, a
  notable place, a notice, a law the watch enforces, a dish or drink, a good of the trade, the
  faith or a holy day, a festival, a memory of the history and, on the roads, a place around
  (pilgrims to its shrines) or the hazard of a season. Each kind appears once before one repeats.
- **Generic rows** (125 by day, 126 by night, 105 on the roads) fill the rest. A row asks for tags
  of the place (size, wealth, crime, watch, siting, biome and temperature, specialty) or for a
  district of a kind and wealth, which it then names. A settlement underground takes no row of the
  sky, and on the roads only the rows of the tunnels and those that fit both.

Rows are `tone conditions || English || Spanish` (see `encounters/day.py`). Spanish rows must not
depend on the gender of a name put in a slot.

Everything random comes from `derived_rng(seed, "encounters:<type>")`, after the faith, so no other
part of a seed changes.

## Data and exports

`Settlement.encounters` (`models.Encounters`, `EncounterTable`, `Encounter`), the JSON field
`encounters`, a report section in every format and one note in Obsidian and Foundry (the Foundry
export makes journals only, no roll table). The tables are for the game master: the players' copy
has none.
