# Local legends (content version 19)

Every notable place of a settlement has a local legend: what happened there, what people say about
it now and, for the game master only, what is really so. This page is for contributors. It says how
a legend is built, how the system keeps legends from repeating, how to add pieces, and how big the
system is today and where it is going.

The code is `python/fantasy_lore/legends.py` (the choice and the words), `legend_space.py` (the
arithmetic of the space of legends), `legend_pieces.py` (the format of a piece) and
`legend_pieces_a.py` to `_c.py` (the pieces). The tests are `python/tests/test_legends_19.py`.

## Where the ideas come from

The *structure* is inspired by two things, used as ideas only: the way the folklorist Vladimir Propp
described the folktale as a chain of functions (something happens, someone does it, something is
left, it ends one way), and the way folklore studies sort motifs into categories (a crime, a
miracle, a pact, a flood, a lost child). No text, no motif number and no tale of any book, index,
collection or website is copied. Every sentence in the pieces was written for this project, in
English and in Spanish. There is no external generator and no new dependency: a legend is made
with the project's own template system (the `<town>`, `<place>` and `<f:...|...>` marks).

## A legend is six independent pieces

A legend is a **skeleton** of six pieces, one from each table. Each piece is a bilingual template
with conditions, written on one line:

| Table | What it says | Example key |
|---|---|---|
| Origin | what happened | `flood`, `curse`, `lost_child`, `founding` |
| Actor | who did it | `ancestor_f` (a great-grandmother of a named person), `public_faction`, `hidden_faction`, `deity`, `stranger_cloak`, `white_stag` |
| Object | what remains | `cracked_bell`, `yard_well`, `wall_sword`, `nameless_grave` |
| Outcome | how it ended | `agreed_silence`, `parting_blessing`, `hospitality_law` |
| Saying | what people say now (a superstition, a custom, a warning, a proverb, a song) | `skipping_rhyme`, `no_back_turned` |
| Truth | what is really so, for the game master (a fraud, half true, still going on, a hook) | `invented_tale`, `real_culprit`, `sealed_cellar` |

The story is the origin, the object and the outcome, one sentence or two each. The saying is shown
after it ("Told today: ..."). The truth is never in the public text: it is in the game master's
part of the report ("LEGEND TRUTHS"), in the secret block of the place note of the Obsidian vault
and the Foundry journal, and it is left out of every players' copy, JSON included.

The pieces never read each other's text. They fit together because each one is a complete sentence
and because of the conditions below.

### Names inside a piece

A piece names the things of the settlement with marks: `<town>`, `<place>` (the notable place the
legend belongs to, with its article in lower case: "the Rusty Anvil", "el Yunque Oxidado"),
`<person>` and `<person2>` (adults of the settlement), `<ruler>`, `<deity>`, `<fac>` and `<hid>` (a
public and a hidden faction), `<who>` (the actor) and `<who_gm>`. The Spanish has the contracted
forms (`<place_de>` "del Yunque", `<place_a>` "al Yunque", `<place_en>`, `<who_de>`, `<who_a>`) and the
agreement marks of `faction_agreement` (`<w:fue el único|fue la única|fueron los únicos|fueron
las únicas>`), read with the gender and number of the actor (`w`), the place (`p`), the public
faction (`f`) and the hidden faction (`h`). English texts never conjugate with `<who>`: they use the
past tense, which does not change with the number. The full list is at the top of
`legend_pieces.py`.

A hidden faction is never named in the public text. The actor `hidden_faction` is told as "a
brotherhood that nobody names aloud" and the truth `real_culprit` names the real one.

### Conditions

A piece fits a place or it does not. The tokens are the ones of the festivals (terrain and climate
such as `coast`, `mountain`, `desert`, `snow`; what the place lives from, such as `fish`, `mine`,
`trade`; the type of settlement; faith and government) plus:

* `place:<family>` and `group:<group>`: the family (`tavern`, `smith`, `temple`, `grove`, `bank`,
  `healer`...) and group (`shop`, `service`, `worship`) of the notable place the legend is about.
  A forge gets the anvil and the night forge, an inn gets the table that is never booked, a temple
  gets the bell and the vision.
* `fac:<kind>` and `hid:<kind>`, `pubfac` and `hidfac`: a public or a hidden faction exists.
* `role:<role>`: a person with that role exists (`role:ruler`).
* `deity`: the world names the deity of the faith (an Azgaar world only).
* `foe` and `battle`: in an Azgaar world, a neighbouring state is an enemy or a rival, or the
  Chronicle has a battle fought at the burg. These feed the siege legend, for instance.
* `<table>:<tag>`: a tag of the piece chosen in another table. An actor with the tag `creature` makes
  `actor:creature` true; an origin may say `avoid actor:divine` (a deity does not catch a plague), an
  outcome `need origin:crime` (the wrong person was punished).

`need` is a list of groups joined by ` & `; each group holds when any of its tokens is true;
`avoid` rules the piece out when any of its tokens is true. So there is no shipwreck inland, no
hard winter in a desert, no sea serpent away from the coast, and no landslide in a plain.

