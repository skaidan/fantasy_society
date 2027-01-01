# Around the town

Every settlement has a section **Around the town** / **Alrededores**, after the notice board: the
dangers and places within a day's travel. The code is `around/build.py`, the pieces are in
`around/pieces.py`; all the text is original. It draws from `derived_rng(seed, "around")`, after
the notice board.

## A place

- A **name**: the noun of its kind in one of the name patterns ("The {adj} {N}", "{person}'s {N}",
  "The {N} of the Black Firs"...). A marker of an Azgaar map keeps the name the map gives it.
- **Where** it lies: a direction, a journey ("Two hours north") and often a way ("following the
  river", "by the old road"). A place of the map also has its distance in the map's unit.
- **What is there**, in one or two lines.
- The **danger**: safe, be wary or deadly, and what it is.
- For the game master only, one or two places of the section have **what is really out there**.

## How many

| Type | Places |
|---|---|
| Village, trading post, fortification | 4 to 6 |
| Villa | 5 to 7 |
| City, capital | 6 to 8 |

## Kinds and conditions

Lairs, ruins, shrines, haunted spots, hideouts, hermits, battlefields, works (mine, quarry,
fishing ground, saltpans, woodcamp), crossings, gallows and wonders of the land. A kind is used
only where its conditions hold (`around.tags_of`: the tags of the notice board plus `lawless` for a
high crime rate and `hangs` when a sentence of the laws is the gallows): no sea beast inland, no
marsh in a desert, a smugglers' cave only with crime and a coast, river, mountain or cave. No two
places share a kind, at most two share a category, and there is always a lair. A volcano only ever
comes from a marker of the map.

## Ties

One or two places tie to the rest of the lore:

- the **notice board**: the lair of the beast of a bounty, or the place of something to be looked
  into; the notice then says "Leads to" with the name of the place;
- a **local legend**: where the old story of a place of the town began;
- the **history**: the ground of a war or siege the town remembers, or a battle of the map;
- the **faith**: a shrine of the deity, or one the clergy keep;
- the **trade**: the mine, quarry, fishing ground, saltpans or woodcamp of a good the town sells.

## In an Azgaar world

`fantasy-city world` writes `world.around`: at most 10 markers of the map and battles of its
Chronicle within a day's travel (48 km), nearest first, with the first sentence of the marker's
note, the direction, the distance in the map's unit and the route that passes through the place.
It needs the unit and the scale of the map (km, miles, leagues, versts or nautical ones). What
stands on the burg's own cell is in the town and stays in the sheet. See
[AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md).

The section tells those places first, with their own names (one slot is always left for an
invented place), in a line for their marker type, with "Those who know it say" and the note. A
battle is told with its year and, when the file links them, its war. The note is the map author's
text: it is never translated, and the players' copy leaves it out.

## Output

The text report, HTML, Markdown, the pages of a world, a note per place in Obsidian and Foundry
(in the Places folder), and the JSON field `around` (see [JSON_SCHEMA.md](JSON_SCHEMA.md)). The
players' copy has no secret and no note of the map.
