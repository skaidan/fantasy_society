# The notice board

Every settlement has a section **Notice board** / **Tablón de anuncios**, after "A short history":
jobs, bounties and requests posted in the place. The code is `notices/build.py`, the kinds are in
`notices/kinds.py` and the rest of the pieces in `notices/pieces.py`; all the text is original. It
draws from `derived_rng(seed, "notices")`, after the history.

## A notice

- A **title**, made from a title pattern and what the notice is about.
- The **text as it is posted**: an opening and a closing in the voice of who posted it (merchant,
  plea, widow, decree, temple, watch, faction, neighbour, tavern, unsigned, scholar, child) around
  one of the texts of its kind.
- **Who posted it**: a key character (linked in Obsidian and Foundry), a member of a family, a
  public faction, a tavern, the authorities, the watch or the temple, or nobody.
- The **reward** in the local money, when there is one, or a payment in kind.
- **Terms**: a deadline or a condition, for about two notices in three.
- For the game master only, some have **what is behind them**.

## How many, and where

| Type | Notices |
|---|---|
| Village | 4 to 5 (a hamlet 4) |
| Trading post, fortification | 4 to 6 |
| Villa | 5 to 6 |
| City, capital | 6 to 8 |

They hang on the temple door, by a tavern, on the market post, at the guardhouse, the gate, the
quay, the post's common room or by a well. A hamlet often has no board: word is passed at the well.
In a theocracy everything goes through the temple: the board is its door, the notices of the
authorities and the watch are in its voice and each one carries its leave.

## Kinds

65 kinds: jobs (escort by road or sea, delivery, guard, labour...), bounties (a criminal, a beast,
deserters, a spy, robbers), requests (find, recover, investigate, a message, a legend's relic, an
ingredient, a late caravan...) and odd ones (a lost cat, a lonely heart, a poem). A board has at
least one of each category, at most two bounties and two odd ones, and no kind twice.

## Conditions

A kind is posted only where its conditions hold (`notices.tags_of`: the tags of the history plus a
few): no sea escort or work on a quay without a port or coast, a late caravan only of a good the
town buys, a legend's relic only with a legend, a rare ingredient only with a tavern, war notices
only when the state of the burg is at war now (the Chronicle of the world), deserters in a war or
at a fort.

A **bounty for a person** is for a crime the laws of the place name (severity 2 or more), and the
criminal is an invented name, none of the people of the place. It is paid by the fine of the crime
(0.8 to 1.6 of it, at least three days' wages, at most a horse and a half).

## Rewards

The units are the day's wage and the price of a horse of the price list:

| Class | Pays |
|---|---|
| errand | 1 to 2 days |
| small | 2 to 5 days |
| job | 5 to 15 days |
| danger | a quarter to 0.7 horses |
| great | 0.7 to 1.5 horses |

Nobody offers more than they can pay (`notices.means`): a poor family 3 days, a common one 12, a
craft one 0.4 horses, a merchant one 1.2, a noble one 2.5; a faction by its wealth and influence; a
poster who cannot pay the least of a class does not post that kind.

## Ties and truths

One or two notices come from a faction's aim or from a rumour. A faction's errand says nothing of
the aim; a hidden faction posts it unsigned. A rumour's notice quotes the rumour. The game
master's part ("BEHIND THE NOTICES" / "LO QUE HAY TRAS LOS ANUNCIOS") says what is behind them and
behind about one in five of the others: the "lost" thing was pawned, the patron lies, the wanted
person is innocent. The players' copy shows the notices and none of that.

## In an Azgaar world

Escorts, messages and envoys go to a burg of `world.nearby` by its road, trail or sea route, and a
war of the burg's state (`world.history`) brings a levy, war supplies, deserters and spies. A burg
with no route to a neighbour posts no escort.

## Output

The section is in the text report, HTML (as small cards), Markdown, Obsidian, Foundry and the pages
of a world. The JSON field is `notices` (see [JSON_SCHEMA.md](JSON_SCHEMA.md)).

## Where they lead

The beast of a bounty and some things to be looked into have their place among those around the
town (see [AROUND.md](AROUND.md)): the notice says "Leads to" with the name of the place.
