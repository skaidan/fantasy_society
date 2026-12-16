# Python: enclave settlements and city lore

The `python/` project (package `fantasy_lore`) holds two related tools. Both use
the data files in `data/`; the dice tables are Open Game Content (`LICENSE-OGL.txt`).

| Tool | Module | Input | Output |
|---|---|---|---|
| Settlement generator | `fantasy_lore.enclave` (`EnclaveGenerator`) | dice tables in `fantasy_lore/tables.py` | procedural settlements (JSON / text) |
| Lore builder | `fantasy_lore.lore_builder` | `data/enclaves.md`, `data/ENCLAVE_ANALYSIS.md` | `data/enclave_lore/` (JSON + Markdown) |

## Setup

```bash
cd python
pip install -e ".[dev]"
pytest
```

Requires Python 3.10+; there are no runtime dependencies. Installing registers the
`fantasy-lore` command (`python -m fantasy_lore` is equivalent).

### Data directory

The lore builder reads `enclaves.md` and `ENCLAVE_ANALYSIS.md` and writes to
`enclave_lore/`. The directory holding them is resolved by `fantasy_lore/paths.py`
(`data_dir()`, `enclaves_md()`, `analysis_md()`, `lore_output_dir()`) in this order:

`enclaves.md` is the source book and is not distributed with the repository: the lore
builder needs your own copy (at `data/enclaves.md`, which git ignores, or in the data
directory). The settlement generator never reads it. Without it, the lore-builder tests that
read the book are skipped (`tests/book.py`).

1. the `--data-dir PATH` option of the CLI (or the argument of the path functions),
2. the `FANTASY_LORE_DATA_DIR` environment variable,
3. the repository's `data/` folder, which only exists in a repository checkout
   (editable install). With a regular install, pass `--data-dir` (before or after
   the subcommand) or set `FANTASY_LORE_DATA_DIR`, e.g.
   `fantasy-lore --data-dir ~/lore-data lore build` or
   `export FANTASY_LORE_DATA_DIR=~/lore-data`.

Settlement generation needs no data files.

## Bilingual lore (English and Spanish)

All the lore is written in English and in Spanish at the same time. A settlement is
generated once (one sequence of dice rolls) and its narrative is built twice from the finished
fields, so both languages tell exactly the same facts; neither draws any dice. The same
holds for the places of the lore builder, which use one template choice for both languages.
Spanish follows the vocabulary of the source book (`data/enclaves.md`): *puesto comercial*,
*pueblo*, *villa*, *ciudad*, *capital*, *fortificación*, *afluencia de visitantes*, *fuerzas
del orden*, *lugar de culto*...