## How big it is

The number of skeletons is the product of the sizes of the six tables. It counts every combination,
before conditions and before names; a given place fits about 2 % of them (0.2 % at worst, for a
sacred grove in a trading post with nothing else known about it, which is still some 10 million).

```
skeletons = origins x actors x objects x outcomes x sayings x truths
```

|  | Origins | Actors | Objects | Outcomes | Sayings | Truths | Skeletons |
|---|---:|---:|---:|---:|---:|---:|---:|
| Content version 19, this release | 56 | 33 | 60 | 30 | 45 | 35 | 5,239,080,000 |
| Minimum of the design (full volume) | 50 | 30 | 60 | 30 | 40 | 25 | 2,700,000,000 |

The count of the first line is computed by a test (`test_the_number_of_combinations_is_computed_from_the_tables`)
from the real tables, not written by hand; `legends.combinations()` gives it, and a test fails if
any table holds fewer pieces than `legends.TARGETS` (the minimum of the second line, the volume
the design promised). The extra pieces over the minimum are the ones that tie to the kinds of
faction, to a role, to the faith and to the lands. The names (a person, a faction, a place, a
deity) multiply the count again.

Every table mixes the tones: eerie (a lamp that is never lit, a figure at the door), tragic (a
child, a drowned ship), comic (a goat is blamed, a calendar is a day out), romantic (a wedding
where nobody is with whom they should be), heroic, shameful and mundane (an accounting error that
lasts thirty winters). Some truths are hooks the game master can play now: a living witness, a
letter on the road, a debt whose heirs are asking questions, a tunnel used at every new moon.

## Where a piece fits

The pieces are written to cover, and the tests check it (see "Coverage" below):

* every kind of notable place (the 18 families: smith, tavern, inn, temple, shrine, sacred grove,
  bank, healer, library, scribe, mage, craft, food, guards, intrigue, stores, stables, travel),
  with pieces of their own (the horseshoes of a smithy, the oven of a bakery, the globe of a mage's
  shop, the horn of a guard post, the mark on the door of a den of thieves);
* every type of settlement: hamlet, village, trading post, town (villa), city, capital and
  fortification;
* every terrain and climate the lore knows: coast, island, port, river, forest, mountain, plains,
  swamp, underground, valley, tundra, desert, snow, crossroads and border;
* the settings of faith and government: an Azgaar deity, a sacred grove, a theocracy, a monarchy, a
  republic or a council, and a settlement with no worship place at all;
* the factions: a piece may need a public or a hidden faction of a given kind (`fac:smugglers`,
  `fac:scholars`, `fac:healers`, `fac:watchmen`...), and a role (`role:law`, `role:worship`,
  `role:ruler`).

## How repetition is kept low

This is the core requirement. There is no global state: the skeleton of a legend is a pure
function of the key of its world and of its slot, so a single burg of a world and the whole world
agree.

### Inside one world: no two legends share a skeleton

* A skeleton is a number from 0 to `skeletons - 1` (the position of each piece, in a mixed radix).
* A **slot** is a small number that is unique in its world: `burg id * 6 + index of the place`,
  modulo 1,048,576 (2^20; a settlement has at most 6 notable places). A settlement standing alone
  uses the index of the place only, with its own key (its seed and its name).
* The key of a world is the id and the seed of its lowest burg, so a run of one state, a run of the
  whole world and the page of one burg are one world.
* `legend_space.Permutation` is a seeded bijection of the whole space (a Feistel network with cycle
  walking). A bijection never sends two numbers to the same one, whatever the key. The network
  works on pairs of numbers below `n = ceil(sqrt(size))` (a round adds a keyed hash of one half to
  the other modulo `n`), so the pairs number `n * n`, within a few parts in a hundred thousand of
  the size, the cycle walk almost never leaves the range, and one skeleton costs six hashes.
* The **lane** of a slot `k` is the set of skeletons `P(k + 1,048,576 * t)` for `t = 0, 1, 2 ...`, where
  `P` is the permutation. The numbers `k + 1,048,576 * t` are all different, and `P` is a bijection, so
  **the lanes of two different slots never meet**. Two legends of one world can never get the same
  skeleton, whatever their places and settlements are, and nothing has to be remembered or computed
  in world order.
* Inside its lane the slot draws, on a stream of its own, the first skeleton whose six pieces all fit
  its place (48 draws; a place fits about one skeleton in fifty, so most places find one at once);
  if the draws find none it reads the whole lane (about 5,000 skeletons at this size, holding on
  average 10 that fit the poorest place) for the best one. The fit of each piece to the place is
  worked out once for the place, not for every draw. The skeleton may also avoid the pieces that the other legends of the same settlement
  already use, so the legends of one place seldom share even a piece.

The guarantee holds for worlds with burg ids up to 174,762 (`1,048,576 / 6`; a test checks that
ids up to 100,000 never share a slot). A bigger id would reuse a slot, and with it the chance of a
repeat; Azgaar makes far fewer burgs. The lanes were 65,536 wide in the first batch (ids up to
10,922); widening them to 2^20 left every lane about 5,000 skeletons long.

