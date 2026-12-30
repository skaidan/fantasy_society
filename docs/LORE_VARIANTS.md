# How varied the lore is today

This is the first step of [Phase 11](ROADMAP.md#phase-11--much-more-lore): what the lore draws
from, how soon a reader sees it repeat, and how to grow it without breaking old seeds. It is a
measurement and a proposal. The measurements below were made on the lore of the first release.

**Status.** The owner chose option (a) of section 4, a content version. Step 1 of section 5, the
mechanism with no new lore, is done: `fantasy_lore/content.py` and
[python-lore.md](python-lore.md#the-content-version). Step 2, content version 2 with many more
traits, wants and secrets, is done too, and so is content version 3 with many more again: see "Step 2
results" and "Step 2b results" at the end of section 5. Step 3, content version 4 with many more
general rumours (the place and people rumours; see "Step 3 results" below), is done. Step 4 is done in
two parts: content version 5 has many more relation reasons (see "Step 4a results" below) and
content version 6 has many more faction goals and methods (see "Step 4b results" below), and
content version 7 has many more reasons why a head of household lives alone (see "Step 4c results"
below). Step 5, content version 8 with many more traits and stories of the notable places, is done
too (see "Step 5 results"), and so are step 6 (content version 9, "Step 6 results"), many more
factions (content version 10, "Factions results") and step 7 (content
version 11, with many more professions and three phrases for every label of the village, trading
post and fortification texts, "Step 7 results"). The numbers in
sections 1 to 4 describe **version 1** (`--content 1`), which is the first release's lore and which
the script still gives byte for byte.

The numbers come from `scripts/count_lore_variants.py` (a test in
`python/tests/test_count_lore_variants.py` checks that it changes nothing it measures):

```bash
cd python
python ../scripts/count_lore_variants.py --count 3000            # mixed types, seeds 1..3000
python ../scripts/count_lore_variants.py --count 1000 --type village
python ../scripts/count_lore_variants.py --profiles DIR          # a folder of Azgaar profiles
python ../scripts/count_lore_variants.py --content 1             # the lore of version 1 (default: latest)
```

The same code and arguments give the same numbers. Three runs are used below: **mixed** (3000
settlements, the six types picked at random, seeds 1 to 3000), **profiles** (the 637 burgs of one
Azgaar world, in burg order, with their ties) and, where it matters, **villages** and **cities** alone.

## 1. The pools

### How a pool is chosen from, and what that means for old seeds

There are three kinds of pool:

* **Dice.** The tables of `tables.py` (70 tables, 367 entries) are rolled with `DiceRoller`, and
  the lists of shops, services and worship places are sampled from the same dice stream. These
  are the book's own tables. Everything else that depends on them (the whole settlement) comes
  after them in the dice stream.
* **A stream of its own.** Every narrative pool (people, families, factions, relations, rumours,
  places, names, ties) draws from `derived_rng(seed, part)`: `society`, `society-noble`,
  `factions`, `hooks`, `society-hooks`, `places`, `map-places`, `names:<type>`, `census`,
  `world-government` and one `ties:<pair of towns>` stream per pair. Inside a stream the draws
  follow one another, so a change in one pool can move everything drawn later from that stream.
  The streams also read each other's results (places, then rumours, then people, then factions, then
  the rumours about people), so a changed result is passed on even when the stream is not shared.
* **Counted.** A sentence frame chosen by position (`frames[person number % 5]`) uses no random
  number at all. Adding an option changes the text of old seeds but not their data (see 3).

### The pools, with their sizes

Options are English and Spanish pairs, so both counts are equal (the faction names are the only
case where Spanish has fewer distinct strings: 1116 against 1128 in English, because some pairs
share a translation). "Left" is the size of the list at the moment of the draw, from the traced
runs, which is what the filters leave (median, and the range).

| What | File and symbol | Options | Filter | Left | Drawn per settlement | Chosen how |
|---|---|---:|---|---|---|---|
| Traits | `society_traits.TRAITS`, `ROLE_TRAITS` | 61 + 6 for each of 6 roles | role; not used in this settlement | 60 (51 to 61); 6 (2 to 12) | 6.6 people, one each | `society` stream; half the draws take the role's list |
| Wants | `society_wants.MOTIVATIONS`, `ROLE_MOTIVATIONS` | 40 + 5 for each role | the same | 39 (31 to 40); 5 | 6.6 | `society` |
| Secrets (game master) | `society_wants.SECRETS`, `ROLE_SECRETS` | 39 + 5 for each role | what the person may not have | 37 (29 to 39); 5 | 6.6 | `society` |
| Professions | `society_roles.LEADERSHIP`, `LAW`, `KEEPERS`, `WORSHIP`; `society_work` | 33 + 19 + 17 rules with 1 to 3 professions each, and 61 places with one; 103 seen in 3000 | the government, the law, the place the person keeps | 1 to 2 | 6.6 | `society`; mostly fixed by the place |
| Given names | `society_family.FEMININE`, `MASCULINE` | 131 + 127 | gender; not repeated | 127 (105 to 200 with surnames) | 20 draws for names and surnames | `society` |
| Surnames | `society_family.SURNAMES` | 200 | not repeated | 200 | 5.6 families | `society` |
| Why a head lives alone | `society_family.ALONE_REASONS` | 6 | age | 5 | 1.2 (in 34%) | `society` |
| Faction names | `faction_names.NAMES` (12 adjectives times 7 nouns) | 84 for each of 14 kinds | kind; not used; not the name of a place | 84 (82 to 84) | 2.7 | `factions` |
| Faction goals | `faction_goals.GOALS` | 10 for each of 14 kinds | kind; public ones for a public faction; the map must allow it | 9 (6 to 10) | 2.7 (2.5 public) | `factions` |
| Faction methods (game master) | `faction_goals.METHODS` | 10 for each kind | kind; the map | 10 | 2.7 | `factions` |
| Relation reasons | `relation_reasons.REASONS` | 8 for each of 18 (bond, ends) pairs | bond and who is in it | 8 | 6.6 (4.0 known, 2.6 secret) | `factions` |
| Rumours | `hook_general`, `hook_people`, `hook_world`, `hook_places`, `hook_notable`, `hook_diplomacy` (`hooks.CATALOG`) | 104 templates, 127 variants (1 to 3 each) | type, fields, notable places, the map | 20 to 26 templates (5 to 40); 1 variant | 2.3 (2 for small types, 3 for cities) | `hooks`: template by weight, then variant |
| Rumours about people | `hook_society_catalog.TEMPLATES` | 56 templates, 112 variants (2 each) | the people, factions and relations that exist | 14 templates (2 to 28); 2 variants | 1.3 (1 or 2) | `society-hooks` |
| Notable place names | `places_names.NAMES` | 63 to 136 for each of 18 families | family; not used; no word shared with another place | 70 (36 to 136) | 3.3 | `places` |
| Notable place traits and stories | `places_text.TRAITS`, `STORIES` | 8 to 12 for each family (168 in all) | family | 8 to 12 | 3.3 each | `places` |
| District paragraphs | `district_lore.BODIES` | 3 for most of 30 (kind, wealth), 4, 6 and 10 for four | kind and wealth | 3 | 4.5, in 17% of settlements (cities) | counted: the first unused |
| Place openings, "it stands in", "stands here" | `places.OPENING_EN` and the NAMED, WHERE, STAND, ALSO lists | 5, 5, 4, 4, 3 | temple or not; has a district | the whole list | 3.3 places | counted (place number, shifted by a sum of the first name) |
| People paragraph frames | `society_lore.OPENINGS_EN` 5, `TRAIT_EN` 4, `WANT_EN` 5, `HOME_EN` 3, `ALONE_EN` 3, and the sentences inside `_pred` | 3 to 5 each | none | the whole list | 6.6 people | counted (person number, hard-coded `% 5`, `% 4`) |
| Faction paragraph frames | `faction_lore.OPENINGS_EN` 3, `GOAL_EN` 3, `ORDERS` 4, five strengths of 4 | 3 to 4 | influence | the whole list | 2.7 | counted (faction number) |
| Ties between towns | `world_ties_text.WORDINGS`, `SECRETS`, `COLOURS` | 3 for each of 17 kinds; 1 to 3 secrets for 11; 3 for each of 3 moods (15, 8 to 11 and 13 from version 13) | kind; some need both states | 3 | 3.7 per burg in a world | `ties:<pair>` stream |
| Festivals and customs (version 18) | `festival_kinds_a` to `_d`, `custom_kinds_a` to `_c`, `festivals.PATRONS`, `LEAD_*` | 97 festivals (2 or 3 sentences, a season list, a hook), 149 customs, 49 patrons, 6 + 6 + 4 leader sentences | type, terrain and climate, specialty, faith, government, public factions, people, notable places | tens of kinds | 2 to 4 festivals and 1 to 3 customs | `festivals` stream; weighted choice, patron and leader by stable hash |
| Local legends (version 19) | `legend_pieces_a` to `_c` | 56 origins, 33 actors, 60 objects, 30 outcomes, 45 sayings, 35 truths (1 to 3 sentences each) | kind of place, terrain and climate, faith, factions, ruler, wars of the burg, the other pieces | about 2 % of the 5.2 billion skeletons fit a place | one for each notable place | slot of the burg and the place, through a bijection of the space (no stream) |
| Settlement names | `names` (169 stems, 14 neutral words, 18 themes with 6 to 10 prefixes and 5 to 8 suffixes, 3 to 5 patterns by type) | 1700 to 2500 names for one type and location | type and location; a seam that reads badly is refused | | 1 | `names:<type>` |
| World, map and label prose | `prose_en`, `world_lore`, `map_lore`, `world_sheet_lore`, `name_meaning`, `heraldry*` | one phrase for each label or building count | the dice results and the map | | many | by label: no choice at all |
| Dice tables | `tables.py` | 70 tables, 367 entries (4 to 10 each; the die is written in the generator, not in the table) | type | | about 15 rolls | dice |
| Shops, services, worship | `tables.*_SHOPS`, `_SERVICES`, `_WORSHIP_PLACES` | 4 to 20 | type | the whole list | 3 to 20 | `rng.sample` on the dice stream |

The census (`census_lore`, `society_census`) is optional and for villages only; it is not measured.

Two things hide in the table.

* A **person's** paragraph is told with frames that depend only on the person's position in the
  list (`v = index`, then `OPENINGS[v % 5]`, `TRAIT[(v + 1) % 4]`, `WANT[(v + 2) % 5]`): the
  first person of every settlement opens the same way, the second the same way, and so on.
  The frames have no randomness, so for that part the real number of options is the number of
  positions, not the length of the lists. The same holds for the factions (`openings[index % 3]`)
  and the district paragraphs (rotating by how many districts of the same kind came before).
* The **rumours** are 127 variants but one per template for most (104 templates, 127 variants), and
  a settlement picks 2 or 3 from the 20 to 26 that its type and fields allow.

## 2. How soon a reader sees a repeat

The settlements of a run are read in order. For each topic, only the settlements that show it
count. Starting from every settlement in turn, the reader goes on until a settlement shows an
option that was already seen since the start (or shows it twice); that count is the "median to a
repeat" and the chances within 5 and within 10 are the share of starts that got a repeat by then.
"Recycled" is the share of what is shown that was already shown in the previous 10 settlements.
A template with other names is the same option (the names of the settlement, its people, factions
and places are masked; he, she, him, her are one word). All of it in English; Spanish uses the
same choices.

**Score** = prominence times how often the topic shows times the recycled share, so a topic that is
read by everyone in every settlement and is mostly recycled comes first. Prominence is my
judgement: 3 for what every reader reads at once (the lines of each person, rumours, places, the
public aims of factions), 2 for a later section, the game master's pages or something only some
settlements have, 1 for a detail or a label of the book's tables.

### Ranking (mixed run, 3000 settlements)

| # | Topic | Prom. | Shown in | Per settlement | Distinct seen | Median to a repeat | Within 5 | Within 10 | Recycled in 10 | Score |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Wants of the people | 3 | 100% | 6.6 | 70 | 2 | 100% | 100% | 67% | 2.01 |
| 2 | Traits of the people | 3 | 100% | 6.6 | 97 | 3 | 99% | 100% | 56% | 1.68 |
| 3 | Secrets of the people (game master) | 2 | 100% | 6.6 | 70 | 2 | 100% | 100% | 68% | 1.36 |
| 4 | Professions | 2 | 100% | 6.6 | 103 | 2 | 100% | 100% | 58% | 1.16 |
| 5 | Rumours about the place and the world | 3 | 100% | 2.3 | 145 | 4 | 75% | 99% | 38% | 1.14 |
| 6 | Reasons of the known relations | 2 | 100% | 4.0 | 123 | 4 | 87% | 100% | 39% | 0.78 |
| 7 | Traits of the notable places | 3 | 100% | 3.3 | 170 | 5 | 62% | 99% | 25% | 0.75 |
| 8 | Stories of the notable places | 3 | 100% | 3.3 | 172 | 5 | 62% | 98% | 25% | 0.75 |
| 9 | Book table: attitude, age, wealth | 1 | 100% | 1.0 | 11 to 13 | 4 | 74 to 81% | 100% | 65 to 70% | 0.65 to 0.70 |
| 10 | Goals of the factions (public) | 3 | 86% | 2.5 | 120 | 6 | 46% | 92% | 24% | 0.62 |
| 11 | Rumours about the people and factions | 3 | 100% | 1.3 | 109 | 8 | 26% | 75% | 20% | 0.60 |
| 12 | Surnames; given names | 2 | 100% | 5.6; 6.6 | 200; 258 | 4 | 76%; 81% | 100% | 24%; 23% | 0.48; 0.46 |
| 13 | Reasons of the secret relations (game master) | 2 | 100% | 2.6 | 146 | 6 | 44% | 91% | 21% | 0.42 |
| 14 | Methods of the factions (game master) | 2 | 92% | 2.7 | 142 | 6 | 47% | 92% | 22% | 0.40 |
| 15 | Why a head of family lives alone | 1 | 34% | 1.2 | 6 | 3 | 97% | 100% | 91% | 0.31 |
| 16 | Names of the factions | 2 | 92% | 2.7 | 1110 | 14 | 7% | 31% | 3% | 0.17 |
| 17 | Names of the notable places | 3 | 100% | 3.3 | 1733 | 13 | 10% | 36% | 3% | 0.09 |
| 18 | Paragraphs of the districts (cities) | 2 | 17% | 4.5 | 359 | 5 | 59% | 99% | 17% | 0.06 |
| 19 | Settlement name | 3 | 100% | 1.0 | 2667 | 108 | 0% | 1% | 0% | 0.00 |

Reading it: a reader has seen a repeated want after two settlements and a repeated trait after
three, and by the tenth settlement nearly every reader has met a repeat of almost everything.
Seven in ten wants and secrets, and more than half the traits and professions, were already shown
in the last ten settlements. The pools are used up: 3000 settlements show all 70 wants and 97
traits there are (the "Distinct" column is the size of the whole pool). Names (settlement, place,
faction) are fine: the problem is the sentences, not the names.

The same is true of the world of 637 burgs (profiles run): wants 64% recycled, traits 54%, professions 70%, secrets 65%, place traits 27%, place
stories 21%, rumours about the place 36%. What a world adds: the **ties** (3.7 a burg; 17 kinds with
3 wordings each) are 51% recycled with a median of 3 settlements to a repeat, the kind of tie
is 92% recycled (17 kinds) and the ties' secrets 66%.

### Sentences, by section (what a reader actually reads)

Counted over the English lore text, every sentence masked as above. A section made of many
sentences has a repeat almost at once, so only the recycled share and the type of pool matter.

| Section | Sentences each | Recycled in 10 | What it is made of |
|---|---:|---:|---|
| People | 29.7 | 32% | the pools above, joined by position-counted frames |
| Factions | 13.9 | 45% | names, goals and strength sentences; counted frames (3 to 4 options) |
| For the game master (truths, secrets, methods, bonds) | 11.0 | 31% | the same pools |
| Notable places | 10.0 | 26% | traits and stories (8 to 12 a family), counted openings |
| Introduction | 3.6 | 31% | prose by label (one phrase for each dice result), district paragraphs |
| Rumours | 3.7 | 32% | 127 variants |
| Fortification sections (structural status, order and resources, tactical position) | 2.0 | 94% | one phrase for each dice result: 8 sentences in all |
| Ties of the people | 3.2 | 60% | relation sentences |

By type, a reader who reads only one type meets more repeats, because each type uses a subset:
among **villages** wants are 60% recycled, professions 83%, the sentences of the introduction
69%; among **cities** wants 76%, traits 64%, professions 82%, rumours about the place 50%,
the public aims of the factions 43%, reasons of the known relations 48%, and the median to a
repeat is 2 settlements for the people texts and 3 for rumours (1 for the sentences of the people
section: consecutive cities already share one).

## 3. What changes in old seeds when an option is added

All the experiments below add an option **in memory** (nothing is committed) to one pool, generate
150 settlements of each of the six types (900) with the same seeds, and compare the output
(`settlement_to_dict`) part by part with the unchanged code. The ties experiment uses the 637
profiles.

### The mechanism

The generators draw with `choice`, `randint`, `randrange`, `sample` (rejection sampling: a number
of bits is read and a value out of range is thrown away and read again) or with `choices` (one
float per draw, scaled to the size). Measured on 20,000 seeds, adding one option to a list of
n gives a different pick in this share of draws:

| From n to n+1 | `choice` | Why |
|---|---:|---|
| 61 to 62 | 1.5% | same 6 bits; only the value 61 is now accepted |
| 63 to 64 | 98.5% | the number of bits goes from 6 to 7: every draw changes |
| 64 to 65 | 1.6% | the same 7 bits |
| 10 to 11 | 9% | |
| 169 to 170 | 0.5% | |
| 61 to 610, 12 to 120 | 99.8%, 99.2% | ten times larger: the bits and the mapping change |
| `choices`, 61 to 62 | 49% | one float each, scaled: half the picks move, but the stream is not shifted |

So **one added option mostly leaves old seeds alone, ten times as many options changes every
seed**. And when a draw of `choice` does change, it consumes a different amount of the stream, so
every later draw of the same stream moves too.

### The experiments (900 settlements unless stated)

| Pool and change | Settlements changed | What changed |
|---|---:|---|
| `CITY_SHOPS` +1 (dice sample) | 150 of 150 cities | every dice field and everything after them |
| `CITY_LOCATION` +1, die d10 to d11 (dice table) | 8 of 150 cities (5%) | when it changes, the rest of the settlement from there |
| `TRAITS` +1 (society) | 63 (7%) | traits 63; also families 25, relations 24, rumours 20, names of people 20, factions 17 |
| `ROLE_TRAITS['ruler']` +1 | 139 (15%) | the same parts |
| `SECRETS` +1 | 81 (9%) | the same parts |
| `SURNAMES` +1 | 30 (3%) | people, families, relations, factions |
| `TRAITS` ten times (61 to 610) | 888 (99%) | traits 888; families 416, relations 398, names of people 380, rumours 348, factions 343 |
| `GOALS['guild']` +1 (factions) | 39 (4%) | factions, relations, rumours only |
| `GOALS['guild']` ten times | 270 (30%) | only settlements with a guild; factions, relations 82, rumours 109 |
| `REASONS[alliance, people]` +1 | 178 (20%) | relations; rumours 5 |
| a general rumour template +1 (hooks) | 133 (15%) | rumours; 4 settlements also changed people (hooks steer who is chosen) |
| a second variant of one rumour | 6 | rumours |
| a variant of one people rumour template (`society-hooks`) | 12 | rumours |
| places `TRAITS['tavern']` +1 | 6 | notable places |
| places `TRAITS['tavern']` ten times | 122 (14%) | notable places (3 rumours, 1 settlement's people) |
| places `NAMES['tavern']` +1 | 1 | notable places |
| `names.STEMS` +1 | 3 | settlement name only |
| `names.STEMS` ten times | 638 (71%) | settlement name only |
| notable-place openings, a sixth one (counted) | 431 (48%) | text only; no data changes |
| `society_lore.TRAIT_EN` +1, nothing else changed (counted, `% 4` hard-coded) | 0 | the new option is never used |
| `district_lore.BODIES[mixed, Moderate]` +1 (counted) | 0 of 300 | never reached: the first unused option comes first |
| a tie wording for kind `cousins` +1 (637 burgs) | 211 burgs of 637 | tie texts; 18 ties changed kind or partner; nothing else of the settlement |

What this shows:

* **No pool grows without changing old seeds in the part it feeds.** The only question is how far
  the change reaches.
* The dice pools reach everything after them (the whole settlement), so growing them is the most
  expensive. They are the book's tables and need no growth.
* The `society` pools (traits, wants, secrets, names of people) reach every later draw of the
  society stream: people, families, then factions, relations and rumours that read them. This is
  where the growth is needed most and it is where it hurts most.
* The `factions`, `hooks`, `places` and `names` pools reach less, because they come later or
  feed little: a goal changes factions, relations and the rumours that quote them; a name stem
  changes only the name.
* A counted pool never moves data, but an appended option is **not shown**: counted frames with a
  hard-coded modulus or a "first unused" rule do not reach an appended option, and a changed
  modulus changes the text of almost every seed.

## 4. Ways to grow without breaking old seeds

**(a) A content version written in the output and accepted as an option.** Each option carries
the version that added it (a number next to it, or a list per version that is appended and never
reordered). A draw uses the options whose version is at most the settlement's. The output says
`"content": N`, and a seed, a profile or the CLI can ask for an older one.

* Effect, measured: with the ten times larger `TRAITS` and a gate that hides the new traits (version
  0) 0 of 900 settlements changed; with the gate open (version 1) 888 changed, as in section 3.
  A seed plus its version always gives the same text.
* Cost on this code: every draw of a text pool needs the filter (`_Builder._pick`, `NamePool`,
  `add_factions`, `build_relations`, `choose_places`, the hooks). The filter must come before any
  sort or weight that reads the pool (`generate_hooks` sorts the catalogue by a hash of each key,
  so a new template must not enter the sort in an old version). Counted frames need the
  modulus to be the length at that version, not a literal (`% 5`, `% 4`). Old options may never
  be removed, reordered or edited, and the goldens must be written for a chosen version (the
  default would move on each bump, so tests pin it). One more field in the JSON
  (`docs/JSON_SCHEMA.md`, the schema, the web page) and one more option in the CLI.
  The code does not duplicate content, since versions are prefixes of one list.
* What it keeps: byte-identical output for a (seed, version). What it does not do: show the old
  seed's text in the new version, which is meant to differ.

**(b) New options only in pools whose draw disturbs nothing else.** Section 3 shows that the
pools that reach little are `names` (the last thing its stream does), the place names and traits,
and a goal or a reason (the tail of the factions stream). But even these change the old seed in
the part they feed (a stem: the name of 3 of 900 now, 71% when ten times larger), so this is not
"old seeds stay": it is "old seeds change less". It is also no use for the pools that need growth
most (traits, wants, secrets, rumours, relations) because they sit early in a stream or are read
by later ones. Cost: nothing to build; the benefit is only a smaller blast radius.

**(c) A separate derived stream for each pool.** Each text pool draws from `derived_rng(seed,
"pool:traits")` and so on, so growing a pool moves only that pool. Prototype in memory for the
traits, wants and secrets: switching them to their own streams changes **all** 900 old settlements
once (the society stream is no longer consumed by them); after that, making the traits ten times
larger changed the traits, wants and secrets of 886 settlements and **nothing else** (names, ages,
families, factions, relations and rumours identical). The pool itself still gives different picks
for every seed.

* Cost on this code: one stream per pool, each name a permanent contract (a new pool adds a new
  name; renaming moves every seed). The `used` sets ("not used before in this settlement") need to
  live with the pool's stream. The one-time change of every old seed.
* It limits the damage but keeps no old seed's text. It combines with (a): the version decides
  which options exist, the stream decides that nothing else moves.

**(d) Accept that seeds change in a major version.** Add the content, regenerate the goldens,
state it in the changelog and the release notes (the package is 0.x, so semantic versioning allows
it).

* Cost: nothing to build, the cheapest by far. Every saved seed gives other people and other texts
  afterwards; a game master who keeps a seed and not the text loses the settlement. The old
  goldens go (`python/tests/snapshots`), and with them the proof that a refactor changed nothing.
  Each later growth is another break unless the version is added then.

**Recommendation: (a), with (c) as the later refinement for the three pools of the people.**
The growth asked for is ten times larger, which by section 3 changes every seed, so (b) cannot keep
old seeds, and (d) throws away the property that this code is built around (the generator's own contract says "seeded
output must stay stable"). (a) is the only option that gives byte-identical output for a stored
(seed, version), it duplicates nothing because versions are prefixes of one list, and it can be put
in first with no content (version 1 equal to today) so that the mechanism is tested before any
growth. (c) can come after, to keep a growth of the traits from moving the names and ages of the
same version-2 settlement; it is not needed to keep old seeds. The owner decides.

## 5. Growth targets and an order of work

Targets are what the measurements ask for: a median of at least 10 settlements to a repeat for
what every reader sees, and no pool with fewer than about 30 options left after the filters.
A pool of n equally likely options shown k times a settlement is repeated within 10 settlements
by most readers unless n is more than a few times larger than 10 k, so the people texts (6.6
a settlement) want a few hundred. Both languages together, each option written once as a pair.

| Pool | Today | Target | Why |
|---|---:|---:|---|
| Traits | 61 + 6 a role | 400 + 30 a role | rank 2; every person |
| Wants | 40 + 5 a role | 300 + 25 a role | rank 1 |
| Secrets | 39 + 5 a role | 300 + 25 a role | rank 3 |
| Professions | 103 seen | 300, several for each place and role | rank 4; most roles have 1 |
| Rumours about the place | 127 variants (104 templates) | 800 (more variants of each template, then new templates) | rank 5; read by everybody |
| Rumours about people and factions | 112 variants | 500 | rank 11 |
| Reasons of relations | 8 a (bond, ends) | 40 | rank 6 and 13 |
| Notable place traits and stories | 8 to 12 a family | 80 a family | ranks 7 and 8 |
| Faction goals and methods | 10 a kind | 60 a kind | ranks 10 and 14 |
| Why a head lives alone | 6 | 30 | rank 15 |
| Frames of the people and faction paragraphs and the place openings | 3 to 5 a slot, chosen by position (version 8); 8 to 14 a slot, in the order of the settlement (version 9) | 20 a slot | the hidden repeat of section 2 |
| District paragraphs | 3 a kind and wealth | 12 | cities |
| Fortification, village and other label prose | one phrase a label | 3 a label, picked by a draw | the sections at 94% recycled |
| Ties of towns | 3 a kind, 1 to 3 secrets | 15 a kind, 8 secrets | a world has 3.7 a burg |
| Given names, surnames | 258, 200 | 600, 600 | rank 12, low |
| Faction and place names, settlement names | 1128, 1403, 1700 to 2500 | leave | ranks 16 to 19 |

Small pull requests, in this order (each one adds options in English and Spanish only, re-runs the
script and updates the numbers here):

1. The content version (version 1 equal to today, the field in the output and the schema, the
   option in the CLI, the filter in every draw, tests that an old version gives today's bytes).
   No content. **Done**: the owner chose (a); see "The content version" in
   [python-lore.md](python-lore.md#the-content-version) and the append-only rule in "Growing the
   lore". Every pool of this document is read through `visible` (`fantasy_lore/content.py`), the die
   of a table is its top roll for the version in use, and the counted frames take their modulus from
   the filtered list. `scripts/count_lore_variants.py` gives the same numbers as before.
2. Traits, wants and secrets, with the role lists (the most prominent and the most repeated).
   **Done** (content versions 2 and 3): see "Step 2 results" and "Step 2b results" below.
3. Rumours: more variants for the templates that have one, then new templates; and the rumours about people.
   The rumours about the place and the world and the rumours about the people are **done** in
   content version 4: see "Step 3 results" below.
4. Relation reasons, faction goals and methods, why a head lives alone. The relation reasons are
   **done** in content version 5, the faction goals and methods in content version 6 and why a head
   lives alone in content version 7: see "Step 4a results", "Step 4b results" and "Step 4c results"
   below.
5. Notable places: traits and stories. **Done** in content version 8: see "Step 5 results".
6. Frames chosen by position: a hash of the settlement for the people paragraph, the faction
   paragraph, the place openings; this needs the version, because it changes the text of every
   old seed. **Done** in content version 9: see "Step 6 results". Many more factions and kinds of faction: content version 10, see "Factions results".
7. Professions, and the label prose of the fortification, village and other generators.
   **Done** in content version 11: see "Step 7 results".
8. Districts and the world and map sentences. **Done** in content version 12: see "Step 8 results".
9. Ties between towns. **Done** in content version 13: see "Step 9 results".
10. Names, last. **Done** in content version 14: see "Step 10 results".
11. Faction agreement. **Done** in content versions 15 and 16: see "Faction agreement (content version 15)".

### Step 2 results (content version 2)

Version 2 appends 385 general traits, 292 general wants and 311 general secrets, and 20 to 25
more of each for every role (ruler, guard, priest, trader, healer, soldier). Nothing of version 1
was edited, removed or reordered, and version 1 still gives the bytes of the first release (every
older golden is unchanged and is generated with `content=1`). The same mixed run (3000 settlements,
seeds 1 to 3000), once with `--content 1` and once with `--content 2`:

| Pool | Version 1 | Version 2 | Target |
|---|---:|---:|---:|
| Traits, general list | 61 | 446 | 400 |
| Traits, each role list | 6 | 31 | 30 |
| Wants, general list | 40 | 332 | 300 |
| Wants, each role list | 5 | 26 to 30 | 25 |
| Secrets, general list | 39 | 350 | 300 |
| Secrets, each role list | 5 | 25 to 26 | 25 |

| Topic | Distinct seen | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |
|---|---:|---:|---:|---:|---:|
| Wants of the people, version 1 | 70 | 2 | 100% | 100% | 67% |
| Wants of the people, version 2 | 499 | 5 | 68% | 99% | 16% |
| Traits of the people, version 1 | 97 | 3 | 99% | 100% | 56% |
| Traits of the people, version 2 | 635 | 5 | 61% | 99% | 13% |
| Secrets of the people, version 1 | 70 | 2 | 100% | 100% | 68% |
| Secrets of the people, version 2 | 510 | 4 | 69% | 100% | 16% |

"Distinct seen" counts the role lists as well as the general one. The share recycled in the last
ten settlements falls from about two thirds to about one sixth, but the median to a first repeat
(a reader has seen 6.6 people a settlement, each with a trait, a want and a secret) only moves from
2 or 3 to 4 or 5: the target of section 5 for this part was the size of the pools, which is met, and
a median of 10 would need about three times as many options again, or the secrets and wants not
drawn from one flat list. The run with `--content 1` reproduces every number of sections 1 and 2.
In the inventory the "Options" column of the script counts every option of a pool, whatever the
version (446 traits both times); the column "Left" is what the version in use sees.

### Step 2b results (content version 3)

Version 3 appends 847 more general traits, 676 wants and 650 secrets, and 30 or 31 more of each
for every role (ruler, guard, priest, trader, healer, soldier). It follows the same rules as
version 2 and nothing of versions 1 and 2 was edited, removed or reordered: `--content 1` and
`--content 2` still give byte for byte what they gave before (the goldens of both are unchanged and
generated under their versions; a small set of goldens of version 3 is added). The same mixed run
(3000 settlements, seeds 1 to 3000), once with `--content 2` and once with `--content 3`:

| Pool | Version 2 | Version 3 |
|---|---:|---:|
| Traits, general list | 446 | 1293 |
| Traits, each role list | 31 | 61 or 62 |
| Wants, general list | 332 | 1008 |
| Wants, each role list | 26 to 30 | 56 to 60 |
| Secrets, general list | 350 | 1000 |
| Secrets, each role list | 25 to 26 | 55 to 57 |

| Topic | Distinct seen | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |
|---|---:|---:|---:|---:|---:|
| Wants of the people, version 2 | 499 | 5 | 68% | 99% | 16% |
| Wants of the people, version 3 | 1355 | 6 | 39% | 89% | 7% |
| Traits of the people, version 2 | 635 | 5 | 61% | 99% | 13% |
| Traits of the people, version 3 | 1664 | 7 | 35% | 85% | 6% |
| Secrets of the people, version 2 | 510 | 4 | 69% | 100% | 16% |
| Secrets of the people, version 3 | 1345 | 6 | 40% | 89% | 7% |

The share recycled in the last ten settlements halves again (from about one sixth to about one
fourteenth) and the chance of a repeat within five settlements goes from about two thirds to about
two fifths, but the median to a first repeat only moves from 4 or 5 to 6 or 7: a reader sees 6.6
people a settlement, each with a trait, a want and a secret, so a median of 10 would need the
pools to be several times larger again, or the texts not to be drawn from one flat list.

### Step 3 results (content version 4, the rumours about the place and the world)

Version 4 grows the general rumour catalogue (`hooks.CATALOG`, the rumours about the place, the
people, the world, the landmarks and districts, the notable places and the neighbours). Each
variant is a rumour and the truth behind it, in English and in Spanish. It follows the same rules
as versions 2 and 3: every new variant and template is appended with `added(4, ...)`, nothing of
versions 1 to 3 was edited, removed or reordered, and `--content 1`, `--content 2` and
`--content 3` give byte for byte what they gave before (the goldens of those versions are
unchanged; a small set of goldens of version 4 is added). The count, from version 3 to version 4:

| Module | Templates, v3 | Templates, v4 | Variants, v3 | Variants, v4 |
|---|---:|---:|---:|---:|
| General (any settlement) | 14 | 34 | 14 | 184 |
| People (crime, wealth, leaders, forts) | 22 | 31 | 33 | 144 |
| World (place, age, specialty, location) | 28 | 43 | 33 | 226 |
| Places (landmarks, government, districts) | 18 | 23 | 20 | 117 |
| Notable places | 17 | 21 | 17 | 101 |
| Neighbours (diplomacy) | 5 | 8 | 10 | 45 |
| **Total** | **104** | **160** | **127** | **817** |

The same mixed run (3000 settlements, seeds 1 to 3000), once with `--content 3` and once with
`--content 4`:

| Topic | Distinct seen | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |
|---|---:|---:|---:|---:|---:|
| Rumours about the place: the template alone, version 3 | 97 | 4 | 78% | 100% | 41% |
| Rumours about the place: the template alone, version 4 | 150 | 5 | 64% | 99% | 32% |
| Rumours about the place and the world, version 3 | 144 | 4 | 75% | 99% | 38% |
| Rumours about the place and the world, version 4 | 736 | 10 | 16% | 57% | 8% |
| Sentences of Rumours (rumour and truth), version 3 | 254 | 4 | 82% | 100% | 32% |
| Sentences of Rumours (rumour and truth), version 4 | 847 | 6 | 41% | 90% | 12% |

The wording of a rumour (the variant) now reaches a median of 10 settlements before a repeat, the
target of section 5, and the share recycled in the last ten settlements falls from about two
fifths to one twelfth. The template alone (what a rumour is about) repeats sooner, a median of 5,
because a settlement picks its rumours from the hooks its data allows, and a village or a trading
post is offered fewer than a city. The truths are tied to their variant, so they repeat as often.

### Step 3 results (content version 4): the rumours about the people

Step 3 has two parts that do not touch each other: the general catalogue `hooks.CATALOG` (rumours
about the place and the world) and `hook_society_catalog.TEMPLATES` (rumours about the people,
factions and relations that exist). Version 4 appends 396 variants to the second, in 78 new
templates and as extra variants of the 56 old ones, in English and Spanish, each with its truth for
the game master (sometimes true, half true or false). Every relation, kind of faction, role and
join has 8 to 12 new variants; the hidden band of criminals has 12 more symptoms; three new frames
open the truth of a faction text. Nothing of versions 1 to 3 was edited, removed or reordered: the
new templates carry `since=4` and are filtered out by `visible` before any sort or draw, so
`--content 1`, `--content 2` and `--content 3` still give byte for byte what they gave before. The
same mixed run (3000 settlements, seeds 1 to 3000):

| People rumours | Version 3 | Version 4 |
|---|---:|---:|
| Templates | 56 | 134 |
| Variants | 112 | 508 |
| Distinct seen in 3000 settlements | 110 | 473 |
| Effective (what the repeat metric counts) | 77 | 343 |
| Median to a repeat | 8 | 17 |
| Within 5 settlements | 28% | 6% |
| Within 10 settlements | 76% | 22% |
| Recycled in the last 10 | 20% | 4% |

A reader now meets a repeat of a rumour about the people after 17 settlements, not 8, and only a
fifth of the readers have met one by the tenth settlement. A settlement tells only one or two of
them (1.3 on average), so the size of the pool, more than the draw, is what sets the median.

### Step 4a results (content version 5, the relation reasons)

Version 5 appends 32 reasons to each of the 18 lists of `relation_reasons.REASONS` (a kind of bond
and the two ends it can join), from 8 to 40: 576 new reasons, in English and Spanish, in
`relation_reasons_5.py`. Each is a whole sentence about both ends, true whether the relation is
known or secret, with the gender marks of the person at either end, and none says anything about a
trait, a want or a secret of its own. The themes are work and trade, family and weddings, a fire or
a hard winter, a trial, money and land, faith, a feud. Nothing of versions 1 to 4 was edited,
removed or reordered: the new reasons carry `since=5` and are filtered out by `visible` before the
draw, so `--content 1` to `--content 4` give byte for byte what they gave before (checked for each of
versions 1 to 4 on 4800 settlements, six types by 200 seeds with no profile and with each of three
profiles, as the data of the whole settlement, and on 4176 full texts in both languages, with and
without the player copy, against the same code of main; a small set of goldens of version 5 is
added). The same mixed run (3000 settlements, seeds 1 to 3000), once with `--content 4` and
once with `--content 5`:

| Topic | Distinct seen | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |
|---|---:|---:|---:|---:|---:|
| Reasons of the known relations, version 4 | 122 | 4 | 84% | 100% | 39% |
| Reasons of the known relations, version 5 | 601 | 7 | 31% | 81% | 9% |
| Reasons of the secret relations (game master), version 4 | 146 | 6 | 44% | 91% | 21% |
| Reasons of the secret relations (game master), version 5 | 701 | 12 | 11% | 41% | 5% |

A settlement shows 4.0 known and 2.6 secret reasons, so a reader meets a repeat of a known reason
after 7 settlements, not 4, and of a secret one after 12, not 6: the secret ones reach the target of
10 and the known ones do not, because a reason is drawn from the 40 of its own list, and a
settlement with several relations of the same kind and ends shares one list among them. The share
recycled in the last ten settlements falls from two fifths to one eleventh for the known reasons
and from one fifth to one twentieth for the secret ones. Reaching a median of 10 for the known
reasons would need about twice as many again.

### Step 4b results (content version 6, the faction goals and methods)

Version 6 appends 50 goals and 50 methods to each of the 14 kinds of faction (`faction_goals.GOALS`
and `METHODS`, from 10 to 60 each): 700 new goals and 700 new methods, in English and Spanish, in
`faction_goals_6.py`. A goal is something that can be won or lost soon, an infinitive that reads
after "wants to", "Its declared aim is to" and "For now it is working to"; a method is a gerund
that reads after "works by" and "it goes about it by", often a little shady, for the game master.
Every goal has a theme (money, land, faith, order, secrets or folk), each theme at least four
times for each kind so that two factions of a kind can be rivals, and about 1 goal in 5 is private
(one a faction would not say in public: spying, the ruin of a rival, a cover-up, a crime) for the
merchants, the criminal, the household and the court, and fewer for the others: 73 of the 700 are
private, and a public faction never states one. Nothing of versions 1 to 5 was edited, removed or
reordered: the new options carry `since=6` and are filtered out by `visible` before the draw, so
`--content 1` to `--content 5` give byte for byte what they gave before (checked for each of
versions 1 to 5 on 4800 settlements, six types by 200 seeds with no profile and with each of three
profiles, as the data of the whole settlement, and on 4176 full texts in both languages, with and
without the player copy, against the same code of the base branch; a small set of goldens of
version 6 is added). The same mixed run (3000 settlements, seeds 1 to 3000), once with
`--content 5` and once with `--content 6`:

| Topic | Distinct seen | Effective | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |
|---|---:|---:|---:|---:|---:|---:|
| Goals of the public factions, version 5 | 121 | 100 | 6 | 46% | 91% | 24% |
| Goals of the public factions, version 6 | 714 | 595 | 13 | 10% | 37% | 4% |
| Methods of the factions (game master), version 5 | 142 | 123 | 6 | 46% | 93% | 22% |
| Methods of the factions (game master), version 6 | 844 | 706 | 13 | 11% | 37% | 4% |

A settlement shows 2.5 public goals and 2.7 methods, so a reader meets a repeat of a goal or a
method after 13 settlements, not 6, and both pass the target of 10. The share recycled in the
last ten settlements falls from about a quarter to one twenty-fifth. The draw of a goal is still
one `choice` of the goals that its kind may state and that the map allows, so a hidden faction
can draw any of the 60 and a public one any of the 46 to 59 that are not private.

### Step 4c results (content version 7, why a head lives alone)

Version 7 appends 24 reasons to `society_family.ALONE_REASONS` (from 6 to 30), in English and
Spanish: 21 for anyone and 3 more for a head whose vocation is worship. Each has the youngest age
at which it reads naturally (18 to 60); the reasons that speak of a spouse or of children ask for
34 or more, as the old ones do, and none contradicts the household (the head lives alone in every
case). Nothing of versions 1 to 6 was edited, removed or reordered: the new reasons carry `since=7`
and `visible` filters them before the draw, so `--content 1` to `--content 6` give byte for byte
what they gave before (checked the same way as for version 6, against main). The same mixed run
(3000 settlements, seeds 1 to 3000):

| Topic | Distinct seen | Effective | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |
|---|---:|---:|---:|---:|---:|---:|
| Why a head of family lives alone, version 6 | 6 | 5 | 3 | 98% | 100% | 90% |
| Why a head of family lives alone, version 7 | 31 | 27 | 6 | 47% | 94% | 37% |

A head who lives alone shows in about a third of the settlements, 1.2 times when it does, so a
reader meets a repeated reason after 6 such settlements rather than 3. The count of 31 distinct
texts is above 30 because the English of a reason with a gender mark reads differently for a man
and a woman. The median stays below the target of 10: a pool this small, read this rarely,
would need about 80 reasons to reach it, and the table of section 5 asked for 30.

### Step 5 results (content version 8, the traits and stories of the notable places)

Version 8 appends 997 traits and 871 stories to `places_text.TRAITS` and `STORIES`, in English and
Spanish, over the 18 families of notable places. The six common families (tavern, inn, smith,
healer, temple, shrine) had 12 traits and 12 stories each and now have 53 to 80 traits and 49 to 84
stories; the other twelve had 8 each and now have 45 to 79 traits and 36 to 74 stories. The target
of the table of section 5 was 80 each; the writing stopped short of it where more would have meant
padding, so the families that are least rich (craft, guards, intrigue, stores) stand at 36 to 53.
A text is about the place alone: no word about the settlement, people only by role, nothing that
says how many live in the keeper's household, and no gender mark in the Spanish. Nothing of
versions 1 to 7 was edited, removed or reordered: the new texts carry `since=8` and `visible`
filters them before the draw, so `--content 1` to `--content 7` give byte for byte what they gave
before (checked against main for 4800 settlements as data and 4176 as the full text, in both
languages, with and without the players' view, for each version). The same mixed run (3000
settlements, seeds 1 to 3000):

| Topic | Distinct seen | Effective | Median to a repeat | Within 5 | Within 10 | Recycled in 10 |
|---|---:|---:|---:|---:|---:|---:|
| Traits of the notable places, version 7 | 170 | 131 | 5 | 62% | 99% | 25% |
| Traits of the notable places, version 8 | 1117 | 796 | 10 | 18% | 57% | 5% |
| Stories of the notable places, version 7 | 171 | 131 | 5 | 62% | 98% | 25% |
| Stories of the notable places, version 8 | 1006 | 700 | 9 | 19% | 59% | 6% |

Notable places show in every settlement (two to six of them), so a reader met a repeated trait
after 5 settlements in version 7 and meets one after about 10 in version 8: the median reaches the
target of 10 for the traits and nearly for the stories. The families with fewer than 80 texts
are the pools to grow next, by appending a version 9 block.

### Step 6 results (content version 9, the frames in the order of each settlement)

Until version 8 the person, faction and place paragraphs took their sentence frames by position:
`frames[number % len(frames)]`, with the number of the person, the faction or the place. So the
first person of every settlement opened the same way, the second the same way, and so on, and a
reader who read ten settlements met the same shapes in the same order ten times (the "hidden
repeat" of section 2: the sentences of the people were 21% recycled even with a 3000-option pool of
traits). Version 9 changes the rule and adds frames:

* **The rule.** `content.framed(options, number, key)` is `counted` before version 9 (so versions 1
  to 8 are byte for byte what they were). From version 9 it sorts the options the version may use
  by `sha256("<key>:<position of the option>")` and returns the `number`-th of that order. The key
  is the seed and the name of the settlement plus the name of the slot (`people.opening`,
  `people.trait`, `people.want`, `people.home`, `people.alone`, `people.pred.<role>`,
  `people.order`, `factions.opening`, `factions.goal`, `factions.members.many` and `.one`,
  `factions.strength.<level>`, `factions.order`, `places.opening`, `places.opening.named`,
  `places.where`, `places.stand`, `places.also`). It uses no random stream, so no data of any
  version changes; inside one settlement neighbours still never repeat until the list is used up,
  and two settlements get different orders. A place section never opens with a frame that goes on
  from a previous one ("Then there is...", "Another place worth knowing is..."): the first opening
  is the first of the order that may begin the section (this replaces `FIRST_OPENINGS` in
  version 9). The district paragraphs of `district_lore` are not part of this step.
* **The frames** (English and Spanish, appended with `added(9, ...)`; before, after, per slot):
  openings of a person 5 to 13, trait 4 to 13, want 5 to 14, home (with relatives) 3 to 12, alone 3
  to 10; the sentence about what a person is (`_pred`) 1 to 3 a role and place before, 6 to 11
  after; orders of the person's sentences 3 to 6; faction openings 3 to 12, goals 3 to 13, members
  2 to 9, strengths 4 to 8 or 9 a level, orders 4 to 6; place openings 5 to 13 (both kinds), where
  a place stands 4 to 10, what a district says of its first place 4 to 12 and of the others 3 to
  10. In all about 390 new frames in each language. The target of 20 a slot was not reached: the
  writing stopped where more would have meant padding.

The same mixed run (3000 settlements, seeds 1 to 3000), English text, every sentence masked as in
section 2:

| Section | Sentences each | Distinct, v8 | Distinct, v9 | Median to a repeat, v8 | v9 | Recycled in 10, v8 | v9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| People | 29.6 / 29.2 | 14812 | 35949 | 2 | 2 | 21% | 10% |
| Factions | 13.9 / 14.5 | 3269 | 7191 | 2 | 2 | 34% | 24% |
| Notable places | 10.0 / 10.0 | 2358 | 2721 | 4 | 5 | 13% | 8% |

(The two columns of "sentences each" are version 8 and version 9.) The section shares fall by a
half for the people, by about a third for the factions and the places. The median to a repeat of
the people stays at 2 because a section of 30 sentences repeats some sentence at once; what the
number that matters shows is the share recycled, and the number of distinct sentences, which more
than doubles. The most common first opening over 200 settlements (the first person, the first
faction, the first place) was used by 100%, 100% and 27% of them in version 8 and by 14%, 11% and
13% in version 9 (a test asks for under 25%, `tests/test_frames_more.py`). And `--content 1` to
`--content 8` give byte for byte what they gave before (4800 settlements as data and 4176 as the
full text, in both languages, with and without the players' view, for each version, against main).

### Factions results (content version 10, many more factions)

Until version 9 a settlement had 0 to 1 factions (village) up to 5 to 6 (capital), drawn from 14
kinds, so a reader who read a few cities met the same guilds, merchants and temples again and again,
and almost every district of a map read "moderate". Version 10 changes four things:

* **How many factions.** `society_factions.COUNTS_10`: village 1 to 3, trading post and
  fortification 2 to 4, villa 4 to 6, city 6 to 9, capital 10 to 14. The mean number over 150
  seeds of each type, version 9 against version 10: village 0.5 and 2.0, trading post 1.5 and 3.0,
  fortification 1.5 and 3.1, villa 2.5 and 5.0, city 3.5 and 7.5, capital 5.5 and 12.0. The old
  draws are still made when the version is below 10.
* **Who leads them.** A faction needs a leader who leads no other, and a person may belong to two
  at most. A capital of version 9 had 8 to 13 named people; with 14 factions that is too few, so
  version 10 adds well-known residents with no office, drawn after every other key character
  (`society_notables_10`, 23 callings: a master craftsman, a moneychanger, an old campaigner, a
  street preacher, a physician, an advocate, a carter, a fixer, a minstrel, a trapper, an old beggar,
  a foreign trader, the head of an old family...): village 0 to 2, trading post and fortification 1
  to 3, villa 2 to 4, city 5 to 8, capital 9 to 13. The means: village 5.2 to 6.1 people, trading
  post 6.0 to 7.7, villa 6.5 to 9.3, city 8.2 to 14.5, capital 9.0 to 20.
* **The kinds.** 36 kinds join the 14: 16 first (smugglers, mercenaries, a secret cult, a rival noble
  house, artists, beggars, heretics, healers, gamblers, moneylenders, a charity, reformers, foreign
  residents, hunters, foreign spies, forbidden lore) and 20 more (monster hunters, road wardens,
  carters, bakers and brewers, widows, duellists, a company of players, hosts of pilgrims,
  ratcatchers, gravediggers, alchemists, a street gang, debtors, loyalists of an old dynasty, a
  prophet's followers, relic dealers, wandering knights, midwives, watchmen, public scribes). Each has
  40 to 52 goals (six to fourteen of them private), 40 to 42 methods, 40 to 42 names, and a phrase,
  in English and Spanish: 1634 goals, 1453 methods and 1460 names in all. Five kinds are always
  hidden (smugglers, a cult, heretics, spies, relic dealers) and seven more can be (gamblers, forbidden
  lore, beggars, gravediggers, a street gang, loyalists, a prophet's followers). A rival house is
  drawn only once a noble house is. With 50 kinds, 63% to 66% of the factions of a city or a capital
  are of a new kind, and each of the 36 is drawn somewhere.
* **Wealth.** The text of a district names its wealth only when it is rich or poor. A moderate
  district reads 4 to 12 sentences of its own that say what it does (`district_lore_10`), the
  empty-district description drops the "of modest means", and the list of districts of the report
  prints "name: population" without the character. On maps with dice-rolled districts 34% of the
  districts are moderate (148 of 437 in 200 cities and capitals) and on the three sample profiles
  28 of 32 are; the data keeps the field, so only the words change.

On the same mixed run (600 settlements, seeds 1 to 600, English text, as in section 2):

| Topic | Distinct seen, v9 | v10 | Median to a repeat, v9 | v10 | Within 5, v9 | v10 | Recycled in 10, v9 | v10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sentences of the factions | 2669 | 5007 | 14.6 | 24.7 | 86% | 99% | 24% | 27% |
| Goals of the factions (public ones) | 552 | 1319 | 2.5 | 4.4 | 86% | 99% | 4% | 3% |
| Methods of the factions (game master) | 638 | 1626 | 2.7 | 5.4 | 92% | 100% | 3% | 3% |

(The first two columns of each pair are the distinct sentences seen, then the median settlements read
until a repeat; the columns are as in section 2.) The goals and the methods that a reader meets
are two to three times as many, and the median to a repeat doubles; the share recycled in the last ten
settlements stays small because there are twice as many factions per settlement. And `--content 1` to
`--content 9` give byte for byte what they gave before (1200 settlements as data and 1728 texts as the
full text, in both languages, with and without the players' view, for each version, against the
branch of version 9).

### Step 7 results (content version 11, the professions and the label prose)

Until version 10 a person had one of 137 professions (counted before the people of version 10 joined, by masculine form in 150 seeds of
every settlement type, villages with their census: 27351 people), and most roles had one profession
(the keeper of a smithy was always a smith), while every label of the tables of the village,
trading post and fortification texts had one phrase. Version 11 changes both.

* **Professions.** The weighted pools of `society_work` grow by appending, with `added(11, ...)`:
  52 jobs of the work of a place (4 to 6 a location, each in the location that says so: no coast job
  inland, no ferry job away from a river), 18 of what a village produces (3 to 4 a specialty), 30
  crafts, 12 trades of merchants, 5 of the nobles, 11 of the poor, 8 of the common folk and 9 of the
  young. The roles that had one profession get a list of others in `society_prof_more`: 187 for the
  keepers of 61 kinds of shop, service and place (3 or 4 each), 50 for the heads of worship, 54 for
  the law (18 labels), 85 for the leadership of 33 forms of government, and 5 for the officers of a
  fortification; the old profession stays one of the options. A person's profession is
  `alternative(old, alts, key)`, a stable hash of the settlement (seed and name), the slot and the
  person (`content.stable_pick`, no random stream): the dice of the society are the same, so names,
  ages and families of a seed do not move (a test checks it). Everything is in both genders and both
  languages, and the Spanish feminine forms are checked by a test.
* **The label prose.** Each label of the 26 tables of `prose_en` and `prose_es` (110 English and
  130 Spanish labels; the Spanish fortification features and provisions have no English table) has
  its old phrase and two more that fill the same slot with the same meaning: 220 new English and 260
  new Spanish phrases, in `prose_more.py`, one `Label | English || Español` line each. From version
  11 the phrase is one of the three, by a stable hash of the settlement and the table, so one table
  uses one position in a settlement for every label and in both languages (the Spanish
  fortification names a shop that is also a service once, and a test checks it).

The same mixed run (150 seeds of each of the 6 types, villages with their census, 27351 people), by
masculine form of the profession:

| | Distinct professions, v10 | v11 | Most common, v10 | v11 |
|---|---:|---:|---:|---:|
| People and census | 137 | 502 | farmer, 10.4% | retired, 5.0% |

Versions 1 to 10 give byte for byte what they gave before (4800 settlements as data and 4176 as the
full text, in both languages, with and without the players' view, for each version, against
the branch of version 10).

### Step 8 results (content version 12, the districts and the world and map sentences)

Until version 11 each (flavour, rich) and (flavour, poor) pool of `district_lore.BODIES` had 3
sentences, each pool of moderate districts of version 10 had 6 (8 for residential, 12 for mixed),
and every sentence of `world_lore`, `map_lore` and `world_sheet_lore` had one wording (`map_lore`
rotated the walls and the "besides" a little by the seed). Version 12 changes both.

* **Districts.** 20 rich and poor pools grow from 3 to 12 sentences (+180, in both languages) and
  the 9 moderate pools of `district_lore_10` that were not yet 12 grow to 12 (+52: 8 pools of 6 and
  residential of 8); mixed already had 12. They are in `district_lore_12.py`, one
  `English || Español` line each, appended with `added(12, ...)`. A moderate sentence never names
  wealth or means; a rich or poor one says it in other words; nothing a map could deny (no river,
  harbour, walls, market or temple, unless the flavour is that one). The Moderate pools of the first
  release are not read from version 10 and were not grown. The counting that picks the sentence of a
  district is unchanged, but from version 12 it starts at a position given by a stable hash of the
  names of the districts of the settlement and the pool: until then the first district of a kind
  always read the first sentence of its pool, so a new sentence would only have shown from the
  fourth district of one kind.
* **The world and the map.** 60 sentence slots (19 of `world_lore`, 36 of `map_lore`, 5 of
  `world_sheet_lore`) have their old wording and two more, 120 new wordings in each language, in
  `world_more.py`. The slots are whole sentences, fragments that the code joins ("It lies in X, and
  the country around it is Y") and the 24 phrases of the levels of a count of buildings. The wording
  is a stable hash of the settlement (or of the burg of its world) and of the slot, so a settlement
  keeps one position for a slot and both languages stay aligned. Skipped because they are data and
  not a sentence: names, numbers and lists, the heraldry tables, headings and labels,
  `BUILDING_NAMES`, the words of `name_meaning` (it builds phrases from a table of words, not a
  sentence) and `world_lore.faction_kind`.

A run of 300 cities and 300 capitals with rolled districts (1347 district paragraphs, numbers
masked) shows 321 distinct paragraphs in version 11 and 1038 in version 12.

Versions 1 to 11 give byte for byte what they gave before: 4800 settlements as data and 4176 as the
full text, in both languages, with and without the players' view, for each version, and 864
settlements with a world (9 world profiles, 4 types, 24 seeds, as the full text in both languages,
for each version), against the branch of version 11.

### Step 9 results (content version 13, the ties between towns)

Until version 12 each of the 17 kinds of tie of `world_ties_text.WORDINGS` had 3 wordings, the 11
kinds that can have a secret had 1 to 3 secrets (21 in all) and each of the three moods that colour
a tie had 3 colours. Version 13 appends, in `world_ties_text_13.py`, with `added(13, ...)`:

* 12 wordings to every kind (15 each, 255 in all), told from both sides with the same marks and
  helpers (`same`, `sides`, `one_way`) as the old ones, with the agreement marks `{m|f}`, `[m|f]`
  and `(m|f)` wherever a word depends on the gender of a person. The ties of factions (trade,
  feud, smuggling) say nothing that agrees with a faction.
* 5 to 8 secrets to each of the 11 kinds with a secret chance (8 to 11 each, 102 in all). The
  secrets are for the game master: a twist, not a cruelty.
* 10 colours to each mood (13 each).

Nothing promises a travel time and nothing is said that a map could deny (no river, sea, road
kind or mountain unless the old wordings of the kind already do). The draws are the same ones as
before, from the stream of the pair of towns: `world_ties._usable` reads each list through
`visible`, so a world of version 12 or below draws from lists of the same length as before and
gives the same ties, byte for byte.

The 637 burgs of the sample world (`count_lore_variants.py --profiles`, 3.7 ties a burg):

| Ties | Version 12 | Version 13 |
|---|---:|---:|
| Distinct tie texts (names masked) | 84 | 334 |
| Median burgs to a repeat | 3 | 5 |
| Repeats within 5 burgs | 96% | 52% |
| Repeats within 10 burgs | 100% | 92% |
| Recycled from the previous 10 burgs | 49% | 14% |
| Distinct secrets of the ties | 20 | 83 |
| Secrets: median to a repeat | 4 | 7 |
| Secrets: recycled from the previous 10 burgs | 63% | 23% |

The kind of a tie (17 kinds) repeats as before: the number of kinds did not change.

Versions 12 and 1 give byte for byte what they gave before: the 637 burgs of the sample world as a
whole-world run (JSON in English and Markdown in Spanish, every page and the index), 4800
settlements as data and 4176 as the full text in both languages with and without the players'
view, against the branch of version 12. The versions in between were not run again: the change
is one list read through `visible`.

### Step 10 results (content version 14, given names and surnames)

Until version 13 the pools of `society_names` held 131 feminine and 127 masculine given names and
200 surnames. A name is a plain string and cannot carry `added(...)`, so version 14 adds three
tuples of its own, in the same module: `FEMININE_14` (171), `MASCULINE_14` (171) and `SURNAMES_14`
(400). That makes 302 feminine and 298 masculine given names (600 together) and 600 surnames.
`pool_for(old, new, version)` gives the pool a version sees: the old tuple itself below 14, and the
old tuple followed by the new one from 14. `society_family.NamePool._pick` draws from it, with
the same stream and the same rule (a name does not repeat in a settlement while some remain), so
a settlement of version 13 or below draws from lists of the same length and order as before and
gets the same names, byte for byte.

The new names follow the rules of the old ones (`society_names`): invented, short, easy to say in
English and Spanish, no `w`, `th`, `sh`, `ph`, `gh`, `ck` or `kn`, no accent, nothing of `REJECTED`
inside, not a known character, famous person or word. A new name is also at least two letters away
from every other given name and surname, old or new, and no name stands in two pools; a test
(`tests/test_names_14.py`) checks all of it, and that the first letters and the endings are spread.
The feminine names end in a vowel (`a`, `e`) and the masculine ones never in `a`, as the old ones do.

The 3000 settlements of the mixed run (`count_lore_variants.py`, the topics of section 2), in
English; the people of a settlement are the families and the key characters:

| Names | Version 13 | Version 14 |
|---|---:|---:|
| Given names: distinct seen | 258 | 600 |
| Given names: median settlements to a repeat | 3 | 4 |
| Given names: repeats within 5 settlements | 98% | 82% |
| Given names: repeats within 10 settlements | 100% | 100% |
| Given names: recycled from the previous 10 settlements | 35% | 16% |
| Surnames: distinct seen | 200 | 600 |
| Surnames: median settlements to a repeat | 3 | 4 |
| Surnames: repeats within 5 settlements | 96% | 73% |
| Surnames: repeats within 10 settlements | 100% | 100% |
| Surnames: recycled from the previous 10 settlements | 38% | 14% |

A settlement shows 10.8 given names and 9.3 surnames, so a reader still meets a repeated name
within ten settlements; what changed is how many of the names of a settlement are ones the reader
saw lately (about half as many). Going on would need thousands of names, which the invented style
does not give without becoming noise. The pool tables of the script list the version 1 tuples only.

Versions 13 and 1 give byte for byte what they gave before: 4800 settlements as data and 4176
as the full text in both languages with and without the players' view, and the 637 burgs of the
sample world as a whole-world run, against the branch of version 13. The versions in between were
not run again: the change is one list read through `pool_for`.

## What was not measured

* The Spanish text. It is built from the same choices, so the repetition is the same by
  construction; only the number of distinct options is counted in both languages.
* The census (villages, optional), `--coherent` mode, and the heraldry, the meaning of the
  name and the marker notes of an Azgaar sheet. The sheet is not part of the lore text that was read.
* How much a real reader minds. The prominence is my judgement, and the score is only an order.
* Readers who see the settlements in another order than seed order (or the burg order of the
  profiles), or who read the web page rather than the text.
* The truths of the rumours are not counted on their own: each is tied to its rumour variant, so
  it repeats exactly as often.
* The ties were measured only on the profiles, where the masking replaces every capitalised word
  of a tie, so two wordings that differ only in a capitalised word count as one.
* The seed experiments use 150 seeds for each type; the size of a change is an estimate, with
  the order of magnitude sure and the exact percentage not.

### Faction agreement (content version 15)

Until version 14 every Spanish text said a faction as masculine singular, so "Las Lanzas Libres
aún debe a La Puerta Roja" and "La Cofradía del Norte quiere ... sin ser vistos" could appear.
Version 15 reads the gender and number of the faction from its Spanish name and corrects the
texts that depend on them, without changing a single draw: the English text, the structure and
the version 14 text are the same, and only the Spanish words move. The audit read every Spanish
option that names a faction or is said about one and corrected 449: 202 reasons of the relations
(of 400 that involve a faction), 184 rumours, truths and stakes of hooks and 5 frames, 22 ties
between towns, 12 goals, 17 methods and 7 openings of the faction paragraph. The strength and goal
sentences of the paragraph, which followed the kind ("un gremio ... ella") until version 16, and
the English text are left as they are in version 15. A text that is correct for every faction has no mark. The marks are explained in
`docs/python-lore.md`; the table is `agreement_texts_15.py`, and a test checks that each key is an
existing option that differs from its marked text only by the marks.

Version 16 does the rest. In the faction paragraph the sentences after the opening kept the gender
and number of the kind ("Los Enemigos de los Bigotes ... No oculta que quiere ...", "Las Tutoras de
los Herederos ... Es fácil no reparar en él"), and the line of a hidden faction in the lines of the
game master kept "oculta" and "dirigida" ("Los Hermanos de la Mano Vacía (oculta: ...), dirigida
por ..."). The rule from version 16 is that every sentence of the paragraph and of its master lines
whose subject or referent is the faction agrees with the name; a sentence whose subject is the
kind ("una liga de cazarratas") keeps the kind's agreement within that phrase. The audit read 200
or more paragraphs of each grammar (`ms`, `fs`, `mp`, `fp`) and corrected 44 texts: 31 strengths,
9 goal sentences ("Quiere", "Pretende", "No oculta que quiere", ...) and 4 members sentences
("Cuenta con ...", "Puede contar con ..."), in `agreement_texts_16.py` keyed by the text that
version 15 gives. Where a sentence reads well either way it has no mark. The checker of
`tests/test_faction_agreement_16.py` reads the whole rendered paragraph and master lines of
generated settlements, with every option of the strength, the goal and the members for each
grammar, and finds no verb, pronoun or participle that disagrees with the name.

### Rumours of the newer kinds of faction (content version 17)

Content version 10 added 36 kinds of faction, but the rumours about factions (`hook_society_factions`
and `hook_society_fac_4`) were written for the 14 first kinds: a faction of a newer kind was found by
no template of its own kind, and only the general rumours (a faction and the ruler, a faction and
the place that a member keeps) could name it. Version 17 adds 244 rumours of their own kind in the
format of version 4 (rumour, rumour in Spanish, stake, stake in Spanish): 186 for a public faction
(6 for each of the 31 kinds that can be public) and 58 for a hidden one (6 for each of the 5 kinds that
are always hidden and 4 for each of the 7 that may be either), built into 86 templates with the
topics of the kinds that touch a field of the settlement. Each is a hook a game master can run: a
concrete sign, the truth behind it and a way in. The Spanish agrees with the name of the faction
through the marks of `faction_agreement`.

### Festivals and customs (content version 18)

Until version 17 a settlement had no festival, feast day or custom of its own. Version 18 adds a section
that every settlement has: 2 to 4 yearly festivals and 1 to 3 local customs. The pools are written one
kind a line, so each can be read and checked (`festival_kinds.py` has the format):

| Pool | Size | What a kind holds |
|---|---:|---|
| Festivals (`festival_kinds_a` to `_d`) | 97 | key, seasons, conditions, who may lead it, English and Spanish name, text (2 or 3 sentences), hook (public or for the game master) |
| Customs (`custom_kinds_a` to `_c`) | 149 | key, conditions, English and Spanish text (a greeting, a taboo, a way to settle a quarrel, a superstition about a place) |
| Patrons (`festivals.PATRONS`) | 49 | the name of a patron that a festival may bear (the deity of the world when it is a holy day and the world has one) |
| Who leads it (`festivals.LEAD_*`) | 6 + 6 + 4 | a person, a public faction, or the ruler of the settlement |

The 97 festivals cover the turning year (lanterns, swallows, embers, the last sheaf, the long vigil,
open doors, names of the dead, masks), the land and the water (boats, tides, floods, reeds, woods,
flocks, snow, caravans, the stars, the dark of an underground place, crossroads), what a place lives
from (the plough, the shearing, the ore, the patron of a guild, true measures, a muster, the dead of a
war, petitions, a disputation) and the factions that exist in it (healers, midwives, scribes,
alchemists, ratcatchers, the poor, debtors, gamblers, foreigners, loyalists, carters, duellists...).
Conditions are written with tokens (`coast`, `mine`, `fort`, `fac:guild`, `role:worship`,
`place:library`...), so there is no snow festival in a desert, no fishing custom inland and no
festival of a guild in a place without one. A hamlet and a fort keep two festivals, a capital four.
Every text is original, in English and in Spanish; the Spanish agrees with the gender and number of
the name of the festival and with the faction that leads it or that a custom names.

### Local legends (content version 19)

Until version 18 a notable place had a trait and a story of its own but no legend. Version 19 gives each
one a legend built from six independent pieces (see [LOCAL_LEGENDS.md](LOCAL_LEGENDS.md) for the design):

| Table | Size | What a piece holds |
|---|---:|---|
| Origins (`legend_pieces_a`) | 56 | what happened: a theft, a miracle, a betrayal, a flood, a plague, a pact, a founding, a curse... |
| Actors (`legend_pieces_a`) | 33 | who did it: an ancestor of a named person, a public or a hidden faction, the deity, a stranger, a creature of the biome |
| Objects (`legend_pieces_b`) | 60 | what remains: a bell, a well, a sword, an anvil, a grave, a mirror, a key... |
| Outcomes (`legend_pieces_b`) | 30 | how it ended |
| Sayings (`legend_pieces_c`) | 45 | what people say now: a superstition, a custom, a warning, a proverb, a song |
| Truths (`legend_pieces_c`) | 35 | what is really so, for the game master: a fraud, half true, still going on, a hook |

These multiply into 5,239,080,000 skeletons (the product of the sizes), of which about 2 % fit a given
place, so two legends rarely meet; the design asked for at least 2.7 billion. Every text is original, in
English and in Spanish, and the Spanish agrees with the gender and number of the actor and of the place.

## Spanish articles

A name may start with its article ("El Club", "Las Máscaras", "El Paso"). Two rules apply after
"de" and "a":

* A **town's** name (the settlement and the burgs of its world) keeps its article capital and is
  not contracted, as the RAE says for toponyms: "de El Paso", "a Las Peñas", "en La Hondonada".
  Use `i18n.town_es`.
* Every **other** name (factions, temples, taverns, districts, festivals, places in a town)
  contracts and lowers it: "del Club", "a las Máscaras". Use `i18n.with_article_es`.

`i18n.contract_es` applies the second rule to hand-written sentences. It cannot tell a town from a
faction by the text, so code that builds Spanish text which may hold a town name runs inside
`i18n.using_towns` (or `world_info.using_towns_of` for a finished settlement).
