# Travel between burgs

A burg of an Azgaar world has a section **Travel** / **Viajes**, after "Around the town" (first what
is a day away, then what is further off): the burgs nearest along the map's routes, with the days,
the price and a line or two about the way. A world run adds a table to the index and to the state
pages. Without a world, or a map without routes, unit or scale, nothing changes. All text is
original.

## The ways (reader, `azgaar/travel.ts`)

- The graph joins the cells of consecutive points of `pack.routes` (`roads`, `trails`,
  `searoutes`; other groups are ignored). A segment is as long as the distance between its two
  points, times the map's scale.
- Roads and trails are one layer, sea routes another. A traveller changes layer only at a port
  burg (its cell, or its haven). A sea route through another cell cannot be left there.
- `world.travel`: the at most 8 burgs nearest by route (a tie goes to the lower id).
- `world.hubs`: only for the hubs, the way to every other hub. The hubs are the state capitals (the
  60 largest); with fewer than 4 capitals the biggest burgs join them, up to 6.
- Each journey has `legs`: the distance by kind of route and by the land crossed (`forest`,
  `mountain` from height 70, `swamp` for wetland, `desert`, `cold` for tundra and glacier; none for
  open land and sea). Half of each segment counts for each end. A `.map` takes the height from its
  grid; a Minimal JSON has no cells, so no land.
- `border`: the way ends in, or passes a burg of, another state.
- `inn`: the name of the `inns` marker on the way, the nearest to the start.

## Days

| | Road | Trail | Sea |
| --- | --- | --- | --- |
| On foot, km a day | 30 | 24 | |
| On horse, km a day | 60 | 45 | |
| By ship, km a day | | | 150 |

The land slows walkers and riders: mountain and swamp to 0.6 of the pace, desert and cold to 0.75.
Forest and open land do not. Days are rounded to the half, and never below half a day. A journey
with sea legs says the total on foot and on horse, and how much of it is aboard.

Units are turned into kilometres as for the places around ([AROUND.md](AROUND.md)).

## Price

From the sheet's own price list ([PRICES_AND_MARKETS.md](PRICES_AND_MARKETS.md)): the passage is a
day's passage by boat times the days aboard (rounded up); for a rider, a bed and a night's
stabling for each night on the road. The list has no coach and no horse hire, so none is told; a
burg with no boat in its list tells no passage.

## Colour

From `derived_rng(seed, "travel")`, no line twice in a settlement (`travel/pieces.py`): 48 road
and trail lines by kind and land, 20 sea lines, 20 border lines, 15 season lines and 8 inn lines.
The first line tells the way (sea when it is half the trip or more; a hard land when it is a
quarter of the land legs or more). The second, when there is something to say, has the border, the
inn and sometimes the season that closes the way. The season comes from the burg's weather
([WEATHER.md](WEATHER.md)): storm and fog at sea; snow, avalanche, ice, landslide and rockfall in
the mountains; sandstorm in the desert; flood, mud, snow and ice elsewhere.

## The world run

The index has a table of every pair of the 12 largest hubs that are in the run. A state page lists
the ways from its capital to the capitals of its neighbours. The same goes to the state notes of
Obsidian and Foundry.

The JSON report has `travel` (`models.Journey`), left out when empty.
