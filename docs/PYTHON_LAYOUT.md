# Layout of the Python package

`python/fantasy_lore/` has one package per subject. Code of another subject imports from the
package (`from ..places import family_of`); its `__init__.py` lists what it gives, and loads a
module only when one of its names is asked for (`_lazy.py`), so subjects can use each other
without import cycles. Private helpers (`_name`) and names that two modules share are imported
from their module. Tests and scripts import from the modules.

In most packages `build.py` makes the choices and the report section, and `pieces.py` holds text.

## Packages

| Package | Modules |
|---|---|
| `around/` | `build` what lies around a settlement; `pieces` its texts |
| `encounters/` | `build` the choice and the section; `day`, `night`, `roads` generic rows; `ties` rows that name things of the sheet |
| `export/` | `tree` the files of a settlement; `markdown`, `html`, `obsidian`, `foundry` one per format; `notes` the linked notes behind the last two |
| `faith/` | `build` the choices and the section; `pieces` names, tenets and holy days; `clergy` clergy and how the people take them; `minor` other faiths, secrets and hooks |
| `factions/` | `lore` the sections; `goals`, `methods` what the first kinds want and how; `new_kinds` reads the other kinds from `texts_underworld`, `texts_trades`, `texts_causes`; `names`; `relation_reasons`, `relation_render`; `agreement` and `agreement_texts` Spanish agreement |
| `festivals/` | `build` the choice and the sections; `kinds` the format and the festivals; `customs` the customs |
| `food/` | `build` the choice and the section; `dishes`; `drinks` drinks, taverns and customs |
| `glance/` | `build` look, voice and habit of each person; `pieces` |
| `heraldry/` | `arms` blazons; `tables`; `charges` |
| `history/` | `build`; `pieces`; `world_pieces` texts for the events of a world; `state` the page of a state, `state_pieces` its texts |
| `hooks/` | `build` all rumours of a settlement; `templates` what a template is; `growth` variants added as text; `general`, `people`, `places`, `notable`, `world`, `diplomacy` rumours by topic; `society_rumours` the engine of the rumours about people, with `society_catalog`, `society_blocks`, `society_people`, `society_factions` |
| `later/` | `--after`: `timeline` moves a settlement on; `people`, `affairs`, `place` the events; `state`, `lines`; `section` what it tells; texts in `texts_people`, `texts_affairs`, `texts_place` |
| `laws/` | `build`; `pieces` laws; `courts` courts, crimes and penalties |
| `legends/` | `build`; `pieces` the format and the six tables; `space` the arithmetic of the skeletons |
| `maps/` | what a map says: `rules`, `places` (households and places in districts), `plans` (buildings), `lore` (prose) |
| `notices/` | `build` the notice board; `kinds`; `pieces` |
| `places/` | `build` notable places; `names`, `traits`, `stories`; `districts` district paragraphs |
| `prose/` | `en`, `es` phrases for the generators; `variants` more phrases per label |
| `society/` | `build` key characters; `family`, `names`; `roles` roles and professions; `work`; `traits`, `wants`, `secrets`; `factions` which factions and who is in them; `faction_kinds` the newer kinds; `relations`; `notables`; `census`, `census_lore`; `constraints`; `lore` the sections |
| `trade/` | `build`; `goods`; `texts`; `prices` market and prices; `items`; `coins` |
| `travel/` | `build` the days, the price and the section; `pieces` |
| `weather/` | `build`; `pieces` |
| `world/` | the Azgaar world: `info`, `economy`, `history`, `around`, `sheet` read the profile; `rules`, `tables` apply it; `lore`, `wordings`, `sheet_lore` tell it; `travel` the journeys of the profile; `run`, `pages`, `state_pages`, `travel_pages`, `export` whole-world runs; `provinces`, `province_texts`, `province_pages` the page of a province; `ties`, `ties_text`, `ties_report` ties between towns |
| `generators/` | one generator for each settlement type |

## Top level

| Module | What |
|---|---|
| `cli`, `__main__`, `interactive`, `web` | entry points: command line and web page |
| `enclave` | `EnclaveGenerator` |
| `models`, `report`, `formatting` | data classes and text reports |
| `i18n`, `translations_es` | languages |
| `dice`, `pickers`, `tables`, `names` | random streams, choices by hash, dice tables, settlement names |
| `city_profile`, `profile_rules`, `coherence` | city profiles and consistency of the result |
| `lore_library`, `lore_blocks`, `name_meaning`, `paths`, `_validate`, `_lazy` | helpers |
