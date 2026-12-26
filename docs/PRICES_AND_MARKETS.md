# Prices and market days (content version 20)

Every settlement has a price list (about thirty things in six groups), the money it counts in and
the days its market is held. This page is for contributors: how a price is made, which variable of
the settlement or of the Azgaar map moves which price and by how much, how a price is rounded and
shown, where the money comes from and how the market days are chosen.

The code is `python/fantasy_lore/prices.py` (the factors, the market and the section),
`price_items.py` (the catalogue of things and their reasons) and `coins.py` (the money). The tests
are `python/tests/test_prices_20.py`. Content versions 1 to 19 have no prices: no key in the JSON,
no section in the text.

Nothing is drawn. A price is the base price of the thing times the factors of the place, and every
factor is a fact of the settlement (a lore field) or, in an Azgaar world, of the map. Two burgs with
the same facts have the same prices, and two neighbouring burgs differ only where their facts differ:
there is no random noise.

## The price of a thing

```
price = base * tax * size * wealth * (the first cheap or dear reason that holds) * (what is imported) * (risk) * ...
```

The unit is the copper piece (a silver is 10 copper, a gold 100). The base price is for a place of
average wealth and size, with a tax of 5 %. The result is held between 0.45 and 2.6 times the base,
rounded (below) and then checked against the pairs that must hold.

### The catalogue

About 31 things plus up to two made here, in the order the report lists them:

| Group | Things (base price in copper) |
|---|---|
| Food and drink | bread 2, fresh fish 6, plain meal 6, good meal 30, ale 4, wine 20, fine wine 600, clean water 2 |
| Lodging | bed in the common room 10, private room 50, stabling for a night 10, hot bath 5 |
| Travel | riding horse 7,500, mule 800, cart 1,500, a day's passage by boat 20 (only where there is water) |
| Arms and gear | dagger 200, sword 1,500, bow 2,000, shield 1,000, shirt of mail 5,000, rope 100, lantern 300, firewood 4 |
| Services | healer's visit 100, letter by a scribe 20, guide for a day 100, messenger to the next town 50, lawyer for a case 300, hired hand for a day 20, hired sword for a day 300 |
| Made here | up to two, from the specialty (else from the land): grain, wool, salted fish, ore, timber, a tool, warehouse room, a candle, a copied book, arrows, a tailored coat, a portrait, a barrel of ale, salt, a fur cloak. Always about a fifth cheaper |

Each thing has a *class* that says how much wealth moves it (staples by the square root of the
wealth factor, common things by all of it, luxuries by its power of 1.5) and two flags: *imported*
(trade, ports, roads and markets move it) and *risky* (crime moves it).

Whatever the place, these pairs hold (checked after rounding, and repaired if a factor broke one):
bread < plain meal < good meal; wine < fine wine; bed < private room; mule < horse; dagger < sword;
hired hand < hired sword.

### Reasons

Each thing lists reasons in order of priority, `(tag, text)`, for cheap and for dear. The first
cheap reason that holds takes 28 % off; the first dear one adds 35 % (the water of a desert, 80 %).
The reason that moves the price most in the direction it moved is the note beside the price
("cheap: the town breeds horses" / "precio bajo: aquí se crían caballos"); a price within 13 % to
15 % of the base has no note, and neither has one that rounding left at the base price.

The tags are the ones the festivals use (`festivals.environment`: terrain, climate, what the place
lives from, type, faith, government) plus what the settlement has (a smith, a healer, a scribe,
stables, guards, guides) and, in a world, what the map says (below). "Dear what they lack": a
settlement with no smith (no smithy among its shops, services or places) pays 35 % more for arms; with
no healer, for a healer; with no scribe, for a letter.

## The factors of a place

### With no world (a settlement alone, or a watabou map)

| Fact | Moves | By how much |
|---|---|---|
| Type (capital 1.25, city 1.15, trading post 1.10, villa 1.05, fort 1.0, village 0.9) | the cost of living | to the power of the group: lodging and services 1, food 0.7, travel and gear 0.3, made here 0.2 |
| Wealth (Fabulously Rich 1.5 ... Average 1.0 ... No resources 0.75) | every price | by the class of the thing |
| Government (monarchy, empire, noble or military rule 8 %; no formal rule 0 %; the rest 5 %) | every price | the tax over 1.05 |
| Specialty, location and biome | the things they make or lack | the reasons above |
| Crime rate (Constant 1.3 ... Scarce 0.95) | the risky things: boat, guide, messenger, hired sword | as listed |
| Visitor flow (very low 1.08, many visitors 0.95) and the `trade` specialty (0.92) | what is imported | as listed |
| Port (0.88) | what is imported | |
| A map with a market (tag `plaza`, 0.92) / walls (room inside dearer) | what is imported / lodging | |
| A map with no market | food and gear 1.05, no market days | |
| District of the market: rich 1.08, poor 0.93 | lodging | |

