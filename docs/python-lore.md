# Python: enclave settlements and city lore

The `python/` project (package `fantasy_lore`) holds two related tools. Both use
the data files in `data/`; the dice tables are Open Game Content (`LICENSE-OGL.txt`).

| Tool | Module | Input | Output |
|---|---|---|---|
| Settlement generator | `fantasy_lore.enclave` (`EnclaveGenerator`) | dice tables in `fantasy_lore/tables.py` | procedural settlements (JSON / text) |
| Place library | `fantasy_lore.lore_library` | `enclave_lore.json` (shipped in the package) | place queries (`fantasy-lore lore ...`) |

## Setup

```bash
cd python
pip install -e ".[dev]"
pytest
```

Requires Python 3.10+; there are no runtime dependencies. Installing registers the
`fantasy-lore` command (`python -m fantasy_lore` is equivalent).

### Data directory

The place library reads `enclave_lore/enclave_lore.json`. Without a data directory it uses the
copy shipped inside the package (`fantasy_lore/data/enclave_lore.json`, which is also
`data/enclave_lore/enclave_lore.json` of the repository: a test checks they are the same bytes).
The directory is resolved by `fantasy_lore/paths.py` (`data_dir()`, `lore_json()`,
`lore_output_dir()`) in this order:

1. the `--data-dir PATH` option of the CLI (or the argument of the path functions),
2. the `FANTASY_LORE_DATA_DIR` environment variable,
3. the copy of `enclave_lore.json` packaged with the library (the default for `lore_json()`
   when neither of the above is given).

With a data directory, `lore_json()` is `<data dir>/enclave_lore/enclave_lore.json`, e.g.
`fantasy-lore --data-dir ~/lore-data lore stats` or `export FANTASY_LORE_DATA_DIR=~/lore-data`.

Settlement generation needs no data files.

## Bilingual lore (English and Spanish)

All the lore is written in English and in Spanish at the same time. A settlement is
generated once (one sequence of dice rolls) and its narrative is built twice from the finished
fields, so both languages tell exactly the same facts; neither draws any dice. The same
holds for the places of the library, whose English and Spanish texts come from one template choice.
Spanish follows the vocabulary of the source book: *puesto comercial*,
*pueblo*, *villa*, *ciudad*, *capital*, *fortificación*, *afluencia de visitantes*, *fuerzas
del orden*, *lugar de culto*...

- **Command line**: `generate` and the lore commands (`lore list | search | show |
  stats`) take `--lang en|es|both` (`-l`), default `both`. For `summary`, `full` and `lore`,
  `both` prints the English version first and the Spanish one after it, each under a heading
  (`==== ENGLISH ====`, `==== ESPAÑOL ====`). `--format json` always carries both languages and
  ignores `--lang`. The interactive menu shows and exports both.
- **Encoding**: the CLI writes UTF-8 to the console, to pipes and to `-o FILE`, whatever the
  Windows code page (`fantasy_lore.cli.run` reconfigures `stdout` and `stderr`).
- **Names**: a settlement's name is a proper name, the same in both languages (see
  "Proper names" below); only the heading that states the type changes (`Village: Cindercot` /
  `Pueblo: Cindercot`). A name given with `--name` or by a profile is never changed.
- **Library**: `settlement.lore` is a `LocalizedText(en, es)`; `.get(Language.ES)` picks one.
  `settlement_summary` / `settlement_full(settlement, language=Language.EN)` produce the whole
  report in either language, and `export_to_text(settlement, language=None)` returns one
  language, or both under their headings when `language` is `None`.
- **JSON**: `"lore"` is an object `{"en": "...", "es": "..."}`. Every other field stays
  canonical English data (labels such as `"Coast"` or `"Very High"` are identifiers that code
  compares, not text to read); the Spanish version of those values appears only in the
  reports and in the Spanish lore. The place JSON (`enclave_lore.json`) has `{"en", "es"}`
  objects for `name`, `description` and `lore`, and `{"en": [...], "es": [...]}` for
  `characteristics`.
  **Breaking change:** `lore` used to be a single string and is now this `{"en", "es"}` object,
  in settlements and in places. `lore list --json` does not include the lore of the places
  (name, type, description, enclave type and characteristics only); use `lore show` or the
  `enclave_lore.json` file for the text.

### The content version

The lore grows over time, and a new option in a pool changes what an old seed gives. So every
settlement records the **content version** it was made with, and a seed and its version always give
the same settlement, byte for byte, however many options later versions add.

