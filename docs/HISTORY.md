# A short history

Every settlement has a section **A short history** / **Breve historia**, after "Laws and
punishments": when and why it was founded and by whom, three to five events since and one or two
lines on how its people remember them. The code is `history/build.py`, the pieces are
`history/pieces.py` and `history/world_pieces.py`; all the text is original.

## The parts

- **The founding**: a date, a founder (36 forms: a person with a name, a family, a band of
  settlers, an order...) and why they stayed (46 reasons tied to the river, the coast, the mine, the
  faith, the roads, the lord...), and often a second line about the first days.
- **Since then**: 3 to 5 events, oldest first. Invented ones come from 86 kinds (fires,
  floods, plagues, famines, walls, sieges, temples, charters, guilds, noble houses, fairs, wonders),
  no two of a theme.
- **How it is remembered**: a festival of the settlement that fits the event (founders' day, the
  remembrance of the fallen, the flood watch...), a memorial, a song, a saying, and sometimes a
  grudge against a neighbour town or, after a war of the world, against the other state.
- **What really happened** goes to the game master's part only.

One law may point at an event of the history ("It was agreed after the bakery fire.").

## Dates

The age of the settlement gives the years since its founding: recent, young or newly founded 8 to
45; settled, established or mature 60 to 160; long-lived, old or historic 170 to 380; ancient 420
to 950; unknown 150 to 600 (and the text says nobody can be sure). A young place has three events.
Events come after the founding and never after the present.

Alone, dates are "240 years ago" / "hace 240 años". In a world with a calendar they are years of
its era: "Year 1027 of the Orrun Era" / "Año 1027 de la Era de Orrun"; a year before the era says so.

## Conditions

A piece fits only where its conditions hold: no flood without water, no siege of a place without
walls (and never before the wall of the same history was raised), no temple fire without a temple,
nothing about miners without a mine. The tags are those of the laws, plus walls told by the world
or the map, `young` and `old`.

## In an Azgaar world

`fantasy-city world` puts the calendar and the Chronicle events that touch a burg in its profile
(`world.calendar`, `world.history`; see [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md)). Those that
happened since the founding come first (at most five: what still goes on, then wars and
vassalages, then the newest), told as the town remembers them, in their years and with the names of
the states: its state's wars and campaigns (and the peace), battles nearby, vassalages, alliances,
independence, cessions, a moved capital, annexations, and anything else the Chronicle says. Invented
events fill the rest; when the world has a war here, no war or siege is invented. An event older
than the settlement is not told.

Names of events that the Chronicle wrote ("Battle of the Ford") are quoted as they are.

## Output

The section is in the text report, HTML, Markdown, Obsidian, Foundry and the pages of a world. The
JSON field is `history` (see [JSON_SCHEMA.md](JSON_SCHEMA.md)); a players' copy has no `truth`.
