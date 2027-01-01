# Laws and punishments

Every settlement says what is forbidden there, who judges and how, what a crime usually costs and
how it really works. The code is `python/fantasy_lore/laws/build.py` (the choice and the section),
`laws/pieces.py` (laws, each with its own reasons) and `laws/courts.py` (courts, evidence, crimes,
punishments and practice).

## Sources, in order of trust

1. **An Azgaar world**: the form of the state (`world.state.form`) decides the government before the
   leadership of the place, `world.religion` gives the deity, and `world.culture_type`,
   `world.features`, `world.people`, `world.capitalOfState` and the sales tax reach the section
   through the tags of the price list and the notes of the trade. Anarchy overrides every other
   government.
2. **The facts of the settlement**: type, leadership, law enforcement, crime rate, wealth,
   districts, worship places, location, factions (public and hidden), the person who upholds the
   law, festivals and the trade notes. A settlement alone works from these.

## Variables

The pieces ask for tokens (`laws.law_tags`): the tags of `prices.price_tags` (land, water, type,
`temple`, `walls`...) and these.

| Token | When |
|---|---|
| `crown`, `lord`, `council`, `republic`, `theocracy`, `anarchy`, `leaderless`, `underworld`, `merchant`, `charismatic`, `autocracy`, `military` | the leadership, and the form of the state of a world |
| `harbour` | a port, a coast or an island |
| `walls`, `fort`, `war` | the walls of the map; a fortification |
| `watch`, `noenf`, `strong`, `sheriff` | law enforcement |
| `lawless`, `quiet` | crime rate above or below the usual |
| `rich`, `poor` | wealth and districts |
| `fac:<kind>` | a public faction of that kind (any faction, in the secrets) |
| `noble`, `hid` | a noble house or faction; a hidden faction |
| `fest`, `deity`, `grove`, `lawman` | a festival, a named deity, a sacred grove, a person who upholds the law |

So there is no temple court without a temple or a theocracy, no harbour law without a port or a
coast, no guild court without a guild, and no magistrate, stocks or gallows under anarchy.

## The section

- **What is forbidden here**: 3 to 6 laws by type, each with a reason written for that law. A note on
  the trade that forbids something (arms to strangers, the holy day, timber, the gates...) is
  always one of them.
- **Who judges, and how**: the court, how evidence works and, half of the time, a second court (the
  guild, the nobles, an appeal...).
- **Fines and sentences**: 4 to 8 crimes, from the petty to the worst, each with one punishment.
  A fine is so many days of a hired hand (the `hand` of the price list): 1 to 3 for a petty crime,
  5 to 12 for a middling one, 30 to 70 for a serious one; a rich place pays a quarter more and a
  lawless one a fifth more. A stolen horse costs 1 to 2 horses, stolen cattle 2 to 3 mules, and no
  fine is above 2.5 horses. Money is shown in the local coins.
- **How it really works**: 1 or 2 lines everyone knows and, at most, one on who is bought. That one
  is secret: it goes to the game master's part ("WHO IS BOUGHT"), and the players' copy (text and
  JSON) leaves it out.

Everything random comes from `derived_rng(seed, "laws")`, a stream of its own.

## Volumes

| Table | Pieces |
|---|---|
| Laws | 113 |
| Reasons, each written for one law | 122 |
| Courts and second courts | 46 |
| Evidence and witnesses | 16 |
| Crimes | 36 |
| Punishments | 50 |
| How it really works (public and secret) | 37 |

## Distinctness

Lists of laws (as a set) over 400 seeds of each type, alone: trading post 394 different, village
399, villa 400, city 400, capital 400, fortification 400. Over 500 synthetic burgs (eight biomes,
with and without coast and river): 498 different.

## Adding pieces

A law is one line, `theme conditions || English || Spanish`, followed by its reasons, one a line,
`+ English || Spanish`. A reason belongs to one law, so it must read well after that law alone;
every law needs at least one. A punishment only meets the crimes it makes sense for: its
conditions ask for the tags of a crime (`crime:theft`, `crime:injury`...). Keep the Spanish free of anything that would need to agree with a faction: faction names
are of either gender and number, so they are never the subject of a sentence.
