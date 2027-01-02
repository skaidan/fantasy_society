# Time passes

`--after N` (1 to 8 seasons, 4 is a year) gives the same settlement later: same seed, same map,
same districts and places, moved on. The code is in `python/fantasy_lore/later/`; all the texts are
original. Without the option the output is what it was.

```
fantasy-lore generate -t village -s 5 --after 4
```

In Python, `generate_settlement(..., after=4)` (and `generate_multiple`); in the web bridge,
`web.render(..., after=4)` and `web.export_files(..., after=4)`. Whole-world runs and the web page
do not offer it yet.

## How

The settlement is generated as always and then `later.advance` changes it in place, before the
narrative is written. Season `k` draws from `derived_rng(seed, "later:k")` and from what the
seasons before it left, so the events of `--after 2` are the first of `--after 4`.

The season it is "now" comes from the seed. In an Azgaar world with a calendar, the year is the
calendar's plus the years that passed.

## Events

Each season has a few, by size: village and trading post or fort 1 to 2 (a hamlet may have none),
villa and city 2 to 3, capital 3. A year is at most about a dozen lines.

| Module | Events |
|---|---|
| `people` | births, deaths (age, illness, accident, violence where crime is high, the season's hazard), marriages, departures, relatives who arrive |
| `affairs` | factions gain or lose, alliances and feuds start or end, a faction falls apart or a new one appears; a rumour is resolved or grows worse; notices come down and new ones go up |
| `place` | food prices (once a year, from the weather of the year), a festival that was held, a place around that stops being a danger, a law passed or repealed, a building damaged or repaired |

## The sheet afterwards

- Whoever dies or leaves is taken out of the families, the census, the factions, the relations,
  the rumours, the notices and the festivals. Laws, legends, faith and encounters that named them
  are built again.
- A key character always has a successor with the same office: an adult of the family, else a
  newcomer with a household of their own.
- A family's head goes only when somebody at home can head it and the kinship words stay true.
- Brides and grooms marry the head of another family and move there. Nobody marries kin.
- Everybody is a year older for each year (newborns are as old as their time).

## The section

**Since then** / **Desde entonces** follows the basic information: the season (and year) now and
one line for each event. What lies behind them (who killed, the truth of a rumour or a notice) and
the moves of hidden factions are under "SINCE THEN, BEHIND IT" in the game master's part, which the
players' copy does not have. The JSON has `later` (`docs/JSON_SCHEMA.md`). Markdown, HTML,
Obsidian and Foundry carry the section as any other.
