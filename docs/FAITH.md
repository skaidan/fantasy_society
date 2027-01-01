# Faith

Every settlement has a section **Faith** / **La fe**, after "Weather through the year": the faith
here, its tenets, what it forbids, its holy days, its clergy, how it gets along with the people
and the other faiths. The game master also gets a secret and a hook. The code is in
`python/fantasy_lore/faith/`; all the texts are original and name no faith of the real world.

## Where it comes from

| Part | Source |
|---|---|
| Name and deity | the religion of the burg's cell in an Azgaar world; otherwise one of the name patterns, with an invented god. The note of the world is never read |
| Form (folk, organized, cult, heresy) | the world's religion type; otherwise by the kind of settlement (a city or a capital never invents a cult or a heresy) |
| Shape (one god, many, two powers, forebears, spirits, a saint, a teaching) | the world's religion form; otherwise weighted by the kind of place, and by being under the ground |
| Tenets | 3 to 5; a fortification always keeps a soldier's one, an underground place one of its own |
| What it forbids | a law of the faith on the sheet when there is one, otherwise a ban of its own |
| Holy days | 2 to 4, one per season at most: religious festivals of the sheet first, then other festivals, then days of their own; the season is named as the weather names it, and one feast dish or broken fast comes from the food |
| Clergy | the person of the sheet who leads worship (and the ruler of a theocracy); nobody is invented. Organisation by size; without a place of worship nobody holds an office |
| Faith and people | a mood (devout, lukewarm, split, resentful, rival, court) weighted by wealth, crime, government and factions, with signs of it |
| Other faiths | 0 to 2, meeting at a shrine around, in a district or in a house |
| Secret and hook | the hook is tied to a notice, a legend or a faction of the sheet |

Everything random comes from `derived_rng(seed, "faith:<type>")`, after the weather, so no other
part of a seed changes.

## Data and exports

`Settlement.faith` (`models.Faith`, `models.HolyDay`), the JSON field `faith`, a report section in
every format and one note in Obsidian and Foundry. The players' copy has no secret and no hook.

## Adding texts

A row is `conditions || English || Spanish` (`faith/pieces.py` says what a condition is). Spanish
rows must not depend on the gender of a name put in a slot.
