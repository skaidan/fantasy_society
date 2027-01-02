# Changelog (fantasy-lore, Python)

## Unreleased

- Added: a page for each province in `world` runs (`world.provinces`, `world.province_texts`, `world.province_pages`, docs/PROVINCES.md), linked from the state page and the index, and a note per province in Obsidian and Foundry; the profile's `world.province` may carry `formName` and `seat` (`WorldProvince.form_name`, `seat`) (#?)
- Added: travel between burgs (`travel`, `world.travel`, `world.travel_pages`, docs/TRAVEL.md): `Settlement.travel` (`models.Journey`), a JSON field `travel`, a section after the places around, a table of the capitals in the index of a world run and the neighbouring capitals on the state pages; the profile's `world` block may carry `travel` and `hubs`. Without a world nothing changes (#124)
- Added: a page for each state in `world` runs (`history.state`, `history.state_pieces`, `world.state_pages`, docs/HISTORY.md), linked from the index, and the same in the state notes of Obsidian and Foundry; the profile's `world` block may carry `chronicle` (`world.history.WorldChronicle`), and `history.year_words` is new (#123)
- Added: time passes (`later`, docs/TIME_PASSES.md): `generate --after N`, `after=` in `generate_settlement`, `generate_multiple`, `web.render` and `web.export_files`; `Settlement.later` (`models.Later`), a JSON field `later`, a section "Since then" after the basic information and "SINCE THEN, BEHIND IT" in the game master's part; without the option the output does not change (#122)
- Added: encounter tables (`encounters`, docs/ENCOUNTERS.md): `Settlement.encounters` (`models.Encounters`), a JSON field `encounters`, a section after the faith in every format and one note in Obsidian and Foundry; the players' copy has none. The text of the reports changes (#121)
- Added: religion in depth (`faith`, docs/FAITH.md): `Settlement.faith` (`models.Faith`), a JSON field `faith`, a section after the weather in every format, one note in Obsidian and Foundry and a secret and a hook in the game master's part only. The text of the reports changes (#119)
- Changed (breaking): the modules are grouped by subject into packages (`legends`, `hooks`, `society`, `factions`, `places`, `world`, `maps`, `export`, ...), the numbered and lettered fragments are merged and no old module name is kept; the output is the same (docs/PYTHON_LAYOUT.md) (#118)
- Added: weather through the year (`weather`, `weather_pieces`, docs/WEATHER.md): `Settlement.weather` (`models.Weather`), a JSON field `weather`, a section after the places around in every format, one note in Obsidian and Foundry and an omen and an adventure in the game master's part only. The profile's `world` block may carry `precipitation` (#117)
- Added: dangers and places around the settlement (`around`, `around_pieces`, `world_around`, docs/AROUND.md): `Settlement.around` (`models.AroundPlace`), a JSON field `around`, a section after the notice board in every format, a note per place in Obsidian and Foundry and "WHAT IS REALLY OUT THERE" in the game master's part only. The profile's `world` block may carry `around`. A notice may say which place it leads to (`Notice.place`). The text of the reports changes (#116)
- Added: the notice board (`notices`, `notice_kinds`, `notice_pieces`, docs/NOTICE_BOARD.md): `Settlement.notices` (`models.NoticeBoard`) with 4 to 8 `Notice`s made from the people, factions, laws, prices, trade, taverns, festivals, legends, hooks and, in a world, neighbours and wars; a JSON field `notices`, a section after the history in every format (cards in HTML) and "BEHIND THE NOTICES" in the game master's part only. The text of the reports changes (#115)
- Added: people at a glance (`glance`, `glance_pieces`, docs/PEOPLE_AT_A_GLANCE.md): `Person`, `FamilyMember` and `Resident` carry a `glance` (`models.Glance`) with a look, a voice and a habit, in the JSON as `glance` and in every report (one line for who is not a key character), Obsidian note and Foundry entry; the players' JSON and reports have a harmless habit in place of one that betrays a secret. The text of the reports changes (#114)
- Added: a short history (`history`, `history_pieces`, `history_world_pieces`, docs/HISTORY.md): `Settlement.history` (`models.History`) with the founding, 3 to 5 events, how they are remembered and, for the game master, what really happened; a JSON field `history`, a section after the laws in every format, and one law that may point at an event. The profile's `world` block may carry `calendar` and `history` (`world_history`) (#113)
- Added: laws and punishments (`laws`, `law_pieces`, `law_court_pieces`, docs/LAWS.md): `Settlement.laws` (`models.Laws`) with 3 to 6 local laws and their reasons, who judges and how evidence works, 4 to 8 crimes with their sentences and how it really works, from the government (the state of an Azgaar world first), law enforcement, crime rate, faith, walls, harbour, factions, festivals and trade notes; the JSON key `laws`, a report section "LAWS AND PUNISHMENTS" / "LEYES Y CASTIGOS" in every format and "WHO IS BOUGHT" in the game master's part only (#112)
- Changed (breaking): the lore has no content versions, only the latest. Removed `--content`, the `content` argument of the library and of `fantasy_lore.web`, `web.content_versions`, `CONTENT_VERSION`, `ContentVersionError`, `Settlement.content`, the JSON key `content` and the report row "Content" / "Contenido"; the text of the legends of a seed changes. The tests keep one set of goldens and run much faster (#111)
- Fixed: the world section of a report no longer shows Azgaar's English words in Spanish: the burg group ("Grupo del burgo: ciudad"), the state's default titles ("monarquía (reino)") and the type and form of a religion ("popular, politeísmo"), in every content version; names and words the user wrote stay as they are (#110).
- Fixed: Spanish keeps the article of a town's name capital and uncontracted, as the RAE says for toponyms ("de El Paso", "a Las Peñas"), for the settlement and the burgs of its world, in every content version. New `i18n.town_es`, `i18n.using_towns` and `world_info.using_towns_of`; `contract_es` leaves those names alone. Factions, temples, taverns and districts contract as before (#107).
- Added: content version 22, the latest and the new default. Eating and drinking (`food`, `food_pieces`, `food_lines`, docs/FOOD_AND_DRINK.md): `Settlement.food` (`models.Food`) with 3 to 6 dishes made from 142 ingredients, 49 bases and 35 ways of cooking, 2 to 4 of 36 drinks (ales and wines at the price of the price list), the taverns and inns with a house speciality, a crowd and the price of a meal, and up to 2 customs or taboos; in the JSON from version 22 only, a report section "EATING AND DRINKING" / "COMER Y BEBER" in every format, and the speciality in the note of a tavern or inn in Obsidian and Foundry. `content=1` to `content=21` give byte for byte what they gave before (#109).
- Added: content version 21. Trade goods (`trade`, `trade_goods`, `trade_texts`, docs/TRADE.md): `Settlement.trade` (`models.Trade`) with the goods sold, bought and passing through (partner, route and a line in English and Spanish) and one or two notes; in the JSON from version 21 only, a report section "TRADE" / "COMERCIO" in every format, and links to the partner burgs in world pages, Obsidian vaults and Foundry journals. The players' copy has no secret note. The default goods of Azgaar have Spanish names. `content=1` to `content=20` give byte for byte what they gave before (#106).
- Added: the profile's `world` block may carry `goods`, `market` and `trade`; they are validated and kept on `ProfileWorld`, and no lore changes yet (#105).
- Added: content version 20, the latest and the new default. Prices and market days (`prices`, `price_items`, `coins`, docs/PRICES_AND_MARKETS.md): every settlement has a price list of about 31 things in six groups, each the base price in copper times factors that are facts of the settlement (type or the burg's people, wealth, the tax of its government, specialty, land, crime, trade) and, from the `world` block of an Azgaar profile, of the map (port, market centre, walls, citadel, temple, shanty town, roads and sea routes of `nearby`, the distance to the nearest capital, the culture type, the temperature, the height, the sales tax or the form of the state, the product of the economy); a price is rounded to what people say and shown with at most two kinds of coin, with a note on why it is cheap or dear ("cheap: horses are bred and sold here" / "precio bajo: ..."). The money is the world's own unit as the gold coin when the file names one (`world.currency`), with the silver and copper of the state (14 made-up families, English and Spanish with gender), else the three coins of the state, else plain gold, silver and copper. The market is held daily, weekly or monthly by the type and, in a world, by the plaza flag, on a generic day of the week or at the moon, in the district of the map that has the market, with what is sold most and a great fair tied to a festival of version 18. `world_info.ProfileWorld` gains `culture_type`, `currency`, `people`, `features`, `temperature`, `product`, `treasury` and `sales_tax`. `Settlement.prices` (`models.Prices`) is in the JSON from version 20 only; the report has a section "PRICES AND MARKET" (so Markdown, HTML, Obsidian and Foundry have it). `content=1` to `content=19` give byte for byte what they gave before (#102).
- Changed: the local legends of content version 19 (still version 19, not released yet, so the legends of a seed change) reach their full volume: 56 origins, 33 actors, 60 objects, 30 outcomes, 45 sayings and 35 truths (`legend_pieces_a` to `_c`), 5.2 billion skeletons instead of 83 million. The new pieces widen the range instead of rewording the old ones: caravans, lighthouses, mines, sandstorms, a long night, a wedding where nobody is with whom they should be, a goat that is blamed, objects for every kind of notable place (a smithy, a bakery, a mage's shop, a guard post, a den of thieves, a stable, a store), every terrain and climate, the settings of faith and government, hamlets and capitals, and the kinds of faction and the roles; some truths are hooks the game master can play at once. A test checks that every kind of place, every type of settlement, every land and every setting of faith fits at least 0.15 % of the skeletons (the poorest case, a sacred grove in a trading post, fits 0.2 %). The lanes of `legend_space` are 1,048,576 slots wide instead of 65,536, so burg ids up to 174,762 never share a lane (before, ids above 10,922 did), and the permutation works on pairs below the square root of the size, so a skeleton costs six hashes and the cycle walk hardly ever repeats; the fit of each piece to a place is worked out once for the place. Two settlements share a skeleton in 0.006 % of the legends (it was 0.108 %); making the legends of a settlement takes about 1.6 ms more (a settlement takes about 25 to 65 ms to make). Spanish: every piece is checked with masculine, feminine and plural places and actors (the verb, the adjective and the contraction agree), and no saying says "se dice" after "Hoy se dice:". `content=1` to `content=18` give byte for byte what they gave before (#101).
- Added: content version 19, the latest and the new default. Local legends: every notable place has a legend (what happened, what people say now and, for the game master, what is really so), built from six independent pieces (origin, actor, object, outcome, saying, truth) that are bilingual templates with conditions on the kind of place, the settlement, the terrain and climate, the faith, the factions, the ruler and, in an Azgaar world, the wars of the burg (`legend_pieces` reads them, one line each; `legend_pieces_a` to `_c`: 30 origins, 20 actors, 27 objects, 18 outcomes, 22 sayings and 13 truths, 83 million skeletons; the design and the formula are in docs/LOCAL_LEGENDS.md). The skeleton of a legend comes from its slot (burg and place) through a seeded bijection with a lane for each slot (`legend_space`), with no stream and no global state: no two legends of a world share a skeleton, and at most 3 % of the burgs of a whole-world run tell a wandering legend (a story taken from a nearby burg, which says "They tell the same story in X" / "También la cuentan en X"); a settlement standing alone never does. `Settlement.legends` (`models.Legend`) is in the JSON from version 19 only, a players' copy leaves out `truth` and `skeleton`, and the truths are in the game master's part ("LEGEND TRUTHS") of the report. The report has a section "LOCAL LEGENDS" and the notes of the places of the Obsidian vault and the Foundry journal have the legend and, apart, the truth. `world_run` makes the key of the world and the wandering legends from the profiles alone. `content=1` to `content=18` give byte for byte what they gave before (#100).
- Fixed: Spanish "de" and "a" now contract with the article of a name, in every content version (no older output is kept): "del Club", "al Club", "de las Máscaras", "a la Dama" and not "de El Club", "de Las Máscaras". `i18n.with_article_es` (moved from `festivals`) builds the marks `<f_de>`, `<a_de>`, `<me_de>`, `<you_a>`, the faction reasons of the relations and the forms `{of_place}` and `{to_place}` of a place, and `i18n.contract_es` (applied when a `LocalizedText` or `LocalizedList` is made) fixes the same words in the hand-written sentences that put a name after a plain "de" or "a" ("el nombre de El Horno"). The goldens of every content version changed, only by these contractions (#99)
- Added: `fantasy_lore.web.start_world_export`, `step_world_export` and `cancel_world_export`, which make the vault or the journal of the loaded world (or of one `state`) a few steps at a time and return each step's files as JSON `{path: text}`, equal to what `fantasy-lore world --format obsidian|foundry` writes; `world_export.world_steps` is that command's run as an iterator of `Step(phase, number, total)` that sends the files of each step to a function, and `export_world` takes all its steps and writes them to disk, with the same output as before (#95).
- Added: content version 18, the latest and the new default. Festivals and customs, a new section of
  the lore ("Festivals and customs" / "Fiestas y costumbres"): from version 18 every settlement keeps
  2 to 4 yearly festivals (2 for a hamlet-sized village and for a fort, 3 or 4 for a city, 4 for a
  capital), each with a name, a season, what happens, who leads it (a person, a public faction or the
  ruler, by name, when one fits) and sometimes a hook that may go wrong this year, and 1 to 3 local
  customs. `festival_kinds` reads the catalogue, one kind a line (`festival_kinds_a` to `_d`: 97
  festival kinds; `custom_kinds_a` to `_c`: 149 customs; 49 patrons), each with its seasons and the
  conditions that fit it (terrain and climate, what the place lives from, type, faith, government, a
  public faction of a kind, a person with a role, a notable place of a family); `festivals` reads the
  settlement (`environment`), chooses on a random stream of its own (`derived_rng(seed, "festivals")`,
  after the society and the rumours are final, so no older draw moves) and writes the section of the
  lore, the report section (`festivals_report_section`, so Markdown, HTML, Obsidian and Foundry have
  it) and the game master's hooks. `Settlement.festivals` and `customs` (`models.Festival`,
  `Custom`) are in the JSON from version 18 only. A hook that reveals a secret is only in the game
  master's part ("FESTIVAL HOOKS") and in no players' copy. The Spanish texts carry the marks of
  `faction_agreement` (slot `f`, the faction; `n`, the festival) and read the gender and number of
  the Spanish name. The calendar of an Azgaar world is not part of what the lore reads, so a
  festival has a season, not a month. `content=1` to `content=17` give byte for byte what they gave
  before.
- Added: a note per district in the Obsidian vault (`Districts/` or `Distritos/`) and the Foundry journal (a "Districts" folder inside the settlement's, listed in `journal.json` under `folders`; the macro creates it), also in the whole-world exports. It holds the kind, wealth, size, building counts and paragraph of the district and links to its places, people and factions (a faction through where its leader and members live or work, since the model has no seat), and the settlement, person, place and faction notes link back; no district notes for a settlement without districts. Content texts are untouched. (#98)
- Added: content version 17, the latest and the new default. Rumours of their own kind for the 36
  kinds of faction of content version 10: `hook_society_new` (`hook_society_new_a` to `_e`, 186
  rumours for a public faction and 58 for a hidden one, in the format of `hook_society_fac_4`) is
  built by `hook_society_catalog` into 86 templates of version 17 (`fac_<kind>_n1`, `_n2`, `fac_<kind>_hidden_n1`),
  with the topics of the kinds in `FACTION_TOPICS`; the Spanish texts carry the marks of
  `faction_agreement` and agree with the name of the faction. `content=1` to `content=16` give
  byte for byte what they gave before.
- Added: `fantasy_lore.web.export_files` (a profile, `obsidian` or `foundry`, `en`, `es` or `both`, players, coherent, content) and `export_world_files` (a burg of the loaded world, and `state`), which return the files of the vault or the journal as JSON `{path: text}` for the page to zip; `export_files` is what `generate --format obsidian|foundry --output` writes, file by file. `world_run.burg_settlement` is the part of `burg_page` that makes the burg's settlement (with its ties) and its nearby links; `burg_page` gives the same text as before.
- Added: `--format obsidian` and `--format foundry` of `world` (`--lang both` too). `world_export.export_world` runs the two passes of `world_run`, builds each town's notes with `build_notes`, adds the links of the world (`with_links`: state, index, tied towns and the people or factions at both ends of a tie, nearby towns) and writes the town at once; `index_notes` makes the index and a note per state. Obsidian links use the path from the vault root, `Layout` gives each state and town its folder from every profile of the folder (a town with the same name as another in its state gets its burg id), Foundry ids hash the burg id, its seed, the kind and the index. `export_notes.note_heads` gives the keys and titles of a settlement's notes without building them, and `export_obsidian.render_note` takes `stem` and `extra` front matter lines (the settlement export is unchanged byte for byte). The other world formats do not change.
- Added: `--format obsidian` and `--format foundry` of `generate` (with `--output DIR` and `--force`). `export_notes.build_notes` makes the linked notes of a settlement from the report data (`Note`, `Ref`, `Block`; the secrets are only built without `--players`), `export_obsidian.obsidian_files` writes them as a vault (front matter, `[[wikilinks]]`, folders `People`/`Factions`/`Places` or `Gente`/`Facciones`/`Lugares`) and `export_foundry.foundry_files` as journal entries (ids from the SHA-256 of seed, kind and index; `journal.json`, one JSON per entry and `import-macro.js`); `export.settlement_tree` and `write_tree` return and write the files. Both languages go in `en/` and `es/`. No other output changes.
- Added: `world_run.burg_page`, the page that `fantasy-lore world` writes for one burg without running the world (the plan is made from every profile; only the burg and the towns it has ties with are generated; `state` is the command's `--state`), byte for byte the file of the run, and `world_run.make_entries`, the part of `load_entries` that turns profiles that were read into entries (`plan_of` and `record_of` are shared with `run_world`, whose output does not change). In `fantasy_lore.web`, `load_world` (the profile files of a world as JSON) and `render_world` (`burg_id`, format, language, players, coherent, content, state), which the web page uses for Azgaar worlds.
- Added: `content_labels.LABELS`, a short label in English and Spanish for each content version (a test requires one for every version from 1 to `CONTENT_VERSION`), and in `fantasy_lore.web` `content_versions()` (the latest and the labels, as JSON) and a `content` argument of `render` (the command's `--content N`; an invalid version is refused with the command's message).
- Added: plan links for the notable places (`map_plans.py`). The profile's optional `publicBuildings`
  per district (`ProfileDistrict.public_buildings`, validated as the schema does, `models.PublicBuilding`)
  gives each notable place in a district a building of a matching type, chosen by the SHA-256 of
  `place:<seed>:<kind>:<English name>` and the building index (no random draw, never the same
  building for two places). `NotablePlace.building` and `plan` appear in the JSON (absent without a
  building), the text writes `Plan: <url>` (`Plano:` in Spanish) and Markdown and HTML a link
  (`report.Item.plan`). Without the list the output is the same byte for byte; the lore goldens of the
  three sample profiles change on purpose. Households get no building yet.
- Added: content version 16, the latest and the new default. The rest of the Spanish agreement with
  feminine and plural faction names: `agreement_texts_16` (`AGREEMENT_16` in `faction_agreement`, 44
  texts: 31 strengths, 9 goals and 4 members sentences) is read over the text that version 15 gives,
  from version 16, by `corrected`; `faction_paragraph` reads the strength, the goal and the members
  for the name of the faction, and the lines of the game master say `ocultos/ocultas` and
  `dirigidos/dirigidas` for it. `content=1` to `content=15` give byte for byte what they gave before.
- Added: content version 15, the latest and the new default. Spanish agreement with feminine and
  plural faction names: `faction_agreement` (`grammar`, `agreed`, `corrected`, `said`) reads the
  gender and number of a faction from its name and fills the marks `<slot:a|b>`, `<slot:m|f|mp|fp>`,
  `<a+b:m|f>` and `<slot=k:...>` of the 449 texts of `agreement_texts_15`, which are read only
  from version 15. `content=1` to `content=14` give byte for byte what they gave before.
- Added: content version 14, the latest and the new default. Many more names: `FEMININE_14` and
  `MASCULINE_14` (171 each) and `SURNAMES_14` (400) in `society_names`, and `pool_for` gives the
  pool a version sees (the old tuple below 14, the old one and the new one from 14), which
  `society_family.NamePool` draws from. `content=1` to `content=13` give byte for byte what they
  gave before.
- Added: content version 13, the latest and the new default. The ties between towns of a world run:
  every one of the 17 kinds has 15 wordings (12 more), the 11 kinds with a secret have 8 to 11
  and each mood has 13 colours, in `world_ties_text_13`, appended to the tables of
  `world_ties_text` with `added(13, ...)` and read through `visible` as before. `content=1` to
  `content=12` give byte for byte what they gave before.
- Added: content version 12, the latest and the new default. The districts: every rich and poor
  pool of `district_lore.BODIES` and every moderate pool of `district_lore_10` has 12 sentences
  (`district_lore_12`, appended with `added(12, ...)`). The world and the map: the 60 sentence
  slots of `world_lore`, `map_lore` and `world_sheet_lore` have their old wording and two more
  (`world_more`; `world_more.say` picks by a stable hash of the settlement and the slot, no random
  stream). `content=1` to `content=11` give byte for byte what they gave before.
- Added: content version 11, the latest and the new default. More professions: new weighted jobs in the pools of `society_work` (by location,
  specialty, crafts, merchants, poor, nobles, common folk and the young) and, in
  `society_prof_more`, other professions for the roles that had one (keepers of shops and places of
  worship, the law, the leadership of every form of government), chosen by a stable hash of the
  settlement, the slot and the person (`content.stable_pick`; no random stream, so names, ages and
  families do not move). More phrases for the labels: `prose_more` gives each label of the 26
  tables of `prose_en` and `prose_es` two more phrases, the same one for every label of a table in
  one settlement. They are appended with `added(11, ...)` or chosen only from version 11, so
  `content=1` to `content=10` give byte for byte what they gave before.
- Added: content version 10. A settlement has about twice as many
  factions (village 1 to 3, trading post and fortification 2 to 4, villa 4 to 6, city 6 to 9,
  capital 10 to 14) and 36 new kinds of faction join the 14 old ones (`faction_goals.NEW_KINDS`),
  each with its names, goals, methods and phrase in English and Spanish and its own rules for where
  it can appear, who can lead it and whether it is hidden (`society_factions_10`). The larger
  settlements have more named people to lead them (`society_notables_10`: well-known residents with
  no office). The text no longer names a moderate wealth: a district of moderate wealth is told by
  what it does (`district_lore_10`) and the list of districts leaves the wealth out; rich and poor
  are still told, and the data keeps the field. `content=1` to `content=9` give byte for byte what
  they gave before.
- Added: content version 9, the latest and the new default. The frames of the people, the faction
  and the place paragraphs are no longer chosen by position (the first person of every settlement
  opened the same way): from version 9 on `content.framed` walks the options in an order that
  depends on the settlement (its seed and name) and on the slot, with a stable hash and no random
  stream, so nothing else changes. Each slot also has many more frames, in English and Spanish: the
  openings, trait, want, home and alone sentences of the people, what each role is
  (`society_lore._pred`), the openings, goal, members and strength sentences of the factions, the
  openings of the places (both kinds), where a place stands and what a district says of its
  places, and the orders of the sentences. They are appended with `added(9, ...)`, so `content=1`
  to `content=8` give byte for byte what they gave before. The helpers `framed`, `framed_order`
  and `settlement_key` are in `fantasy_lore.content`.
- Added: content version 8, the latest and the new default. It adds 997 traits and 871 stories to
  the notable places (`places_text.TRAITS` and `STORIES`, from 168 to 1165 traits and to 1039
  stories over the 18 families), in English and Spanish, and each family now has between 45 and 80
  traits and between 36 and 84 stories to draw from. A text is about the place itself: it names
  people only by role, never says anything about the settlement, and nothing about the keeper's
  household (how many live there, a spouse, children, or that the keeper lives alone), so any trait
  goes with any story and any settlement. They are appended with `added_pairs(8, ...)` after the
  texts of version 1, so `content=1` to `content=7` give byte for byte what they gave before, and
  a seed with no `content` now gives a version 8 settlement. New module `places_text_8`.
- Added: content version 7, the latest and the new default. It adds 24 reasons why the head of a
  household lives alone (`society_family.ALONE_REASONS`, from 6 to 30), in English and Spanish,
  each with the youngest age at which it reads naturally; three are only for a head whose
  vocation is worship. They are appended with `added(7, ...)`, so `content=1` to `content=6` give
  byte for byte what they gave before.
- Added: content version 6, the latest and the new default. It adds 50 goals and 50 methods to
  each of the 14 kinds of faction (`faction_goals.GOALS` and `METHODS`, from 10 to 60 each), 700
  goals and 700 methods in all, in English and Spanish. A goal is an infinitive read after "wants
  to" / "Quiere" and a method a gerund read after "works by" / "Actúa"; every goal has a theme
  (money, land, faith, order, secrets or folk) so that rivalries still find a match, and the
  goals that a faction would not say in public (spying, the ruin of a rival, a cover-up, a crime)
  are added to `PRIVATE` and only a hidden faction has them. They are appended with `added(6, ...)`
  after the options of version 1, so nothing of versions 1 to 5 changed: `content=1` to
  `content=5` give byte for byte what they gave before, and a seed with no `content` now gives a
  version 6 settlement. New module `faction_goals_6`.
- Added: content version 5, the latest and the new default. It adds 32 reasons to each of the 18
  lists of `relation_reasons.REASONS` (every kind of bond and the ends it can join: person and
  person, faction and faction, faction and person, person and faction), from 8 to 40 each, 576 in
  all, in English and Spanish. Each is a whole sentence about both ends that is true whether the
  relation is known or secret, with the gender marks for a person at either end; none says
  anything about a trait, a want or a secret of its own. They are appended with `added_pairs(5, ...)`
  after the reasons of version 1, so nothing of versions 1 to 4 changed: `content=1` to `content=4`
  give byte for byte what they gave before, and a seed with no `content` now gives a version 5
  settlement. New module `relation_reasons_5`.
- Added: content version 4, the latest and the new default. It grows the general rumours of the
  catalogue `hooks.CATALOG` (the hooks about the place, the people, the world, the landmarks and
  districts, the notable places and the neighbours) from 104 templates and 127 variants to 160
  templates and 817 variants, each with its truth for the game master, in English and Spanish:
  the 14 general, 22 people, 28 world, 18 place, 17 notable-place and 5 neighbour templates get
  more variants, and there are 56 new templates (for example the places of a caravan master, a
  quartermaster or a sacred grove, an average or prosperous settlement, an academy or a parliament).
  Every new variant and template is appended with `added(4, ...)`; nothing of versions 1 to 3
  changed, so `content=1`, `content=2` and `content=3` give byte for byte what they gave before,
  and a seed with no `content` now gives a version 4 settlement. New modules `hook_growth` and
  `hook_more_general`, `hook_more_people`, `hook_more_world`, `hook_more_places`,
  `hook_more_notable` and `hook_more_diplomacy`.
- Added: content version 4 also adds 396 rumours with their truths, in English and Spanish, to the rumours about the people,
  factions and relations (`hook_society_catalog.TEMPLATES`): 78 new templates and 396 new variants
  (from 56 templates and 112 variants to 134 and 508): every relation, faction, role and join has
  more ways to be told, and three new frames open the truth of a faction. Every new text is appended
  with `added(4, ...)` and nothing of versions 1 to 3 changed, so `content=1`, `content=2` and
  `content=3` give byte for byte what they gave before, and a seed with no `content` now gives a
  version 4 settlement. New modules `hook_society_blocks`, `hook_society_rel_4`,
  `hook_society_roles_4`, `hook_society_fac_4` and `hook_society_hid_4`.
- Added: content version 3, the latest and the new default. It adds many more traits, wants and
  secrets for the people: 847, 676 and 650 to the general lists (1293, 1008 and 1000 in all, from
  446, 332 and 350) and 30 or 31 to each of the six role lists, in English and Spanish, with the
  same rules as version 2. Every new option is appended with `added(3, ...)`; nothing of versions 1
  and 2 changed, so `content=1` and `content=2` (`--content 1`, `--content 2`) give byte for byte
  what they gave before, and a seed with no `content` now gives a version 3 settlement. New modules
  `society_traits_3`, `society_wants_3` and `society_secrets_3`.
- Added: content version 2, the new default until version 3. It adds many traits, wants and secrets
  for the people: 446 traits, 332 wants and 350 secrets in the general lists (from 61, 40 and 39) and
  25 to 31 for each of the six roles (from 5 or 6), in English and Spanish, with the role-specific
  rules kept (no reading for the illiterate, markers that the relations read, a hidden past that
  ties can use). Every new option is appended with `added(2, ...)` and nothing of version 1 changed:
  `content=1` (`--content 1`) gives byte for byte the settlements of before, and a seed with no
  `content` now gives a version 2 settlement. New modules `society_traits_2`, `society_wants_2` and
  `society_secrets_2`; new `content.added_pairs`; `scripts/count_lore_variants.py` has `--content`.
- Added: the content version. `Settlement.content` and `"content": 1` in the JSON (right after
  `seed`) say which version of the lore made a settlement, and a `Content: 1` row (`Contenido: 1`)
  sits next to the seed in the full report, the Markdown and the HTML. `generate_settlement(...,
  content=N)`, `generate_multiple`, `run_world(..., content=N)`, `fantasy-lore generate --content N`
  and `fantasy-lore world --content N` ask for an older version (default: the latest, `CONTENT_VERSION`;
  a version that does not exist is an error, `ContentVersionError`). Every pool the lore draws from
  (the dice tables, the people, families, factions, relations, rumours, places, districts, names and
  ties, and the counted sentence frames) can now hold options of a later version, appended with
  `added(version, option)` and never reordered, and is read through `visible` before any sort, weight,
  `len()`, modulus or draw. Version 1 is today's lore: no option was added, and every seed gives the
  same settlement as before except for the new `content` field and the new report row. The city profile
  does not carry the version. New module `content`; `DiceRoller.roll_on` and `DiceRoller.sample`.
- Added: `fantasy-lore world DIR --output OUT [--format html|markdown|json] [--lang en|es]
  [--state NAME] [--players] [--coherent] [--force]`, a whole Azgaar world at once: one page per
  burg, an index grouped by state and province with links, and ties between neighbouring towns.
  New modules `world_run`, `world_pages`, `world_ties`, `world_ties_text` and `world_ties_report`.
  `Settlement.ties` holds the ties (empty outside a world run, so single output is byte-identical).
  Ties have 17 kinds with 3 wordings in English and Spanish, use their own random stream per
  pair of towns and tell secrets only in the game master's copy.
- Added: `world.id` and `world.nearby` (up to 5 nearest burgs with direction, distance, unit and
  route) in the profile, validated like the schema and told in the lore and in the WORLD / MUNDO
  section. A profile without them gives byte-identical output.

- Added: the burg's own sheet. A profile's `world.sheet` (coat of arms, meaning of the name, notes,
  markers, events) is validated like the rest of the world block and told in the lore and in the
  WORLD / MUNDO section, in English and Spanish. New modules `world_sheet`, `heraldry`,
  `heraldry_tables`, `heraldry_charges`, `name_meaning` and `world_sheet_lore`. The notes are for the
  game master only: they are in the master block and absent from the players' text, Markdown, HTML
  and JSON. A profile without a sheet gives byte-identical output.
- The `lore` commands (`list`, `search`, `show`, `export-type`, `stats`) read the place library
  from `enclave_lore.json`, which now ships inside the package
  (`fantasy_lore/data/enclave_lore.json`, the same bytes as `data/enclave_lore/enclave_lore.json`).
  They work in English and Spanish with no other file. `--data-dir` / `FANTASY_LORE_DATA_DIR`
  still point at another `enclave_lore/enclave_lore.json`.
- Removed `lore build`, the book extractors (`EnclaveAnalysisExtractor`,
  `EnclavesMarkdownExtractor`), the lore template builder (`LoreBuilder`), `DEFAULT_LORE_SEED`,
  `paths.enclaves_md` / `paths.analysis_md` and the translation tables only they used. The JSON
  is the source of the library; the book is not needed.
- `fantasy_lore.lore_builder` is now `fantasy_lore.lore_library`. New `LoreLibrary.load`,
  `place_from_dict` and `paths.lore_json`; `LoreLibrary.export_json` is its exact inverse.
- Removed `LoreLibrary.export_markdown`; `data/enclave_lore/enclave_lore.md` is no longer generated and was removed.
