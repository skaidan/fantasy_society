# Provinces as regions

A whole-world run (`fantasy-lore world`) writes a short page for each province that has a burg in
the run: `province-<state>-<name>` in HTML, Markdown or JSON, and a note per province in the
Obsidian vault (`<State>/Provinces/<Name>.md`) and the Foundry journal. The index links it from the
province's heading and the state page lists it. A state without provinces gets nothing new.

## Data

The profile's `world.province` carries `name`, `fullName`, `formName` (County, Duchy, March...) and
`seat`, the id of the burg at the head of the province (Azgaar's `province.burg`). Everything else
comes from the burgs of the province: their `world` blocks and their generated sheets.

## The page

- Full name, form, state and seat.
- An introduction of two or three sentences: how many towns, the land (biome, coast or river) and
  the culture and religion most of its burgs share.
- The governor: the ruler (or first councillor, or informal leader) of the seat's sheet, by name and
  profession. Only when the seat is not in the run is one invented, titled by the form of the
  province. A seat that is not in the run is replaced on the page by the first town of the list.
- Its towns, linked, with type, population and one line each.
- Its mood and one or two concrete signs (below).
- The way from the seat to the state capital, when the routes of the map give it.
- Two hooks for the game master, left out of the players' copy.

## The mood

The first cause that applies, in this order; a second one adds its own sign.

| Mood | Cause |
|---|---|
| oppressed | a rebellion the state crushed by one of its towns, within 150 years |
| restless | any other rebellion by one of its towns, within 150 years |
| scarred | a war or battle by one of its towns, within 60 years or not over |
| fearful | at least half of the burgs have the worst level of crime |
| neglected | at least half of the burgs are poor |
| wary | a state that is an enemy or rival lies across a border |
| proud | its culture or religion is not that of the state capital |
| prosperous | at least half of the burgs are rich (and they are not mostly poor) |
| loyal | none of the above |

## Modules

`world/provinces.py` chooses (`ProvinceTeller`, which draws lines as the state pages do, so that no
sentence is repeated in a run), `world/province_texts.py` holds the English and Spanish lines and
`world/province_pages.py` writes the formats. A province keeps the name the map gives it.