### In an Azgaar world

Everything above still holds (the world fixes the location, the government and the specialty of the
burg, so those facts come from the map), and the map adds its own variables. The profile carries
them in the `world` block (`currency`, `people`, `features`, `temperature`, `economy`,
`culture.type`, and the existing `port`, `capitalOfState`, `biome`, `height`, `coast`, `river`,
`island`, `state.form`, `nearby`); `fantasy-city world` writes them from the `.map` (or the JSON
export) and the Python side reads them in `world_info`.

| Map variable | Where it comes from | Moves | By how much |
|---|---|---|---|
| `people` of the burg | population points times the map's rate | the cost of living, replacing the type table | `0.8 + 0.18 * log10(people / 50)`, between 0.8 and 1.4, to the power of the group |
| `capitalOfState` | burg flag | lodging and services | 1.08 |
| `features`: `port` | `burg.port` | what is imported; the boat | 0.88; the boat gets the cheap reason "many boats call here" |
| `features`: `plaza` | `burg.plaza`, a market centre | what is imported; the market days | 0.92; market held one step more often (below) |
| `features`: `walls` | `burg.walls` | bed and room | the reason "room inside the walls is scarce" (dear) |
| `features`: `citadel` | `burg.citadel` | sword, shield, hired sword | the reason "the garrison keeps the smiths busy" (cheap) |
| `features`: `temple` | `burg.temple` | the healer | the reason "the temple tends the sick" (cheap) |
| `features`: `shanty` | `burg.shanty` | bed, hired hand | the reason "the poor quarter" (cheap) |
| Routes of `nearby` (`by`: road, trail, sea) | the routes of the map that join the burg to its neighbours | what is imported; messenger; boat | road 0.94, trail 0.98, sea route 0.95 and a cheap boat, no route at all 1.10 and a dear messenger |
| Distance to the nearest capital of `nearby` | the nearest burg of group `capital`, with its unit | what is imported | `1 + min(0.12, km / 2500)` (km, mi and leagues are read; another unit says nothing) |
| `culture.type` | Azgaar's culture type | specific things | Naval: fish, boat, rope; Nomadic: horse, mule, stabling; Highland: mule; Hunting: bow; River: boat, fish; Lake: fish |
| `temperature` | mean yearly temperature of the cell, C | firewood, bath, water, fur cloak | 0 C or less is cold (fuel and baths dearer); 26 C or more is hot (water dearer) |
| `height` | height of the cell, 60 or more | mule, cart, guide, messenger | the mountain reasons |
| `biome`, `coast`, `river`, `island` | the cell | the things the land makes | the reasons above |
| `economy.salesTax` | `state.economy.salesTax` (0 to 1), Azgaar 1.163 | every price | `(1 + tax) / 1.05` |
| `state.form` | Azgaar's form of government (when there is no sales tax) | every price | Monarchy 8 %, Union 10 %, Theocracy 5 %, Republic 5 %, Anarchy 0, the defaults of the app |
| `economy.product` and `people` | gross product of the burg's last economy run | wealth | product per thousand people against a usual two, `1 + 0.1 * log10(x / 2)`, between 0.9 and 1.15 |
| `economy.treasury` | cash of the burg | nothing yet | carried in the profile, not used: a cash balance is not a price |
| `currency` | `moneyUnit` | the money | below |

The burg is told by its facts alone, so two burgs of one state with the same facts have the same
prices, and a burg that differs from another only in one variable differs in the prices that variable
moves, in the direction of the table. The tests build such pairs from the Zassen fixture.

A profile made before these fields (a hand-written one, or an older file) has none of them: the
world then tells no `plaza` and the market days are the type's, and the cost of living is the type's.

## Rounding and showing