### Across worlds and settlements

Every world and every settlement standing alone has its own permutation. The skeleton of one
legend is a random one of the roughly 100 million that fit its place (10 million at worst), so two
unrelated legends meet about once in a hundred million times. The test with 10,000 settlements
(33,320 legends) found 2 legends (0.006 %) that share a skeleton with another settlement, and none
inside a settlement; the first batch of 83 million skeletons found 36 (0.108 %). The test asserts
under 0.1 %. The fixture world (and a synthetic world of 120 burgs, with 720 legends) have no two
legends with the same skeleton except the wandering ones, which are the 3 % cap below.

### Wandering legends

As in real folklore, one story is sometimes told in several places, each time its own version. In a
whole-world run (and only there) at most 3 % of the burgs, chosen by a hash of their id, take the
skeleton of a legend of another burg: one of its nearby burgs, the ones of its own state first. The
burg tells it of its own place (the names, the person and the faction are its own) and the text
says so: "They tell the same story in X" / "También la cuentan en X". A burg that wanders never takes a story from
another that wanders, and a story that does not fit any of its places is not taken, so a burg may
have none. Every burg has at least one legend, so the repeats are at most 3 % of the legends of
the world; a world of fewer than 34 burgs has none. A settlement standing alone never has one.

The choice reads the profiles alone (the ids, the states and the nearby burgs), so the page of one
burg, the run of one state and the run of the whole world agree.

## Coverage

`test_legends_19.py` checks that nothing is left thin. For a place it works out the share of the
skeletons whose six pieces all fit (a seeded sample of 3,000 skeletons for each case) and asserts that
it is at least **0.15 %**, which is about 5 million skeletons. The floor is that high because the
lane of a slot holds about 5,000 skeletons: at 0.15 % the lane holds seven that fit on average, and
the lane with none (one in a thousand) falls back to the skeleton with the fewest pieces that do
not fit, which the other tests would catch. The cases:

* every family of place (18, and so every one of the 61 kinds of place, which belong to a family)
  with each group it can come from, in every type of settlement (hamlet, village, trading post,
  town, city, capital, fortification), knowing nothing more of the settlement: the poorest case;
* every land of the lore (25 locations and 13 biomes) in every type of settlement, for a tavern, a
  sacred grove and a smithy;
* every setting of faith (a deity, a grove, a theocracy, none) with every government;
* every one of the 50 kinds of faction, public and hidden, in a place.

Measured: the poorest family in the poorest type is the sacred grove (0.2 %, about 10 million);
every other family fits at least 0.54 %; the smith, the mage, the stores and the inn fit about 1 %.
The Spanish is checked for every piece with a masculine, a feminine and two plural places, and every
faction and actor in the four genders and numbers: no mark is left, no "de El", no verb of the wrong
number straight after the place, and no "se dice" in a saying (it follows "Hoy se dice:").

## Where it shows

* The full report, the Markdown and the HTML have a section "LOCAL LEGENDS" / "LEYENDAS LOCALES"
  (a place, its story, "Told today: ..."), after the festivals; the truths are in the game master's
  part ("LEGEND TRUTHS" / "VERDAD DE LAS LEYENDAS"), left out of a players' copy.
* The JSON has `legends` after `customs`: `place` (the index of the notable place), `skeleton` (the
  six keys), `text`, `saying`, `truth` and, for a wandering legend, `also` (the other burg). A
  players' copy keeps `place`, `text`, `saying` and `also` only. See [JSON_SCHEMA.md](JSON_SCHEMA.md).
* The Obsidian vault and the Foundry journal tell the legend and the saying in the note of the place,
  and the truth in a secret block of it.
* Content versions 1 to 18 have no legends: the key is absent and the text does not change.

## Adding pieces

1. Write the lines in `legend_pieces_a.py` to `_c.py` (or a new block, `_d`, and add it to the
   table in `legends.py`). Append them; never edit or remove a piece of a released version. Every
   piece of a version is marked with it (`parse_pieces(FROM, ...)`), and a later version appends its
   own pieces and raises `CONTENT_VERSION`.
2. Write original text, in English and in Spanish, as a whole sentence that reads well after any
   other piece of the table. Check the Spanish with the four grammars (`ms`, `fs`, `mp`, `fp`):
   the tests do, and a failing mark says which piece.
3. Say when it does not fit: a piece about water needs `river`, `coast` or `wet`; a piece about a
   forge needs `place:smith`; a piece that names `<fac>`, `<hid>`, `<ruler>` or `<deity>` must need
   `pubfac`, `hidfac`, `role:ruler` or `deity` (a test checks it).
4. Run the tests. The count, the repetition tests and the goldens (`UPDATE_SNAPSHOTS=1` rewrites
   `python/tests/snapshots/content19`) tell what moved.

Appending pieces changes which skeleton a slot gets, so a seed's legends change when a table grows.
That is allowed until the first release; from then on a new table of pieces needs a new content
version.