- **Version 1** is exactly the lore of the first release. `CONTENT_VERSION` (in
  `fantasy_lore/content.py`, also `fantasy_lore.CONTENT_VERSION`) is the latest version and is `19`
  today. **Version 2** adds many traits, wants and secrets for the people (and for each role: ruler,
  guard, priest, trader, healer, soldier): 446 traits, 332 wants and 350 secrets in the general lists,
  and 25 to 31 more of each in every role list. They live in `society_traits_2.py`,
  `society_wants_2.py` and `society_secrets_2.py`, one `English || Spanish` pair a line.
  **Version 3** adds the same kind of options again (847 traits, 676 wants and 650 secrets to the
  general lists, 1293, 1008 and 1000 in all, and 30 or 31 more of each in every role list), in
  `society_traits_3.py`, `society_wants_3.py` and `society_secrets_3.py`.
  **Version 4** grows the general rumours (the catalogue `hooks.CATALOG`: the hooks about the
  place, the people, the world, the landmarks and districts, the notable places and the neighbours):
  from 104 templates and 127 variants to 160 templates and 817, each variant with its truth for the
  game master, in `hook_more_general.py`, `hook_more_people.py`, `hook_more_world.py`,
  `hook_more_places.py`, `hook_more_notable.py` and `hook_more_diplomacy.py` (one variant a line,
  see `hook_growth.py`). Versions 1, 2 and 3 give byte for byte what they gave before.
  Version 4 also adds rumours about the people, factions and
  relations (396 variants and 78 templates, 508 variants in 134 templates in all), in
  `hook_society_rel_4.py`, `hook_society_roles_4.py`, `hook_society_fac_4.py` and
  `hook_society_hid_4.py`, one `rumour EN || rumour ES || truth EN || truth ES` line a variant.
  **Version 5** adds 32 relation reasons to each of the 18 lists of `relation_reasons.REASONS` (a
  kind of bond and its two ends, 8 in version 1, 40 now): 576 in all, in English and Spanish. They
  live in `relation_reasons_5.py`, one `English || Spanish` line a reason under a `[kind pair]`
  header, and `relation_reasons` appends them with `added_pairs(5, ...)` after the reasons of
  version 1, so no index of versions 1 to 4 moves.
  **Version 6** adds 50 goals and 50 methods to each of the 14 kinds of faction (`faction_goals.GOALS`
  and `METHODS`, 10 each in versions 1 to 5, 60 now): 700 goals and 700 methods in all, in English
  and Spanish. They live in `faction_goals_6.py`, two blocks of text with a `[kind]` header and
  one line an option: `theme | English || Spanish` for a goal (`!theme` for one that a faction
  would not say in public, which only a hidden faction has) and `English || Spanish` for a method.
  `faction_goals` appends them with `added(6, ...)` after the version-1 ones, so no index of
  versions 1 to 5 moves, and adds the indexes of the private goals to `PRIVATE`.
  **Version 7** adds 24 reasons why a head of household lives alone (`society_family.ALONE_REASONS`,
  6 in versions 1 to 6, 30 now), each with the youngest age at which it fits, appended with
  `added(7, ...)`.
  **Version 8** adds 997 traits and 871 stories to the notable places (`places_text.TRAITS` and
  `STORIES`, 18 families), one line an option, `English || Spanish`, in `places_text_8`, appended
  with `added_pairs(8, ...)` after the version-1 lists; each family now has 45 to 80 traits and 36
  to 84 stories.
  **Version 9** changes how the frames of the people, the faction and the place paragraphs are
  chosen and adds many of them. Until version 8 a frame came from its position in the list
  (`frames[number % len]`), so the first person of every settlement opened the same way, the second
  the same way, and so on. From version 9 on `content.framed(options, number, key)` walks the
  options in an order that depends on the settlement (its seed and its name, `settlement_key`) and
  on the slot (`people.opening`, `factions.goal`, `places.where`...): a stable hash of the key and
  of the position of each option, never Python's `hash()` and no random stream, so no data of any
  version changes and versions 1 to 8 give the same text as before. Inside one settlement
  neighbours still never repeat until the list is used up. Each slot grows to 8 to 20 frames,
  appended with `added(9, ...)` (the openings, trait, want, home and alone sentences of the
  people, the sentences about what a person is in `society_lore._pred`, the openings, goals,
  members and strengths of the factions, the openings of the places, where a place stands and what
  a district says of its places, and the orders of the sentences).
  **Version 10** gives a settlement many more factions and many more kinds of them. The number
  of factions per type roughly doubles (`society_factions.COUNTS_10`: village 1 to 3, trading post
  and fortification 2 to 4, villa 4 to 6, city 6 to 9, capital 10 to 14), and 36 kinds join the
  fourteen of the first versions (`faction_goals.NEW_KINDS`: smugglers, mercenaries, a secret
  cult, a rival noble house, artists, beggars, heretics, healers, gamblers, moneylenders, a
  charity, reformers, a council of foreign residents, hunters, foreign spies, forbidden lore,
  monster hunters, road wardens, carters, bakers and brewers, widows, duellists, a company of
  players, hosts of pilgrims, ratcatchers, gravediggers, alchemists, a street gang, debtors, loyalists
  of an old dynasty, a prophet's followers, relic dealers, wandering knights, midwives, watchmen and
  public scribes). Each kind has 40 or more goals and methods and 40 or more names in both
  languages (`faction_texts_10.py`, read by `faction_goals_10.py`), a phrase, and its rules in
  `society_factions_10.py`: where it can appear (`eligible`, from labels and the type, never a
  description, and nothing the map could deny), who can lead it (`fit`, from the role, the family of
  the place a person keeps and their calling), a weight, and whether it is public or hidden (four
  kinds are always hidden). A faction needs a leader who leads no other, so the larger settlements
  have more named people from version 10: well-known residents with no office
  (`society_notables_10.py`, drawn after every other key character: village 0 to 2, trading
  post and fortification 1 to 3, villa 2 to 4, city 5 to 8, capital 9 to 13). A rival house is drawn only
  once a noble house is. The text also stops naming a moderate wealth: a district paragraph says
  nothing of its means unless it is rich or poor (sentences of `district_lore_10`, drawn only for
  moderate districts), and the list of districts of the report leaves it out; the data keeps the
  field. The draws of versions 1 to 9 are exactly as before.
  **Version 11** adds professions and more phrases for the labels of the generators' tables. The professions: the weighted
  pools of the work of a village (`society_work.BY_LOCATION`, the work of each specialty, the
  crafts, the trades of the merchants, the poor, the nobles and the common folk) get new jobs
  appended with `added(11, ...)`, each in the location it belongs to (no coast job inland), and
  the roles that had one profession (the keeper of a smithy, the head of worship, the captain of
  the guard, the ruler of a form of government) get a list of others in `society_prof_more.py`
  (the keeper of a smithy may now be a farrier, a nailsmith or a toolsmith). Which one a person
  has is `society_prof_more.alternative`, a stable hash of the settlement, the slot and the
  person (`content.stable_pick`, no random stream), the old profession being one of the options;
  a version below 11 sees no alternative. The label prose: every label of the 26 tables of
  `prose_en` / `prose_es` (the village, trading post and fortification texts) has its old phrase
  and two more in `prose_more.py` (one `Label | English || Español` line each); the phrase is the
  old one before version 11, and from then on one of the three, by a stable hash of the settlement
  and the table (`prose_more.phrase`), so every label of a table uses the same position in both
  languages and a Spanish shop that is also a service is still named once.
  **Version 12** adds sentences for the districts and more wordings for the sentences of the world
  and of the map. Every rich and every poor pool of `district_lore.BODIES` grows from 3 to 12
  sentences and every pool of moderate districts of version 10 to 12, appended with `added(12, ...)`
  from `district_lore_12.py` (one `English || Español` line each; a moderate sentence never names
  wealth, a rich or poor one says it in other words), read through the same counting as before, so a
  version below 12 sees the old lists. The sentences of `world_lore`, `map_lore` and
  `world_sheet_lore` (60 slots: the state, the land, the people, the relations, the nearby places,
  the faith of a place of worship, the walls, the "it has A but no B" clauses, the phrases of the
  levels of a count of buildings, the coat of arms, the meaning of the name, the markers and the
  battles) have their old wording and two more in `world_more.py`, one block `[module:slot:n]` a
  slot; the wording is `world_more.say`, a stable hash of the settlement (or of the burg of its
  world) and of the slot, the same position in both languages, and the old wording before version
  12. Skipped because they are data and not a sentence: names, numbers and lists, the heraldry
  tables, headings and labels, `BUILDING_NAMES`, the words of `name_meaning` and
  `world_lore.faction_kind`.
  **Version 13** adds wordings to the ties between neighbouring towns of a world run
  (`world_ties_text`): every one of the 17 kinds goes from 3 to 15 wordings, the 11 kinds that can
  have a secret have 8 to 11 and each of the three moods has 13 colours. The new options are in
  `world_ties_text_13.py` (the helpers `same`, `sides` and `one_way` and the same marks as the old
  ones), appended with `added(13, ...)` at the end of `world_ties_text`, and `world_ties._usable`
  reads every list through `visible`, so a world of an older version draws from the same lists, in
  the same stream of the pair of towns, and gives the same ties.
  **Version 14** adds given names and surnames (`society_names`): 171 feminine and 171 masculine
  given names (302 and 298 in all, 600 together) and 400 surnames (600 in all). A name is a plain
  string and cannot carry `added(...)`, so the new ones are three tuples of their own,
  `FEMININE_14`, `MASCULINE_14` and `SURNAMES_14`, and `pool_for(old, new, version)` gives the pool
  a version sees: the old tuple itself below 14 (so every draw of version 13 and below is the one
  it always was) and the old tuple followed by the new one from 14. `NamePool._pick` in
  `society_family` draws from that pool, with the same stream and the same rule that a name is
  not repeated while some remain. A new name follows the rules of the old ones and is at least two
  letters away from every other given name and surname, old or new (`tests/test_names_14.py`).
  **Version 15** makes the Spanish agree with the faction names that are feminine or plural
  (`faction_agreement`). The gender and number of a faction are read from its Spanish name
  (`grammar(name)`: `ms`, `fs`, `mp` or `fp`, from El, La, Los or Las, with the exceptions of
  `Doble o Nada`, `Cascos y ...`, `Tam y los Suyos` and the feminine nouns that take `El`), so no
  model or JSON field changes. A corrected text is an old option with marks: `<slot:a|b>` gives
  the singular or the plural, `<slot:m|f|mp|fp>` the four forms, `<a+b:m|f>` two factions
  together and `<slot=k:...>` an old text that used form k. `agreement_texts_15` holds the 449
  texts (202 reasons, 184 rumours and truths and 5 frames of hooks, 22 ties, 12 goals, 17 methods
  and 7 openings); `AGREEMENT_15` maps the old text to the marked one, and `said(text, grammars)`
  looks it up only when the content is 15 or more and then fills the marks. The renderers of
  `relation_render`, `hook_society`, `society_factions`, `world_ties` and `faction_lore` call it;
  the lines of the game master read the version of the settlement, not the one in use. English and
  versions 1 to 14 are untouched, and no draw moves.
  **Version 16** finishes the agreement in the faction paragraph and the lines of the game master:
  every sentence whose subject or referent is the faction agrees with its name, not with its kind.
  `AGREEMENT_16` (`agreement_texts_16`, 44 texts: 31 strengths, 9 goal sentences and 4 members
  sentences) maps the text that version 15 gives to a text with the same marks (a text corrected
  in 15 can be corrected again), read only when the content is 16 or more; the strengths lose their
  `{él|ella}` marks of the kind and read the name instead ("Tienen su peso en el lugar", "No
  ocultan que quieren ...", "Es fácil no reparar en ellas"). The line of a hidden faction in the
  lines of the game master says `(ocultos: ...), dirigidos por ...` for the four grammars. The
  paragraph and the lines read the version of their settlement (`using_content(s.content)`), never
  the one in use when they are written. English, versions 1 to 15 and every draw are untouched.
  **Version 17** gives the 36 kinds of faction that version 10 added rumours of their own kind.
  Until version 16 the rumour catalogue had texts for the 14 first kinds only, and a faction of a
  newer kind (`society_factions_10`) could be named only by the general rumours (a faction and the
  ruler, a faction and the place a member keeps). `hook_society_new` (five files,
  `hook_society_new_a` to `_e`) holds 186 rumours for a public faction (6 for each of the 31 kinds
  that can be public) and 58 for a hidden one (6 for each of the 5 kinds that are always hidden and
  4 for each of the 7 that may be either), in the format of `hook_society_fac_4`; the catalogue
  builds them into templates of version 17 of at most three texts each, after every older template.
  The Spanish texts carry `faction_agreement` marks directly (a text of version 17 is not in the
  tables of 15 and 16, so they read it as written) and agree with the name of the faction. No
  older option, draw or text moves.
  **Version 18** adds a section to the lore: festivals and customs. Until version 17 a settlement had
  no festival of its own (a few rumours mentioned a feast in passing). From version 18 every one
  keeps 2 to 4 yearly festivals and 1 to 3 local customs (`festivals.py`). The catalogue is text,
  one kind a line (`festival_kinds.py` says the format): 97 festivals (`festival_kinds_a` to `_d`),
  149 customs (`custom_kinds_a` to `_c`), 49 patrons and 16 sentences that say who leads a festival.
  A kind lists the seasons it may fall in and the conditions that fit it: terrain and climate
  (from the location, or from the biome and the water of an Azgaar world), what the place lives
  from (the specialty), its type, its faith (a place of worship, a sacred grove, the deity of the
  world), its government, a public faction of a kind, a person with a role, a notable place of a
  family. The choice is made after the society and the rumours are final, on the stream
  `derived_rng(seed, "festivals")`: a hamlet and a fort get 2 festivals, a village or a trading
  post 2 or 3, a villa 3, a city 3 or 4 and a capital 4; the kinds that fit are drawn by weight
  (a kind with a condition weighs three times a universal one), never two of one theme, with
  distinct seasons when the kinds allow it. Who leads a festival is a public faction of a kind
  that the festival names, or the person who has the role (the ruler, the priest, the sergeant...),
  never a hidden faction. Names are built from parts (the town, a patron, the world's deity); the
  Spanish name carries its gender and number, which the leader sentence and the faction marks read
  (`faction_agreement`, slot `n` for the festival, `f` for the faction). A world's calendar is
  not among the data the lore reads, so a festival has a season, never a month. Each festival may
  carry a hook, a thing that may go wrong this year: one that only says what people worry about
  is public, and one that reveals a secret is written in the game master's part ("FESTIVAL
  HOOKS") and in the JSON of no players' copy. The section is in the lore, in the report (so in the
  text, Markdown, HTML and the settlement note of Obsidian and Foundry) and in the JSON as
  `festivals` and `customs`, which versions 1 to 17 never have. No older option, draw or text moves.
  **Version 19** adds a local legend to every notable place (`legends.py`; the design, the formula
  and the guarantee of low repetition are in [LOCAL_LEGENDS.md](LOCAL_LEGENDS.md)). A legend is a
  skeleton of six independent pieces (origin, actor, object, outcome, saying, truth), each a line of
  `legend_pieces_a` to `_c` with its conditions (the kind of place, the terrain, the faith, the
  factions, a deity, and in an Azgaar world the wars of the burg); the first batch has 30 origins,
  20 actors, 27 objects, 18 outcomes, 22 sayings and 13 truths, 83 million skeletons. The skeleton
  of a legend is a pure function of the key of its world and of its slot (the burg and the index of
  the place), through a seeded bijection (`legend_space`): no two legends of a world share a
  skeleton, except the wandering ones (at most 3 % of the burgs of a whole-world run, which say
  where else the story is told). No random stream is used and no older draw moves. The legends are
  in the report (a section, and the truths in the game master's part), in the JSON as `legends`
  (which versions 1 to 18 never have) and in the notes of the places of the Obsidian and Foundry
  exports; they are not part of the narrative lore, because a whole-world run may make a legend a
  wandering one after the lore is written.
- **Where it shows.** `"content": 1` in the JSON, right after `"seed"`; a `Content: 1` row next to
  the seed in the full report, the Markdown and the HTML (`Contenido: 1` in Spanish), so the web
  page shows it too.
- **Asking for a version.** The default is the latest.

  ```bash
  fantasy-lore generate --type city --seed 42 --content 1
  fantasy-lore world DIR --output OUT --content 1
  ```

  ```python
  EnclaveGenerator().generate_settlement(SettlementType.CITY, seed=42, content=1)
  EnclaveGenerator().generate_multiple(5, seed=42, content=1)
  run_world(folder, out, content=1)
  ```

  A version below 1 or above the latest is an error (`ContentVersionError`, a `ValueError`; the
  command line stops with `argument --content: content version 15 does not exist: choose a number
  from 1 to 15`). The same version applies to every burg and every tie of a world run.
- **Not in the city profile.** The version is the choice of the reader, not a fact about the map,
  so a profile (`city-profile.schema.json`) never carries it and the same profile gives the
  settlement of whichever version is asked for.

### Growing the lore (for contributors)

Every pool the lore draws from can hold options of a later version: the dice tables of
`tables.py` (a row), the lists of shops, services, worship places, landmarks, the people (traits,
wants, secrets, professions, names), families, factions (names, goals, methods), relation reasons,
rumours (templates and their variants), notable places (names, traits, stories), districts, names
of settlements, the wordings of ties, and the counted sentence frames of the people, the factions,
the places and the districts. The rule is **append only**:

1. **Append.** Never remove, reorder or edit an option of a released version: the options of version
   1 stay where they are, word for word, because the text of an old seed depends on them. To
   improve one, add the better option in a new version.
2. **State the version.** Wrap each new option in `added(version, option)` (from
   `fantasy_lore.content`; `added_pairs(version, block)` does it for a block of `English || Spanish`
   lines, as the data modules of versions 2 and 3 do); an option with no mark is version 1. Then raise `CONTENT_VERSION` to
   that number once, in the same change.
3. **Keep the order of versions.** Options of a later version go after all options of an earlier
   one, so what a version sees is always a prefix of the pool (a test checks it for every pool).
4. **Both languages together.** A counted frame has an English and a Spanish list (`OPENINGS_EN`,
   `OPENINGS_ES`): append to both, with the same version, in the same position.
5. **A new option of a table needs its rules.** A dice row, a shop or a worship place that the code
   looks up by label (`WORSHIP`, `KEEPERS`, `ENTRIES`, the Spanish translations...) needs the
   same entries that the old ones have.
6. **Read a pool through `visible`.** Code that reads a pool must do it through
   `visible(pool)` *before* it sorts, weights, counts (`len`), takes a modulus or draws from it;
   `counted(frames, number)` does this for a frame chosen by position (and `framed(frames,
   number, key)`, which does it for a frame chosen by the order of the settlement from version 9),
   and
   `DiceRoller.roll_on(table)` rolls the die of a table (its top roll for the version in use) and
   `DiceRoller.sample(pool, count)` samples a list. A literal `% 5`, a die written next to a table
   or a `len()` taken before the filter would let a later option change the old seeds.

A test appends a fake option of version 2 to every pool the lore draws from (the pools of
`scripts/count_lore_variants.py` plus the pools its traced run names) and checks that content 1 is
byte-identical for every type, many seeds, the profiles and a whole world, so a pool that is read
without the filter fails it with its name. Pools that are not versioned yet: the census of a
village (`society_census`, `society_work`), the one-profession entries `KEEPERS` and `WORSHIP`
(they hold a single profession for each place), and the phrases written inside a function (the
shapes of a district's population):
make them a pool before adding options to them.

### The sheet of a burg from an Azgaar world

`world.sheet` of a profile (coat of arms, meaning of the name, notes, markers, events) is told in
both languages by `heraldry.py` (with its tables `heraldry_tables.py` and `heraldry_charges.py`),
`name_meaning.py` and `world_sheet_lore.py`. The vocabulary is held here, not in the TypeScript
package: a term with no translation is left out of that language, never shown raw. The notes are
the game master's: they are in the master block of the full report and never in a copy for the
players. See [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md#the-burgs-own-sheet-worldsheet). To add a
charge, add one line to `heraldry_charges.py` (`key = english ; spanish ; gender`).

### A whole world (`world`)

```bash
fantasy-lore world DIR --output OUT [--format html|markdown|json|obsidian|foundry] [--lang en|es|both]
                   [--state NAME] [--players] [--coherent] [--content N] [--force]
```

`DIR` holds the profiles `fantasy-city world --profiles` wrote. One file per burg and an index
(`index.html`, `index.md` or `index.json`) go to `OUT`, which must be empty (or `--force`, which
never deletes). The pages tell the nearest burgs (`world.nearby`) with links, and each pair of
neighbouring towns gets ties between their people and factions. Modules: `world_run` (the run),
`world_pages` (pages and index), `world_ties` (the plan and the ties), `world_ties_text` (the
wordings) and `world_ties_report` (the section). See
[AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md#ties-with-other-towns). The live world of 637 burgs takes
about 10 seconds and 51 MiB at most.

`--format obsidian` and `--format foundry` write the whole world (or `--state`) as one vault or one
journal: see [the export to Obsidian and Foundry VTT](#export-to-obsidian-and-foundry-vtt). `--lang
both` is only for those two.

The web page needs one burg at a time: `world_run.burg_page(entries, burg_id, state=...)` returns the
text of the file the run writes for that burg, byte for byte, generating only the burg and the towns
it has ties with (the plan is made from every profile, as in a run). `fantasy_lore.web.load_world`
and `render_world` are its bridge ([web/README.md](../web/README.md#an-azgaar-world)).

### Adding or fixing a translation

1. `fantasy_lore/translations_es.py` holds `CATALOG`, a dictionary from the English string to
   the Spanish one (labels and descriptions of every table, shops, services, landmarks,
   adversities, report labels...). Add the new English string there.
2. If one English word needs two Spanish forms depending on what it describes (gender or
   number: *"Good"* is *Bueno* for the condition but *Buena* for the morale), add the
   exception to `CONTEXTUAL` as `("Good", "condition"): "Bueno"`. The context is the field
   name used by the code (`condition`, `morale`, `law_enforcement`, `garrison_size`...);
   descriptions use `<field>_description`. The plain `CATALOG` entry is the fallback.
3. A missing key never crashes: `translate()` logs a warning (`missing translation (es)...`) and
   returns the English text. `tests/test_i18n.py` walks every string of `tables.py` and 1800
   generated settlements (6 types x 300 seeds) and fails if any is untranslated or if English
   is left in the Spanish lore.
4. Places: the library is `enclave_lore.json`: add the place with its `en` and `es` texts there (and
   in `python/fantasy_lore/data/`, the packaged copy). Places are keyed on the English name.
5. New narrative templates must have the same facts in both languages (a template of
   `_lore_en` needs its `_lore_es`) and must not put a table value where it has to agree with
   a noun: use a neutral slot (`Al mando: {leadership}`, a list after a colon) or one phrase per
   value. The prose of the settlements
   uses the per-label phrase dictionaries of `prose_es.py` (and `prose_en.py` for English); a test checks that each covers
   every label of its table.
6. Regenerate the Spanish goldens with `UPDATE_SNAPSHOTS=1 python -m pytest
   tests/test_text_snapshots.py`; this only rewrites `*.es.txt` (the English goldens are
   never regenerated).

## 1. Settlement generator

Generates a settlement by "rolling dice" through the book's tables, cascading
modifiers forward (a roll never changes earlier results). Output is reproducible
for a given seed.

### Settlement types

`SettlementType`: `TRADING_POST`, `VILLAGE`, `VILLA`, `CITY`, `CAPITAL`,
`FORTIFICATION`. Their values (used in the JSON) are the snake_case names:
`trading_post`, `village`, `villa`, `city`, `capital`, `fortification`. All six have
generators.

### The steps

Every generator subclasses `SettlementGenerator` (`generators/base.py`), whose
`generate()` runs the same four steps in a fixed order:

1. `_basic_info` - location, age, specialty, visitor flow, condition, size.
2. `_community` - demographics, population density, leadership, law
   enforcement, crime rate, wealth, attitude.
3. `_places` - shops (count depends on size), services, worship
   places. Types add their own data (landmarks for cities, garrison, purpose and
   morale for fortifications).
4. `_lore_en` and `_lore_es` - the narrative text in English and in Spanish, from the
   generated fields (no dice); the base class stores both in `settlement.lore`.

After the profile is applied, and only when no name was given, the settlement is named from
its type and its final location (see "Proper names"). The number that used to name it
(`Village #754`) is still drawn from the dice and thrown away, so every other field of a given
type and seed is exactly what it was.

The dice tables are module-level constants in `fantasy_lore/tables.py`
(`CITY_LOCATION`, `COMMON_CRIME_RATE`, ...); `generators/GENERATORS` maps each
`SettlementType` to its class.

Modifier cascade (trading post): age modifies visitor flow; visitor flow modifies
size and crime; condition modifies wealth; law enforcement and population density
modify crime.

### Plan links of the notable places

When the city profile lists the public buildings of a district (`publicBuildings`, written by
`fantasy-city profile`), each notable place that stands in a district gets a building of a type
that suits it and the link to its plan (`map_plans.py`, phase 12). The types are the public ones of
the place's rule: temple or shrine, tavern, inn or stables, baker or butcher (the market),
library or scribe (administrative), guards or quartermaster (guardhouse). The building is the one
with the lowest SHA-256 of `place:<seed>:<kind>:<English name>:<building index>` among those of
that type in the district that no other place has taken, so nothing is drawn and nothing else
of the settlement moves. A place with no matching building gets none. The place gains `building`
(the index in the map) and `plan` (the URL, or `null` for a market) in the JSON; the text shows
`Plan: <url>` (`Plano:` in Spanish) after the place, Markdown a `[Plan](url)` item and HTML a link.
Without the list (older profiles, a dice-rolled map, a world) the output is the same byte for byte.
It depends on the map and not on the lore options, so it has no content version. Households get no
building yet: that is a later step.

### Command line

```bash
fantasy-lore lore list [--type shop] [--json]   # shop | service | worship | location | district | fortification
fantasy-lore lore search inn               # also: lore search posada, lore search "médico" or "MEDICO"
fantasy-lore lore show Blacksmith          # or: lore show herrero (--lang en|es|both)
fantasy-lore lore export-type shop shops.json
fantasy-lore lore stats
fantasy-lore --data-dir /path/to/data lore stats   # use <data dir>/enclave_lore/enclave_lore.json
```

`lore build` no longer exists: the JSON is the source, not a build output.

### Export to Obsidian and Foundry VTT

```bash
fantasy-lore generate --type city --seed 42 --format obsidian --output vault [--lang en|es|both] [--players] [--content N] [--force]
fantasy-lore generate --type city --seed 42 --format foundry --output journal
```

One settlement, written to a folder (`DIR` must be new or empty, or use `--force`; nothing is
deleted). With `--lang both` the folder has `en/` and `es/`, each complete.

- **obsidian**: a vault. The settlement note at the root; `People/`, `Factions/`, `Places/`
  (`Gente/`, `Facciones/`, `Lugares/`) with a note each, joined by `[[wikilinks]]` both ways
  (person to faction, faction to members, person to bonds, place to who runs it). Front
  matter has name, type, seed, language, tags and aliases.
- **foundry**: `entries/NN-kind-name.json` (one journal entry each), `journal.json` (the folder
  and every entry) and `import-macro.js`. Create a Script macro with that text, run it and pick
  `journal.json`: the entries keep their ids, so the `@UUID` links between them work. Importing
  one JSON with "Import Data" gives the text but may lose the links.
- `--players` leaves out the secrets, the truths of the rumours and the hidden factions in both
  (the game master's text is in `<section class="secret">` in Foundry, under "For the game
  master" in Obsidian). The formats are studied in [EXPORT_TOOLS_STUDY.md](EXPORT_TOOLS_STUDY.md);
  the web page does not write them.

A whole world goes through `world`:

```bash
fantasy-lore world DIR --output vault --format obsidian [--state NAME] [--lang en|es|both] [--players]
fantasy-lore world DIR --output journal --format foundry
```

- **obsidian**: `Index.md` (the states, and the towns of each), `<State>/<State>.md` (form of
  government, relations, its towns by province), and for each town `<State>/<Town>/<Town>.md` with
  `People/`, `Factions/`, `Places/` under it. Towns with no state go under "Towns with no state".
  Every link is written with its path from the vault root (`[[Blesia/Ad Ostia/People/Ilmar
  Tannor|Ilmar Tannor]]`), so two people with the same name in two towns never clash; two towns of
  one state with the same name get their burg id in the folder (`Riverton (12)`). A town note links
  to its state, the index, the towns it is tied with (and the person or faction at each end of
  each tie, `Linked towns`) and its nearby towns; a person or faction in a tie links to the one
  at the other end (`Ties with other towns`). The paths do not depend on the run: a `--state` run
  writes the same paths as the whole world, and only links to towns it writes.
- **foundry**: `index.json` (the folders: world, state, town; and the entries of the index and the
  states), `burgs/<id>-<slug>.json` (the entries of one town) and `import-macro.js`, a script macro
  that takes all those files at once. Ids come from the burg id, its seed, the kind and the index,
  so they are unique in the world.
- `--players` hides every secret as in a settlement; the ties' text and links are the same.
  Towns are written one by one, so the world is never all in memory (the module is
  `world_export`).

### Library

```python
from fantasy_lore import LoreLibrary, PlaceType
from fantasy_lore.paths import lore_json

lib = LoreLibrary.load(lore_json())
places = lib.all_places
shops = [p for p in places if p.place_type == PlaceType.SHOP]
```

Each `Place` has a localized `name`, `description` and `lore` (`LocalizedText`), localized
`related_characteristics` (`LocalizedList`), `place_type` and `enclave_type` (`general` or
`pregenerated`). The English name is the key of the place (`Baker` / `Panadero`, `Inn` /
`Posada`). `lore search` and `lore show` match the name in either language, ignoring case and
accents. `LoreLibrary.load` and `LoreLibrary.export_json` are exact inverses
(`place_from_dict` / `place_to_dict` for one place): loading the committed file and exporting it
gives the same bytes.

### Examples

`python/examples/lore_examples.py` walks through filtering by type, searching,
custom exports and statistics:

```bash
python examples/lore_examples.py
```

It loads the library and writes `shops_only.json` and `services_guide.md` into `data/enclave_lore/`.

## Tests

`python/tests/` covers every settlement type with a fixed seed, determinism,
exports, golden-file snapshots (English and Spanish text, JSON), the translation catalog, the place library (load/export round trip, queries), the data-dir
resolution and the `fantasy-lore` CLI (including the interactive menu, driven with
patched `input`).

## Historical material

Earlier status reports and per-feature guides (including the Spanish rules
explanation `ENCLAVE_GUIDE_ES.md`) were removed from the repository. They remain in
git history and describe code that no longer exists:

```bash
git show adf2ef1:docs/archive/ENCLAVE_GUIDE_ES.md
```