A price is rounded the way people round it: to the copper below 20, to 5 below 100, to 10 below 500,
to 50 below 2,000, to 100 below 10,000 and to 500 above. The result has at most two kinds of coin
(a price below 20 copper is all copper; a price of a gold or more has no copper): "3 stars", "2 moons
and 5 stars", "75 suns", never "3 gold 7 silver 4 copper".

## The money

One internal unit, three coins: 1 gold = 10 silver = 100 copper. Where the coins come from:

1. **Azgaar names its money.** The app stores one unit for the whole map (`options.map.units.money.unit`
   in a `.map`, `moneyUnit` in the settings of a JSON export; the app offers uncia (default), mark,
   crown, sovereign, talent, florin or a name the user types, and says one unit is a gold coin of
   a troy ounce). It is the *gold coin* here, for every burg of the world, and the profile carries it
   as `world.currency`. The Spanish names of the six offered units are `uncia`, `marco`, `corona`,
   `soberano`, `talento` and `florín` (with their gender); a unit the user typed is kept as it is and
   takes the plural the app gives in English (an "s" unless it ends in one) and the regular one in
   Spanish (`s`, `es`, or none after `s` or `x`). Azgaar has one unit and no silver or copper, so
   those two come from the next rule. The `.map` fixtures of the project were trimmed and carry no
   unit, so the code reads the unit where the app's source writes it and treats a missing one as "the
   world names none"; checked against the source on GitHub, not against a real file.
2. **A burg of a world with no named money, or the silver and copper of one that has it,** are the
   coins of its state. There are 14 families of three made-up coins (a sun, moon and star; a crown,
   shield and nail; a lion, hare and sparrow; a tower, bridge and brick; and so on), each with its
   English and Spanish singular and plural and the Spanish gender; the family is chosen by a stable
   hash of the name of the state (else of the culture, else of the burg), so every burg of a state
   counts in the same coins. No coin is the money of a published setting.
3. **Anything else** (a settlement made alone) counts in plain gold, silver and copper
   ("2 gold and 3 silver", "2 monedas de oro y 3 de plata").

Spanish is written with digits ("1 corona", "2 coronas") so the number and the noun agree, and "y"
becomes "e" before a word that starts with the sound i (none of the coin words does).

## Market days

How often the market is held, by type: a capital and a city every day (with a big market on one
day of the week); a trading post every day when many visitors come, else every week; a fortification
every week (every day when it is a trade checkpoint); a villa every week; a village every week, or
once a month when it is a hamlet (Tiny or Small), at the new moon, at the full moon or on the first
day of the month.

The lore has no calendar of weekdays, so the days are *generic*: "the third day of every week" (one
of seven, chosen by a stable hash of the seed and the name), "once a month, at the new moon". The
game master puts them in the calendar of the table. Azgaar's calendar has months and eras but no
weekdays, so nothing of it is used.

In an Azgaar world the plaza flag (a market centre) moves the frequency one step up (none, monthly,
weekly, daily) and its absence one step down (so a hamlet with no plaza has no market, a city with
none holds it weekly); this only happens when the profile has the fields above. A watabou map with no
market building has no market days at all ("No fixed market: traders sell from carts and doorsteps
whenever they pass through"), and the words of this section never claim a market there other than that.

*Where*: the district of the map with most market buildings, or a rolled "Market Square" district
("in the district called ..."); without a district, the main square of a town, the village square, the
yard beside the road of a trading post, the main yard of a fort.

*What is sold most*: from what the place lives from, then its land: two phrases ("grain, vegetables
and cheese; also timber and game").

*The great fair*: when the settlement has a festival of content version 18 that is also a fair (the
Great Market, the Return of the Caravans, the Shearing Fair, the Flock Drive, the Last Sheaf, the
Fish Run, the guild patron, the Open Workshops, True Measures, the Horse Race, the First Ore), the
fair is held with it, in its season. Otherwise a capital, a city, a villa and a trading post have a
great fair once a year in spring, summer or autumn; a village or a fort has none.

## Output

The sheet (text, Markdown, HTML) has a section "PRICES AND MARKET" / "PRECIOS Y MERCADO"; the
Obsidian vault and the Foundry journal show it in the settlement's note, like the festivals. The JSON
has `prices`: see `docs/JSON_SCHEMA.md`.

## Where it is going

A notice board with rewards in this money (phase 16), and trade goods (what the place makes, buys and
sells) that would let the "made here" list and "sold most" come from the same table.
