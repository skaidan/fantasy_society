# Weather through the year

Every settlement has a section **Weather through the year** / **El tiempo del año**, after "Around
the town": what each season brings here and what people do about it. The code is `weather/build.py`,
the pieces are in `weather/pieces.py`; all the text is original. It draws from
`derived_rng(seed, "weather")`, after the places around.

## A year

- **The year**: wet, dry or neither.
- **Four seasons**, those of the [festivals](../python/fantasy_lore/festivals/kinds.py). Each has
  two sentences (what the sky does, what the land does), one thing people do about it (work,
  clothes, food, roads, building), for one or two seasons a **hazard** with what it does to the
  town, and sometimes a tie.
- For the game master only: an **omen** people believe and an **adventure** for the worst season
  (the first hazard).

A tropical place (hot savanna, seasonal forest, rainforest or marsh) keeps the four entries, so
that the festivals still match, but their pieces are those of two seasons: spring and winter are
dry, summer and autumn are the rains. The titles say so ("Summer (the rains)").

## Climate

| What | From |
|---|---|
| Land | the world's biome, else the location; coast, river and mountain as in [AROUND.md](AROUND.md) |
| Temperature | `world.temperature`, else the biome, else the location |
| Band | frozen (-3 or less), cold (to 7), mild (to 19), hot; a hot desert is always hot |
| Wet or dry | desert is dry; rainforest, temperate rainforest and marsh are wet; else `world.precipitation` (5 or less dry, 12 or more wet, between either); else rolled |

A piece is used only where its conditions hold, so a hot desert has no snow, a rainforest no
drought and an inland town no storm off the sea.

`world.precipitation` is Azgaar's yearly precipitation of the grid cell (`grid.cells.prec`, in
hundreds of millimetres), read from a Full JSON or a `.map`.

## Underground

A settlement under the ground has a family of pieces of its own (`Climate.family`: the `UNDER_*`
blocks of `weather/pieces.py`) and takes no row from the surface ones: sky, land, what people do,
hazards, omens, adventures and the ties that speak of the sky. Every row is written for life below
(damp, seeping water, vents, cold, what is seen from the entrances) or says that it happens above
("Above, ..." / "Arriba, ..."). The climate conditions above ground still apply.

## Ties

One to three per settlement, at most one a season, all to things the settlement really has:

- a **festival** held in that season;
- a **dish or drink**;
- a **good of trade** that a road hazard (snow, flood, storm, fog...) stops, or that the season moves;
- a **place around** that a road hazard closes, or that a calm season shows;
- a **notice of the board** that asks for hands the hazard makes urgent.

## Output

The text report, HTML, Markdown, the pages of a world, one note for the year in Obsidian and
Foundry, and the JSON field `weather` (see [JSON_SCHEMA.md](JSON_SCHEMA.md)). The players' copy
has everything except the omen and the adventure.
