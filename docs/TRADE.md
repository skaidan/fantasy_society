# Trade goods (content version 21)

From content version 21 every settlement says what it makes and sells, what it buys, what passes
through and who holds the trade. The code is `python/fantasy_lore/trade.py` (the choice and the
section), `trade_goods.py` (the goods in both languages) and `trade_texts.py` (the lines). Versions
1 to 20 have no `trade` key and no section.

## Sources, in order of trust

1. **The economy of an Azgaar world** (1.163 and later): `world.goods` (what the burg produces),
   `world.trade` (exports and imports, the partner being the centre burg of a market) and
   `world.market` (its market, what is dear and cheap there). These are facts. It applies when the
   burg has goods or flows.
2. **The rest of the world block**: `nearby` (partners and routes when there is no economy), port,
   river, coast, biome, height, temperature, culture type, buildings, capital, sales tax.
3. **The facts of the settlement**: type, specialty, location, wealth, crime, factions, districts.
   Used alone, and to fill what the map leaves.

The section agrees with the price list (`docs/PRICES_AND_MARKETS.md`): without a map economy, what
the prices mark as made here is sold, and an imported thing they mark as dear is bought.

## How the goods are chosen

| Slot | With a map economy | Otherwise |
|---|---|---|
| Sold | exports, then what is produced, by amount (at most 5); filled to 2 from the facts | 2 to 5 by type, weighted by what the place lives from and its land |
| Bought | imports by amount (at most 5); filled to 2 with the dear goods of the market, then needs | 2 to 5 by type, dear imports of the prices first, then what the place lacks |
| Passing through | goods both exported and imported and not produced (at most 2) | 0 to 2, only at a port, trading post, capital, crossroads or with 3 roads |
| Partner | the centre burg of every market with a flow of the good, the largest first; its own market or square when that is it | a burg of `nearby` (road and capital weigh more), or a place of the land, never a name |
| Route | the `by` of that burg in `nearby`, none when it is not there | the `by` of the burg or of the place |
| Notes | one or two: who holds the trade (a faction) or a custom, and the market's dear and cheap goods with the sales tax | |

A good traded with several markets names them all ("to A, B and C"); lines about a route are
used only when they all share it. The cap of five goods per list counts goods, not markets.

A good made here and also imported is in both lists, and the bought line says that what is made is
not enough. The amounts of Azgaar only order the goods. A good that is not in Azgaar's default
catalogue keeps its name in both languages.

Secret notes (smugglers when crime is high, a hidden or criminal faction's hold) are `secret` and
are not in the section: they are told in the game master's part of the report ("TRADE
SECRETS"), which the players' copy does not have. Every section keeps at least one public note.

## Lines

Each line is `conditions || English || Spanish`: a line about ships needs a sea route, one about
the river a river. A place upriver or downriver
only takes lines that go that way, and livestock walks: it is never carted or packed. Grammar marks make a line agree with its good (`{it}`, `{lo}`, `{n}`...).

| Slot | Lines |
|---|---|
| Who makes a good, or where | 12 or more for each of 13 families (food, cellar, sea, hunt, livestock, wood, stone, metal, cloth, luxury, learning, craft, other) and 12 for captives |
| Sent to | 30, and 12 for the own market or square |
| Comes from | 25, and 10 for the own market or square |
| Passing through | 10 |
| Places of a settlement with no world | 22 |
| Trade notes | 14 on who holds the trade, 2 on a hidden hand, 8 on smuggling, 20 customs |
| Market and tax of the map | 7 on dear and cheap goods, 4 on the tax |

Captives, a good of Azgaar's catalogue, have lines of their own, told soberly.

Everything random comes from `derived_rng(seed, "trade")`, a stream of its own, after the prices.

## In the files

The JSON has `trade` with `sells`, `buys`, `through` and `notes`. A good has `good` (Azgaar's
name), `name`, `partners` (a list, the largest first; each with `kind` `burg`, `own` or `place`, `name`, `burg` when it is one), `route`,
`text` and, when it passes through, `sources`. World pages list the partner burgs of the run under
their own heading, and the vaults and journals of a world link them.
