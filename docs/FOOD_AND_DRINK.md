# Eating and drinking (content version 22)

From content version 22 every settlement says what people eat and drink, what its taverns and
inns serve and what is done at table. The code is `python/fantasy_lore/food.py` (the choice and
the section), `food_pieces.py` (ingredients, bases, ways of cooking, lines of the dishes) and
`food_lines.py` (drinks, tavern names, crowds, customs). Versions 1 to 21 have no `food` key and
no section.

## Sources, in order of trust

1. **An Azgaar world**: `world.goods` (the food the burg produces) and the imports of
   `world.trade` come first: each food good has a dish or a drink of its own when there is room.
   Then `biome`, `temperature`, `coast`, `island`, `river`, `port`, `height`, `culture` (name and
   type), `religion` (name, deity) and `people`.
2. **The facts of the settlement**: type, specialty, wealth, location, districts (rich and poor
   quarters eat differently), crime, festivals, notable places, the taverns and inns of the map,
   and the trade goods and prices of versions 20 and 21 (`docs/TRADE.md`,
   `docs/PRICES_AND_MARKETS.md`). A settlement with no world works from these alone.

## The variables

| Variable | What it moves |
|---|---|
| Land, water, climate (tags of `prices.price_tags`, plus `sea`, `fresh`, `waters`) | which ingredients, drinks and ways of cooking there are |
| Goods made, bought or passing (`trade`, `world.goods`) | an ingredient or drink of a good is there whatever the land; a drink that comes only from outside says so |
| Wealth and districts | the dish of the rich, the dish of the poor, the crowd of a house, the price of a meal |
| Festivals | one dish of a festival of the place (fish, grain, mushroom and fruit festivals take their ingredient) |
| Religion, deity | a meat the faithful do not eat (never one on the menu), a fast, an offering |
| Culture and culture type | a custom of the people; the culture's name in a dish name |
| Settlement and map district names | the local name of a dish |

No fresh fish without water; fish with no water only when the place buys fish. No grain dish in a
desert that neither grows nor buys grain (millet excepted). No wine of the land in the tundra.

## The section

- **What people eat here**: 3 to 6 dishes by type. A dish is a base, a main ingredient and
  sometimes a way of cooking or a local name, with one line on what is in it and who eats it.
- **What people drink**: 2 to 4. Ales cost the mug of the price list, wines the bottle.
- **Taverns and inns**: the named ones of the notable places (at most 6), else up to 3 with
  made-up names, and how many more the map or the lists have. Each has a house speciality, who
  drinks there and the price of a meal (the `meal` of the price list, times 1.5 in a rich
  district and 0.75 in a poor one).
- **At table**: 0 to 2 customs or taboos.

Nothing in the section is secret, so the players' copy has all of it. Obsidian and Foundry also
write the speciality in the note of a tavern or inn.

Everything random comes from `derived_rng(seed, "food")`, a stream of its own.

## Volumes

| Table | Pieces |
|---|---|
| Ingredients | 142 |
| Bases | 49 |
| Ways of cooking | 35 |
| Drinks | 36 |
| Tavern name patterns (with 48 things, 38 adjectives, 12 kinds of house, 40 people) | 42 |
| Who drinks there | 35 |
| Customs and taboos | 28 |

## Distinctness

Measured over 400 seeds of each settlement type, alone: all 400 dish lists of every type are
different. Over 500 synthetic burgs (eight biomes, with and without coast and river): 0 identical dish lists, and of 2184 dish names 2072 are different (5% repeat, mostly cheeses, whose main thing is one of five milks).
