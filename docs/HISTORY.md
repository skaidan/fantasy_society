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

## The pages of the states

`fantasy-lore world` writes one page per state of the run, `state-<name>.html|md|json`, linked from
the index under the state's heading with the year of its founding (or "founding not recorded").
In an Obsidian vault and a Foundry journal it is told in the note of the state. The code is
`history/state.py` (the texts are `history/state_pieces.py`) and `world/state_pages.py`.

- **Introduction**: 2 or 3 sentences, from the form of government, the number of towns of the run
  and the culture, faith or deity of the capital.
- **History**: the events of `world.chronicle` (see
  [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md#the-chronicle-of-a-state-worldchronicle)), by century,
  each in one or two sentences: founding and split, union and absorption, land won and lost, a new
  capital, a change of government or of ruling family, wars (with who came out on top, when the
  file says), campaigns, rebellions, battles, vassalages taken and thrown off, alliances made and
  ended, and any other. Nothing is invented: a state with no events has no history on its page.
- **The towns**: linked where an event happened by them or before they were founded ("before X was
  founded"). A town's founding year is that of its own page, so both agree. At most two events name
  one town.
- **Its towns**, **Today** (the capital and how it gets on with each neighbour, from Azgaar's
  diplomacy, at most 5) and, for the game master, 2 or 3 **hooks** (a players' copy has none).

There are 95 lines for the events, 13 for how a war ended, 8 about the towns, 51 for the
introduction, 35 for today and 30 hooks, in both languages. One run uses every line of a kind before
it repeats one, and every line names its state, so no sentence is on two pages. The choice is fixed
by the world and the states of the run, not by the language.