- **Command line**: `generate` and the lore commands (`lore build | list | search | show |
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
4. Places: add the English singular name and its Spanish name to `PLACE_EN_TO_ES`, its
   noun phrase with article (`la panadería`, `el taller del artista`) to `PLACE_PHRASES_ES`, and every
   spelling found in `enclaves.md` (plurals included) to `PLACE_ES_TO_EN`. Places are
   deduplicated across languages on the English name, so `Baker` and `Panadero` are one place.
5. New narrative templates must have the same facts in both languages (a template of
   `_lore_en` needs its `_lore_es`) and must not put a table value where it has to agree with
   a noun: use a neutral slot (`Al mando: {leadership}`, a list after a colon) or one phrase per
   value. The place templates use the phrase tokens `{The}`, `{the}`,
   `{de_the}` (del/de la), `{a_the}` (al/a la) and `{it}` (él/ella), which take their gender
   from the article of the phrase, so the sentences agree. A place without a phrase falls
   back to its name between quotes (`«Name»`) and "este lugar". Closing sentences live in
   `PLACE_CLOSINGS_ES`, keyed by the English characteristics. The prose of the settlements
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

### Command line

```bash
fantasy-lore generate --type CITY --seed 1234            # full report (all fields + lore)
fantasy-lore generate --type VILLA --seed-text dragon    # seed derived from text (= --seed 925260)
fantasy-lore generate --type FORTIFICATION --name "Fort Blackwood"
fantasy-lore generate                                    # random type and seed
fantasy-lore generate --type VILLAGE --count 5 --seed 100        # 5 summaries, seeds 100..104
fantasy-lore generate --type CITY --seed 1 --format json         # same JSON as export_to_json
fantasy-lore generate --type CITY --seed 1 --lang es             # only the Spanish version
fantasy-lore generate --type CITY --seed 1 --format lore --lang both   # English then Spanish (default)
fantasy-lore generate --type CITY --seed 1 --players            # copy for the players: no truths
fantasy-lore generate --type CITY --seed 42 --format markdown -o ciudad.md    # Obsidian note
fantasy-lore generate --type CITY --seed 42 --format html --lang es -o ciudad.html   # printable page
fantasy-lore generate --type VILLAGE --seed 42 --census        # villages only: every inhabitant
fantasy-lore generate --type CITY --seed 1 --coherent          # no odd combinations (a poor town with a bank)
fantasy-lore interactive                                 # menu: generate, batch, view, export
```

`--lang` is `en`, `es` or `both` (default); see *Bilingual lore* above.
`--type` is a case-insensitive `SettlementType` name or value (`CITY` or `city`,
`TRADING_POST` or `trading_post`). `--format` is `full` (default for one
settlement), `summary` (default with `--count` > 1), `lore`, `json` (an array when
`--count` > 1), `markdown` or `html` (see *Markdown and HTML*). The seed is printed so any random result can be reproduced.

### Markdown and HTML

`formatting.settlement_report(settlement, language, players=...)` builds the content of the full
report once, as a `report.Report` (sections of `Fields`, `Items` and `Lore`; the game-master part
is kept apart from the lore). Three renderers write it: `render_text` (the full report, byte for
byte as before), `export_markdown.render_markdown` and `export_html.render_html`. They add and
drop nothing; only the presentation differs. `--players` leaves the master part out of all of them.

- **Markdown** (`--format markdown`): YAML front matter (`name`, `type` as the English snake_case
  key, `seed`, `location`, `size`, `language` `en`/`es`/`both`, `tags: [settlement, <type>]`,
  every string double-quoted), `# Name`, `## Section`, fields as `- **Label:** value`, lists as
  `- item` with the lines of an item nested under it, the lore as paragraphs and the game-master
  part under its own heading (`FOR THE GAME MASTER` / `PARA EL MÁSTER`). Markdown specials in
  generated text are backslash-escaped. No wikilinks. With `--lang both` there is one front matter,
  the English sections, then `# Name (español)` and the Spanish ones.
- **HTML** (`--format html`): one page with an inline print-friendly style, no scripts and nothing
  loaded from outside; every piece of text goes through `html.escape`; each language is an
  `<article lang="...">`; the game-master part is a `<section class="master">`.
- With `--count` > 1 each settlement is written under its own `#` heading with no front matter
  (Markdown), or as its own `<article>` on the same page (HTML). The interactive export menu has
  both formats too. The output has no dates and is deterministic.

`--players` leaves the truths behind the rumours out of every format (see *Rumours and
adventure hooks*). `--census` adds every inhabitant of a village (see *The census of a
village*); for any other type, and for a map above 1,000 people, the command fails with exit
status 2. A demo of all six types lives in `python/examples/settlement_demo.py`.

### Library

```python
from fantasy_lore import EnclaveGenerator, SettlementType

system = EnclaveGenerator()
s = system.generate_settlement(SettlementType.FORTIFICATION, name="Fort Blackwood", seed=6578)

print(s.location, s.size, s.wealth, s.shops, s.services, s.worship_places)
print(s.lore.en)                           # narrative text in English
print(s.lore.es)                           # ...and in Spanish

json_str = system.export_to_json(s)
text_str = system.export_to_text(s)        # both languages; export_to_text(s, Language.ES) for one
both = system.export_to_both(s)            # {"json": ..., "text": ...}

villages = system.generate_multiple(10, SettlementType.VILLAGE)
```

`Settlement` is a dataclass with the common fields (`settlement_type`, `name`,
`seed`, the step 1-3 fields, `modifiers`, `lore`) and an optional, typed `details`
section for the types that have extra data. Omit `seed` for a random result; the
same seed gives the same settlement.

### Settlement JSON

`export_to_json` (and `fantasy-lore generate --format json`) writes the whole
settlement. Rules:

- `settlement_type` is the enum value (`"city"`).
- Table results (location, age, specialty, visitor flow, condition, size,
  demographics, attitude, population density, leadership, law enforcement,
  crime rate, wealth) are `Entry` objects: `{"label": "Coast", "description":
  "Near water and maritime trade"}`. In text, an entry reads `"Coast - Near water
  and maritime trade"` (just the label when `description` is empty). A field a type
  does not roll has an empty label. Code compares `label`, never substrings.
- `shops`, `services` and `worship_places` are lists of strings; `modifiers` maps
  a modifier name to an integer; `lore` is `{"en": "...", "es": "..."}`, the narrative
  text in both languages.
- `districts` is a list of `{name, population, character, id, type, inhabitants}` for every
  type: rolled for cities (with `id`, `type` and `inhabitants` null), empty for the rest unless a
  [city profile](#city-profiles) is given. A district of a profile with per-district counts also
  has `buildings` (`{type: count}`, absent otherwise).
- `notable_places[].district` (index into `districts`) and `place_districts`
  (`{"shops" | "services" | "worship": {entry: district index}}`) say where the places stand; both are
  absent from the JSON unless the profile has per-district counts, see
  [Places in their district](#places-in-their-district-phase-6-step-2).
- `hooks` is a list of `{key, rumour, truth, sources}` (`rumour` and `truth` are `{"en", "es"}`;
  `--players` leaves `truth` out). The `lore` ends with the rumours; the truths are not in it.
- `coherent` is `true` with `--coherent` and absent otherwise, see [Coherence rules](#coherence-rules-phase-8).
- `map` is `{features, buildings}` with a city profile and absent without one, see [The rest of the map](#the-rest-of-the-map-phase-6-step-1).
- `society` is `{people, families, factions, relations}` (and `census` with `--census`), see [People, families and key characters](#people-families-and-key-characters); `--players` leaves out each person's `secret`, the hidden factions, the secret relations and the `method` of the rest; the `census` has no secrets and stays.
- `details` is `null` for trading posts and villas, otherwise an object:

| Type | `details` fields |
|---|---|
| `village` | `adversities` (list of strings), `adversities_count` |
| `city` | `landmarks` |
| `capital` | `regions_influenced`, `government_buildings`, `landmarks` |
| `fortification` | `fortification_type`, `garrison_size`, `purpose`, `morale` (entries), `garrison_soldiers`, `military_features`, `support_features` |

In Python the same data is `settlement.details`, one of `VillageDetails`,
`CityDetails`, `CapitalDetails` or `FortificationDetails` (check with `isinstance`). `Entry`, the details classes and `District` are importable from `fantasy_lore`. The unused `Characteristic` class and `Settlement.characteristics` field were removed.

```json
{
  "settlement_type": "village",
  "name": "Cindercot",
  "seed": 1,
  "location": {"label": "Desert", "description": "Arid lands"},
  "age": {"label": "Recent", "description": ""},
  "size": {"label": "Small", "description": ""},
  "shops": ["Baker", "Tailor"],
  "modifiers": {"density": -5, "adversity": -4},
  "details": {"adversities": [], "adversities_count": 0},
  "lore": {"en": "Village: Cindercot\n...", "es": "Pueblo: Cindercot\n..."}
}
```

(abbreviated: the real output has every field.)

### Proper names

A settlement with no name gets an invented one (`fantasy_lore/names.py`): `Heronthorpe` (a
village), `Fernminster` (a city), `Thesselora` (a capital), `Skarnhold` (a fortification). Each
name is one ASCII word built from an invented root or a plain word (`Skarn`, `Heron`) and an
ending that tells the place (`-haven`, `-crag`, `-dune`) or the kind of settlement (`-wick`,
`-hold`, `-minster`). Every label of the six location tables maps to a theme, so a name never
suggests a place the settlement is not in (no harbour in a desert), fortifications always end
like a fortress and trading posts mostly like a post. The roots are a short list chosen by ear,
so a batch of 1,000 settlements of one type repeats some names (10% to 20%).

- The name has its own random stream, `derived_rng(seed, "names:<type>")` (`dice.py`, built from
  the whole SHA-256 of the text, unlike `seed_from_text`). Choosing it draws no dice.
- Upgrade note: the same type and seed keeps all its data (shops, location, lore facts...) but
  gets a new name, so the lore text and the golden files change.
- A name given by the user or by a city profile is kept as it is, in both languages.
- Names written to a file by the interactive menu are ASCII-safe (`file_stem`).

### The lore tells every field

`lore.en` and `lore.es` of every settlement type tell every generated value: location, age,
specialty, visitor flow, condition, size, demographics, attitude, density, leadership, law
enforcement, crime rate, wealth, the complete lists of shops, services and worship places, and
the details of the type (adversities, landmarks, government buildings, regions, garrison size
and soldiers, purpose, morale, military and support features). Values that sit in a label line
(`Visitor Flow: High - On trade route`) appear as written; values inside a sentence go through
the phrase dictionaries, so they read as prose. The same type and seed gives the same data as
before (the `*.vars.txt` goldens prove it); only the text changed. `tests/test_lore_coverage.py`
iterates the dataclass fields, so a new field fails until it is narrated or excluded there with
a reason. The only deliberate exclusions are `seed`, `modifiers`, the lore itself and the
settlement type.

### Districts

Every settlement with `districts` gets a "DISTRICTS" / "DISTRITOS" section: one paragraph per
district, in order, separated by blank lines (a city keeps its introduction and replaces the old
list; the other types place the section before their community, population or
military-infrastructure section). `fantasy_lore/district_lore.py` is shared by all types.

A paragraph is one or two connected sentences written for the district's type and wealth
(`BODIES`, English and Spanish side by side, so index `k` says the same in both), with the name
and the population worked into the sentence. It tells only what is stored: the type, the wealth
(`character`) and the exact `inhabitants` when known, otherwise the size. A rolled district has
no type: its flavour, article and number come from its name (`ROLLED`), and it is named with an
article ("The Harbor", "El Puerto", "Los Barrios bajos"). Names of a map are proper names and
decide nothing. With 0 inhabitants it says that nobody lives there; with 1 it is singular;
thousands are plain digits (`12345`), as in the rest of the lore. A repeated name reads "A second
district called X" / "Otro distrito llamado X". The variant is chosen by counting (no dice):
the first unused sentence of the type and wealth, preferring a different shape from the previous
paragraph, so neighbours differ and the English and Spanish texts use the same variants. A
settlement without districts shows no section.

### Notable places

`Settlement.notable_places` holds a few of the settlement's shops, services and worship places
as places with a proper name, a trait and a short story. Each is a `NotablePlace` with `kind`
(the canonical entry, `"Tavern"`), `group` (`"shop"`, `"service"` or `"worship"`) and `name`,
`trait` and `story` as `LocalizedText` (English and Spanish, the same pair). They are exported
in the JSON.

- **Own random stream.** They are chosen with `derived_rng(seed, "places")`, after the profile
  is applied and only from the final lists, so a map with no tavern never has a notable one, and
  no other field depends on them (the `*.vars.txt` goldens do not list the new field). The lore
  draws no dice.
- **How many:** village 2, trading post 2, fortification 2, villa 3, city 5, capital 6, or fewer
  if the lists do not have enough families. With 3 or more a worship place is included when
  there is one, and two places never share a family (a tavern and an inn do; a blacksmith and
  blacksmiths do not). A plural entry such as "Shrines" gives one place. No place gives an empty
  list and no section.
- **Families.** `places.ENTRIES` maps every entry of every shop, service and worship table to a
  family (tavern, inn, smith, healer, temple, shrine, grove, bank, scribe, library, mage, stables,
  travel, food, stores, craft, guards, intrigue) and to the phrase that says what it is.
  `places.NEVER_NOTABLE` lists the entries that are not a place or a business, each with its
  reason ("Temple District", "Holy Orders"...). A test checks both against the tables.
- **Names** (`places_names.py`) are common words, built from nouns with their gender and
  adjectives with both Spanish forms, so the agreement is right ("The Drunken Stag" / "El Ciervo
  Borracho", "The Three Crows" / "Los Tres Cuervos"). Temples and shrines are named with the kind
  ("Shrine of the Three Candles" / "Santuario de las Tres Velas"). Names do not repeat within a
  settlement. Spanish names have no quotes.
- **Traits and stories** (`places_text.py`) are pairs written for each family: at least 12
  traits and 12 stories for the six common ones and 8 for the others. They tell only about the
  place and never about the settlement (size, wealth, water, walls, war, age, roads, other
  establishments, guards), and name people only by role, so any trait goes with any story.
- **The lore** has a NOTABLE PLACES / LUGARES DESTACADOS section after the lists of shops,
  services and worship (in the fortification, after its services and before the overview), with
  one paragraph per place separated by blank lines; the full report lists them in its data part.
  The library of kinds of places (`fantasy-lore lore`) is unchanged.

### People, families and key characters

`Settlement.society` (step 1 of the society) holds `people`, the key characters, and `families`,
the households they belong to. Step 2 adds [factions and relations](#factions-and-relations); the census and rumours about
people do not exist yet. All of it is in the JSON.

- `Person`: `id` (readable and stable, `"soren-belcast"`), `name`, `gender` (`"f"` or `"m"`),
  `age`, `family` (id), `profession`, `role`, `trait`, `motivation` and `secret` (all
  `LocalizedText`), `district` (an index into `Settlement.districts`, never a name, because two
  districts can share one) and `place` (index into `notable_places` when the person runs one).
- `role`: `ruler`, `councillor` (a council has 3 to 5), `informal_leader` (no title, but the one
  people listen to), `law`, `officer` (a fortification: an officer under the commander), `worship`
  and `keeper` (exactly one owner or keeper per notable place; the worship leader is the keeper
  of the worship place when there is one). Nobody holds two of these roles.
- `Family`: `id`, `surname`, `standing` (`noble`, `merchant`, `craft`, `common`, `poor`), `head`
  (a person id), `members` (1 to 6 listed, each with `name`, `gender`, `age`, `kinship` to the head
  and `person`, the id when the member is a key character), `district` and `note` (why the head
  lives alone, when so). Other relatives exist only as data and are never given a paragraph.
- **Own random stream.** `derived_rng(seed, "society")`, after the notable places and the hooks
  and before the lore, which draws no dice. No other field moves: a test compares 6 types x 200
  seeds, with and without each profile, against a run without the society.
- **Who.** `society_roles.py` has an explicit table for every label of the leadership,
  government and commander tables, of the law enforcement tables ("None" has nobody), of the
  worship places and of every kind of notable place; a test checks them against `tables.py` and
  `places.ENTRIES`. Each rule gives the professions (both genders, in both languages), the
  standings, the ages and the role pools of text.
- **Homes.** A family lives in one district, chosen by the standing (nobles in rich or
  administrative districts, the poor in poor ones). Nobody lives in a district with 0 inhabitants
  and, with a profile, the listed people never outnumber the inhabitants of the district nor of
  the map; a very small map leaves the last keepers out, never the ruler.
- **Names** (`society_names.py`): invented, the same in both languages, 131 feminine, 127
  masculine and 200 surnames (a test checks the size, the shape, that none repeats or hides a
  rejected word and that none comes from known fiction). A full name never repeats in a
  settlement and a given name only once the pool is spent.
- **Text** (`society_traits.py`, `society_wants.py`): 61 traits, 40 motivations and 39 secrets,
  and 6 role pools (ruler, guard, priest, trader, healer, soldier) of each. They are written to
  fit in any combination and say nothing about the household, so they cannot contradict the
  data. A Spanish text has gender marks (`{solo|sola}`) that `society.agree` resolves; a test
  renders every pair for both genders. A text never repeats in a settlement while the pool has
  more.
- **Stories of the places.** The Spanish of `places_text.py` says "quien lleva la posada"
  instead of a noun with a gender, so any keeper fits. What a story implies about the household
  ("the owners still lay the table", "the innkeeper's children") is a constraint in
  `society_constraints.py` (`together`: two or more members; `children`: at least one child), and
  a test makes every text with a word of family either constrained or listed as about somebody
  else. The key characters are also kept true to the rumours of their settlement
  (`society._adapt_to_hooks`): the ruler of a `leader_family` has an adult heir, the ruler of a
  `leader_crown` has no public habits, and whoever reads for a living is never illiterate.
- **The lore** has a PEOPLE / GENTE section after NOTABLE PLACES and before RUMOURS, with one
  paragraph per key character (name, age, role, trait, motivation, family and household) in
  constructions that rotate with the position. Secrets are never in `lore` nor in the full
  report: `hooks.lore_text` renders them under SECRETS / SECRETOS at the end of FOR THE GAME
  MASTER, by name, and `--players` drops them from every format, the JSON included (the
  `secret` of each person, like the `truth` of each hook). The full report lists the people and
  the families in its data part.

### Factions and relations

Step 2 of the society adds `Society.factions` and `Society.relations`, from its own random stream
(`derived_rng(seed, "factions")`): the people and families of step 1 and every other field of the
settlement are the same as without them (a test compares 6 types x 200 seeds, with and without
the profiles). No new people are created: leaders and members are key characters that exist, so a
settlement with no key characters has no factions.

- `Faction`: `id` (`"faction-grey-ledger"`), `kind`, `name`, `goal` and `method` (`LocalizedText`),
  `leader` and `members` (person ids), `influence` (1 to 5, and at most one faction has 5) and
  `public`. Number: village 0-1, trading post 1-2, fortification 1-2, villa 2-3, city 3-4,
  capital 5-6. Kinds: craft guild, merchants, noble house, temple, criminal group, guard,
  scholars, popular movement, plus one typical of the type (farmers, caravan hands, veterans,
  household, burghers, court). Each has a predicate on labels of the tables
  (`society_factions.eligible`). Criminal groups follow the crime rate (none at the lowest, one at
  the highest) and are hidden unless they rule (`Criminal/Underworld` leadership). A goal is something to win or lose soon; a public faction states only goals it
  would say aloud (`faction_goals.PRIVATE`).
- `Relation`: `source`, `source_type`, `target`, `target_type` (`person` or `faction`), `kind`
  (alliance, debt, rivalry, love, blackmail, loyalty, old grudge, shared secret), `reason`
  (`LocalizedText`, from `relation_reasons`, agreeing with the genders) and `known`. Symmetric
  kinds are stored once; debt, blackmail and loyalty go from the source to the target. Every
  faction has a relation, every key character too when somebody lives outside the family, and
  there are at most two per faction plus one per key character. Between a quarter and a half are
  secret (`known = false`), always blackmail and shared secrets. No love between relatives, with
  anyone under 18 or with a married household.
- The lore has a FACTIONS / FACCIONES section after PEOPLE / GENTE: a paragraph per public faction
  with its known relations, then the known ties between people. Hidden factions, methods and
  secret relations appear only in the section for the game master. The full report lists the
  public factions and known bonds.

### Rumours and adventure hooks

`Settlement.hooks` holds 2 hooks in a village, trading post, villa and fortification and 3 in a
city and a capital. Each is a `Hook` with a stable `key`, the `rumour` people tell in the street
and the `truth` for the game master (both `LocalizedText`; the truth says who wants what, what
happens if nobody acts, or a twist), and `sources`, the names of the `Settlement` or `details`
fields it was drawn from (empty for a general hook). They are exported in the JSON.

- **Own random stream.** `derived_rng(seed, "hooks")`, once every field is final (after the
  profile), so no other field depends on them and the lore draws no dice. The `*.vars.txt`
  goldens do not list the new field, which keeps them as proof that no field moved.
- **Availability.** The catalogue (`hook_general.py`, `hook_people.py`, `hook_world.py`,
  `hook_places.py`; 82 hooks, 14 of them general, 100 variants, plus the 17 that name a notable
  place, below) is made of templates. A template
  holds when its type and its conditions hold: conditions compare `Entry` labels (never
  description text) or the items of a list, so a test checks every label against its table and a
  typo cannot make a dead hook. A few need a function instead (a poor and a rich district, a
  district with 0 inhabitants, two with the same name, the regions of a capital). Hooks are drawn
  from the final lists, so with a city profile the map wins: an innkeeper needs an inn, the sea
  needs a coastal location. A lint test keeps buildings and trades (inn, tavern, temple, walls,
  sea, mine, guard, bridge, farm, library) out of a text whose conditions do not guarantee them.
- **Choice.** At least one hook tied to the data when any is available, never two with the same
  key or the same main source (the first of `sources`), and a tied hook is five times as likely
  as a general one. The 14 general hooks assert nothing, so every settlement gets its full count.
  Common conditions (crime, wealth, attitude, visitors, age, a few locations) have 2 or 3
  variants.
- **Districts.** Their hooks cite the names through slots (`{poor}`, `{rich}`, `{empty}`,
  `{twin}`): a name from a map as written, a rolled one with its article ("the Harbor", "el
  puerto"). A slot is never preceded by "de", "a", "y" or "o" in Spanish. There is no adjacency
  data, so "a poor district and a rich one" does not say they touch.
- **The lore** ends with a RUMOURS / RUMORES section (numbered) after everything else, in all six
  types. The truths are not in `lore`: `hooks.lore_text` renders them after it under FOR THE GAME
  MASTER / PARA EL MÁSTER, with the same numbers, for `generate` in the text formats and for
  `export_to_text`.
- **`--players`** (`players=True` in `export_to_text`, `export_to_json`, `settlement_full`)
  leaves the truths out. Because they live in `Hook.truth` and not in the lore, the copy is not
  cut from a text: the section is not rendered and the JSON drops the `truth` key of each hook.
  Everything else is identical. The interactive menu always shows the full copy.
- **Hooks about a notable place** (`hook_notable.py`, 17 hooks). Each needs a place of one family
  (`places.family_of`) among `notable_places` and cites it by its name in both languages, with
  `sources == ["notable_places"]`. English has `{place}` ("the Altar of the Soft Gate", "The Blue
  Cauldron"); Spanish has `{place}`, `{of_place}`, `{in_place}` and `{to_place}`. A name that opens
  with its kind (temple, cathedral, chapel, shrine, altar) takes the article ("el Altar de la Puerta
  Suave", "del Templo...", "de la Catedral..."); the other names are titles and stay as written
  ("de El Caldero Azul", "en La Jarra Afortunada"), so a plural or feminine title never has to
  agree with anything: the name is never the subject of a verb or an adjective and never opens a
  sentence. They talk about customers, objects, rooms, debts and rivals, never about who runs the
  place, its age or its size (the society step gives each place a keeper), and agree with every
  trait and story of the family. At most one per settlement (two in a city and a capital), each
  25 times as likely as a general hook, so most settlements with a covered family get one. A hook
  about a kind of place (`place_inn`, `place_tavern`, `place_healer`, `place_worship`) and the
  place hooks of the same family are never chosen together (`HookTemplate.families`).

### The census of a village

`--census` (`generate_settlement(..., census=True)`) adds every inhabitant of a **village** to
`Settlement.society.census`, a list of households. It is off by default: without it the output
of every format is what it was (the field is left out of the JSON when it is empty). For any
other type, and for a map with more than 1,000 inhabitants, the command fails (exit status 2)
and the call raises `CensusError`, a `ValueError`.

- **Own random stream.** `derived_rng(seed, "census")`, run after everything else (`society_census.py`).
  The key characters, their families, the factions, the relations and every rumour are the same
  with and without it; the census only adds, and the lore gains a `CENSUS` / `CENSO` paragraph
  with two sentences (the totals and the commonest occupation), never the list. Tests compare
  every other field and the JSON.
- **How many people.** With a [city profile](#city-profiles), the sum of the inhabitants of its
  districts, each district holding exactly its own and nobody living in an empty one. Without a
  map, drawn from the size of the village (`society_census.POPULATION_RANGES`, never above 1,000;
  if the families of the key characters already hold more, that is the population):

  | Size | Tiny | Small | Medium | Large | Very Large | Huge |
  |---|---|---|---|---|---|---|
  | People | 40-100 | 100-200 | 200-350 | 350-550 | 550-800 | 800-1,000 |

  The total is exact. A thousand people take well under two seconds.
- **Households.** `Household` is `{id, surname, standing, district, members}` and each member a
  `Resident` `{name, gender, age, kinship, occupation, person}` (`occupation` is `{"en", "es"}`,
  empty for a child; `person` is the id of the key character, when it is one). The families of
  the key characters are households as they are, with the same ids and people; the rest are
  new, sized as in a pre-industrial village (about 3.5 people on average, a quarter of them
  under twelve), with the shapes and ages of `society_family.compose` (a parent at least 16 years
  older than a child, no mother past 45 at a birth, nobody past 92) and a young head with fewer
  children. Standings follow the wealth of the village and the flavour and character of the
  district. Full names never repeat; the surname repeats inside a household and among related
  households (`family-<surname>-2` for a second household of the same surname).
- **Work.** The key characters keep their profession. Every shop, service and place of worship
  that nobody runs yet gets a worker, drawn among adults of the craft, merchant and common
  households (`society_census._staff`); the rest work the land, the water or a craft according
  to the location, what the village produces and the standing (`society_work.py`). Under 12
  there is no occupation, from 12 to 15 a young person's job, and from 65 on some are retired
  (nearly all from 75).
- **Output.** JSON: `society.census`. The full report has a CENSUS / CENSO section (people,
  households, by age band, by occupation and, with a map, by district) and the households, one
  line per person; the lore only the two sentences. The `--players` copy keeps it all.

### Coherence rules (phase 8)

The tables are rolled one field at a time, so they can disagree: a poor town with a bank, a
fishing village in the desert. `--coherent` (`coherent=True` in `generate_settlement` and
`generate_multiple`; the web page has a checkbox) fixes the clear contradictions. It is off by
default because it changes the data of a seed; without it every output is exactly as before.

How it works:

- Everything is rolled exactly as without the option. Then `coherence.apply_coherence` runs, at
  the same stage as the map rules (after the rolls and the map, before the name, the places, the
  rumours, the society and the lore), so everything written afterwards tells the corrected story.
- It rolls no dice. A field that breaks a rule moves to the nearest allowed entry of its own
  table (`constrained_entry`, the same function as the map rules); a list item that breaks a rule
  is dropped. A field no rule touches is identical to the same seed without the option.
- **The map wins.** The rules run after the map rules and never change what the map fixed (the
  location, districts, worship places, inns and taverns). A rule that meets such a field moves
  the other side: a fishing village on a map without water changes its production, not its
  location. When a rule moves the leadership or the law it also keeps the map rules (no noble
  government without a noble estate, no law "None" with a guardhouse, no strongest law without
  one).
- The rules run in the order below. A rule that moves a field only picks entries that every rule
  about that field accepts, so a later rule never breaks an earlier one; after `apply_coherence`
  `violations(settlement)` is empty.
- The JSON has `"coherent": true` when the option is on, and no `coherent` key otherwise.

| Id | What | Why |
|---|---|---|
| `theocracy_needs_worship` | A theocracy has a place of worship; if not, the government moves | A faith that rules has somewhere to pray (only happens when a map has no temple) |
| `no_ruler_no_strong_law` | Without a ruler (no leader, commune) the law is not one of the strongest entries | Nobody rules, so nobody pays for the strongest guard |
| `poor_no_luxury` | A poor place (trading post "No resources"/"Impoverished", villa or city "Poor") has no Jeweler, Bank, Banking, Banking Houses or Grand Inns | There is no money for them |
| `religious_needs_worship` | A religious specialty (villa "Religious", city "Religious Capital", capital "Religious Center") has a place of worship; if not, the specialty moves | A place known for its faith has somewhere to worship (only with a map that has no temple) |
| `specialty_needs_places` | A trading post known for "Hospitality" has an Inn, Lodging or Tavern; "Food and beverage" a Baker, Butcher or Tavern; if not, the specialty moves | The specialty needs its places |
| `fishing_needs_water` | A fishing village is on the coast, a river or a swamp; if not, the production moves | Fish need water |
| `mining_needs_rock` | A mining village is in the mountains, a valley or underground | Ore lies in rock |
| `forestry_needs_forest` | A forestry village is not in a desert, on the tundra or underground | No timber there |
| `harbor_needs_water` | A capital's "Harbor Complex" landmark needs a river or sea location (the sets of `profile_rules`); if not, it is dropped | A harbour needs water |

Everything else was left alone on purpose: the survey of 6000 settlements showed contradictions
that were a matter of taste (a poor fort in excellent condition, a "Border patrol" fort whose
purpose is trade control), and the rules only change clear ones.

## City profiles

`fantasy-lore generate --profile FILE` (or `EnclaveGenerator.generate_settlement(profile=...)`)
builds a settlement that matches a city analysed by the TypeScript package. The profile is the
JSON written by `fantasy-city profile` (contract: `data/city_profiles/city-profile.schema.json`,
design: [INTEGRATION_DESIGN.md](INTEGRATION_DESIGN.md)).

From the repository root:

```bash
(cd typescript && npm ci && npm run build)
node typescript/dist/cli.js profile data/samples/underhill.json --name Underhill --population 5000 --seed 12345 --output underhill-profile.json
(cd python && pip install -e .)
fantasy-lore generate --profile underhill-profile.json --format json

# or in one command line (--profile - reads standard input)
node typescript/dist/cli.js profile data/samples/underhill.json --name Underhill --population 5000 --seed 12345 | fantasy-lore generate --profile - --format json
```

- `city_profile.py`: `load_city_profile(path)`, `read_city_profile(text)` (used for `--profile -`) and `parse_city_profile(data)` validate the
  profile in plain Python and raise `ProfileError` naming the field (`districts[0].wealth: ...`).
  The tests give the same verdict as the JSON Schema (`jsonschema` is a dev dependency only).
- The name and seed come from the profile unless `--name` / `--seed` are given. The type is
  inferred from the population (up to 1,000 village, 15,000 villa, 100,000 city, above that
  capital; never a trading post or a fortification) unless `--type` is given.
  `--profile` cannot be combined with `--count` greater than 1.
- **The map wins over the dice.** The generator rolls everything exactly as it does without a
  profile and `profile_rules.apply_profile` then overrides what the map decides, before the
  lore is written, so every other field equals that of the same type and seed without a profile:
  - `districts`: one per map district, same order, with `id`, `type` and `inhabitants`; a
    profile with `"districts": []` (valid in the schema) says nothing about them, so the
    rolled districts are kept;
    `wealth` wealthy / moderate / poor becomes `character` Rich / Moderate / Poor; the
    population is Small (< 0.5 x the mean), Large (> 1.5 x the mean) or Medium. The names are
    proper names and are never translated.
  - `worship_places`: at most as many as the map has temples, none if it has none.
  - `support_features` (fortifications): the rolled Chapel is dropped when the map has no
    temple; if the list ends up empty the lore simply leaves the sentence out.
  - `services` and `shops`: Inn (also Grand Inns and Lodging) only if the map has inns, Tavern
    only if it has taverns.
  - `location`: river entries (River, River Crossing, Confluence, Delta) need `features.river`
    and coast entries (Coast, Coastal Harbor / Defense, Island) need `features.water`. If the
    map has either, the location is one of the matching entries; if it has neither, those
    entries are excluded. A location that fits is kept; otherwise the replacement is picked
    from the position of the rolled entry, so no extra dice roll is consumed. (With a profile
    the number that used to name the settlement is drawn even when the name is given, for the same reason.)
  - Phase 6, step 1: the rest of the map (walls, markets, guardhouses, noble estates, workshops,
    merchant houses and administrative buildings) is kept in `Settlement.map` and fits more
    fields, with the same rule (no new dice: the entry at the same position among those that
    fit). See *The rest of the map* below and the table in `docs/INTEGRATION_DESIGN.md`.
- Districts are stored for every type in `Settlement.districts` and narrated in the lore of
  every type (see "Districts").

### Source URL

A profile made from a watabou URL (`fantasy-city profile --url ...`) carries an optional
`source { url, generator, version }`. `parse_city_profile` validates it like the schema (an
`https://watabou.github.io/city-generator/` URL, non-empty `generator` and `version`, nothing
else). It is kept in `Settlement.map.source` and written to the JSON as `map.source` only when
present. The full report, the Markdown and the HTML show one line in the MAP section, `Source:
<url>` or `Fuente: <url>` (in HTML a link with `rel="noopener noreferrer"`, the URL escaped).
Without `source` every output is byte for byte what it was.

```bash
fantasy-city profile --url "https://watabou.github.io/city-generator/?size=26&seed=1" | fantasy-lore generate --profile - --format html
```

### The rest of the map (phase 6, step 1)

`Settlement.map` is `None` without a profile (and then absent from the JSON, which does not
change) and otherwise `{features: {walls, river, water}, buildings: {type: count}}` as in the
profile (a type the map lacks is absent). `map_rules.apply_map` fits the rolled fields to it:

| The map says | What changes |
|---|---|
| no walls | no `Gates` among the landmarks of a city or capital; no `Walls` or `Gates` among the military features of a fortification |
| walls | a fortification lists `Walls` |
| no market | no `Market Hall` landmark; a rolled `Market Square` district becomes another kind; no rumour, goal, reason that speaks of a market (no notable place story does) |
| no guardhouse | the law enforcement is never the strongest entry of its type (`STRONGEST_LAW`) |
| a guardhouse | the law enforcement is never `None` (trading post and village) |
| no noble estate | no noble government (`NOBLE_GOVERNMENTS`: monarchies, hereditary rulers, lords, houses), no family of noble standing, no `noble`, `court` or `household` faction, no `Castle/Fortress` or `Grand Palace` landmark, no `Royal Palace` |
| noble estates | a councillor, officer or informal leader founds a noble family with a chance of 5% plus 1% for each estate (at most 30%), drawn from its own stream `society-noble` so the rest of the society does not move |
| no workshop / no merchant house | no `guild` / no `merchants` faction |
| administrative buildings | a capital lists no more government buildings than the map has |

Gates, walls and markets that a text claims are found by `map_rules.CLAIMS` (patterns on the
English source of the catalogues): a hook variant, a faction goal or method, a relation reason
that matches one the map denies is left out of the choice (and a rumour with no variant left is
unavailable). The lists keep their order, so a settlement the map denies nothing keeps every
draw. Without a profile nothing changes.

The lore gains one paragraph (`map_lore.map_paragraph`) before the districts: walls, then what
the map has of markets, merchant houses and workshops, then guardhouses, administrative
buildings and noble estates, in words for the size of each count relative to the inhabitants
(exact for one, two or three; a fortification does not mention guardhouses or an open place).
The full report has a `MAP` / `MAPA` section with the flags and the exact counts.

### The world around a burg (phase 9, step 4)

A profile written by `fantasy-city world` also has an optional `world` block (the state and its
form, province, culture, religion, biome, height, neighbouring states) and, for a burg with no
watabou map, `mapless: true`. `world_rules.apply_world` runs after the map rules and the world
wins over the dice, with no new dice on the main streams: the group gives the settlement type
(`enclave.generate_settlement`; a monastery is a villa with the focus Religious), the form of the
state gives the government of a city or capital (Anarchy is the world-only entry "Cooperative"
of any city, capital, villa or village), and the land gives the location and the production of
a village. `Settlement.world_set` lists the fields it fixed; `--coherent` never moves them.

The lore gains a paragraph about the world (`world_lore.world_paragraph`, before the map
paragraph) and the full report a `WORLD` / `MUNDO` section after `MAP`. The faith of the world is
told in the story of every notable place of worship and names the religious order. Five hooks
(`hook_diplomacy.py`) name a neighbouring state that is an ally or friend, a rival or suspected,
an enemy, a suzerain or a vassal; they exist only when the profile has such a neighbour.

A `mapless` profile has no counts to trust: the places keep their rolls, the MAP section says
"City map: none" and the rules that read an absence as a fact (`map_rules.lacks`, `denied`) do
not apply, while walls, river, water and a temple or market flag of the sheet still do. A profile
without `world` and `mapless` gives the output it always gave (a test compares 6 types x 200
seeds x 3 profiles). The tables are in [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md).

### Places in their district (phase 6, step 2)

With a profile whose districts carry `buildings`, `map_places.place_in_districts` gives every
notable place, shop, service and worship place a district (`NotablePlace.district`,
`Settlement.place_districts`). It runs after `choose_places` and before the society, with its own
stream `derived_rng(seed, "map-places")`: a weighted choice among the districts that have the
building the place needs (the weight is how many), else among the districts of a suitable type
(twice as likely when the wealth suits). The table "kind of place -> building type or district
type" is in the docstring of `map_places.py` and in INTEGRATION_DESIGN.md; labels are compared,
never descriptions. Nobody lives in a district with 0 inhabitants, so only temples and shrines
may stand there. Without a profile, or with a profile without the counts, nothing is placed and
the JSON is as before (a test compares 6 types x 200 seeds x 3 profiles).

- **People follow.** A keeper whose place story needs the household (`together`, `children`)
  lives in the district of the place when it has room; the other homes stay as the society chose
  them. If the household still ends up elsewhere, `keep_households_at_home` moves the place to the
  district where the family lives when a place of its kind may stand there, and otherwise leaves
  it without a district. The rumours do not name districts.
- **Lore.** The paragraph of a district gains one sentence for each notable place that stands in
  it ("The Sharp Mallet stands here. Close by stands The Restless Compass."), and the paragraph of
  each notable place gets its own sentence with the district ("It stands in North Docks."),
  between the opening and the trait. A district with no place says nothing new. The wording
  rotates by counting, never by dice (`places.districts_with_places`, `places.where_sentence`).
- **Full report.** Each notable place shows its district, and so does each shop, service and
  worship place for which the map says where it is.

## 2. Lore builder

Parses places (shops, services, worship places) from the two data files: the
`PASO 3` tables of `ENCLAVE_ANALYSIS.md` and the shop, service and worship lists of the
pregenerated enclaves in `enclaves.md`, and generates template-based narrative lore for each
(63 places: 80 before the English and Spanish names of the same place were merged).


#### Rumours about people and factions (society, step 3)

After the hooks above, `Settlement.hooks` gains 1 more in a village, trading post, villa and
fortification and 2 more in a city and a capital: ordinary `Hook` items, written once the
society is final (`hooks.generate_society_hooks`, own stream `derived_rng(seed, "society-hooks")`).
The existing hooks keep their key, text and position, and no other field moves (tests compare 6
types x 200 seeds, with and without the 3 profiles). A settlement without key characters gets none.

- **Catalogue** (`hook_society.py` for the machinery, `hook_society_catalog.py`, and the texts in
  `hook_society_people.py` and `hook_society_factions.py`): 56 templates, each with 2 variants:
  16 on relations (each of the 8 kinds, known and secret), 30 on factions (2 for each of the 14
  kinds, and 2 for a hidden criminal group), 7 on roles and 3 that join two things (a faction
  and the ruler, a faction and the place that one of its members runs, two families). A template
  has a predicate on stored data (a relation of kind K and its `known` flag, a faction of kind K
  and its `public` flag, a role) and a finder that returns its *subjects*; it compares keys and
  flags, never prose.
- **Choice.** A uniform draw among the templates with a subject. Two rumours of a settlement never
  share a person, a faction or a relation, nor a field (`topics`) or a notable place, and none
  concerns the field or the place of an existing hook.
- **What a rumour may say.** Only what is public. A hidden faction or a secret relation is told as
  a symptom (a light at night, a debt paid with no explanation) and the text names neither the
  faction nor both ends of a secret relation. The finders also look at everybody the subject
  touches: a friendly bond is not told between people whose groups are at odds, a hostile one
  not between members of one group, and nobody under 18 is named.
- **The truth** is the stored goal and method of the faction, the reason of the relation or the
  motivation of the person, plus what is at stake. It is for the game master and never leaves
  `--players`.
- **Neutral key and sources.** The `--players` JSON keeps `key` and `sources` of every hook. A
  society hook has `sources == ["society"]` and a key `society_<8 hex>` (a hash of the template),
  so nothing there says "blackmail", "hidden" or the id of a hidden faction.
- **Texts.** Slots `<a>`, `<b>` (people), `<f>`, `<f_de>`, `<f_a>` (faction), `<p>`, `<p_de>`
  (place), `<goal>`, `<method>`, `<motive>`, `<reason>`; `{he|she}` agrees with `a`, `[he|she]`
  with `b` and `<<m|f>>` with the faction in Spanish. Titles are never contracted ("de La Vela
  Gris").

### Command line

```bash
fantasy-lore lore build                    # JSON + Markdown to <data dir>/enclave_lore/
fantasy-lore lore list [--type shop] [--json]   # shop | service | worship | location | district | fortification
fantasy-lore lore search inn               # also: lore search posada, lore search "médico" or "MEDICO"
fantasy-lore lore show Blacksmith          # or: lore show herrero (--lang en|es|both)
fantasy-lore lore export-type shop shops.json
fantasy-lore lore stats
fantasy-lore --data-dir /path/to/data lore build   # use another data folder
```

`lore build` rewrites `enclave_lore.json` and `.md` in the output directory. It uses a
fixed seed (`DEFAULT_LORE_SEED`), so the committed files are reproduced exactly.

### Library

```python
from fantasy_lore import LoreLibrary, PlaceType
from fantasy_lore.paths import analysis_md, enclaves_md, lore_output_dir

lib = LoreLibrary(str(analysis_md()), str(enclaves_md()))
places = lib.build()
lib.export_json(str(lore_output_dir() / "enclave_lore.json"))
lib.export_markdown(str(lore_output_dir() / "enclave_lore.md"))

shops = [p for p in places if p.place_type == PlaceType.SHOP]
```

Each `Place` has a localized `name`, `description` and `lore` (`LocalizedText`), localized
`related_characteristics` (`LocalizedList`), `place_type` and `enclave_type` (`general` or
`pregenerated`). The English name is the key of the place: `Baker` (analysis, English) and
`Panadero` (enclaves, Spanish) are one place, and plural spellings (`Posadas`) are folded
into the singular (`Inn` / `Posada`). `lore search` and `lore show` match the name in either
language, ignoring case and accents. `enclave_lore.md` lists every place in both languages.

Classes: `EnclaveAnalysisExtractor` (reads `ENCLAVE_ANALYSIS.md`),
`EnclavesMarkdownExtractor` (reads `enclaves.md`), `LoreBuilder` (templates per
place type), `LoreLibrary` (orchestrator and exporters).

### Examples

`python/examples/lore_examples.py` walks through filtering by type, searching,
custom exports and statistics:

```bash
python examples/lore_examples.py
```

It writes `shops_only.json` and `services_guide.md` into `data/enclave_lore/`.

## Tests

`python/tests/` covers every settlement type with a fixed seed, determinism,
exports, golden-file snapshots (English and Spanish text, JSON), the translation catalog, the lore builder against `data/*.md`, the data-dir
resolution and the `fantasy-lore` CLI (including the interactive menu, driven with
patched `input`).

## Historical material

Earlier status reports and per-feature guides (including the Spanish rules
explanation `ENCLAVE_GUIDE_ES.md`) were removed from the repository. They remain in
git history and describe code that no longer exists:

```bash
git show adf2ef1:docs/archive/ENCLAVE_GUIDE_ES.md
```
