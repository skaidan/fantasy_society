# People at a glance

Every living named person of a settlement has a **look**, a **voice** and a **habit**, so a game
master can play them on the spot. The code is `fantasy_lore/glance/build.py` and the pieces are in
`fantasy_lore/glance/pieces.py`.

## Who

- The key characters (people who rule, keep order, lead worship, run a place or are listened to).
- Every other listed member of their families, children and babies too.
- Every resident of a village census.

The dead (founders, people of legends and of the history) have none. A person listed in several
places (People, Families, Census, a note, a journal entry) has the same three traits in all of them.

## Where they are written

In the text, Markdown and HTML reports a key character has three labelled lines under People,
"Look / Voice / Habit" or "Aspecto / Voz / Manía". A family member or a census resident has one line,
"look; voice; habit", with no sample line, so that a capital or a census stays readable. (A key
character is listed in the census with that line too.) The JSON has a `glance` object with `look`,
`voice` and `habit` (each `en` and `es`) on every person, family member and resident. Obsidian and
Foundry notes of a person have an "At a glance" block, and relatives without a note of their own
carry their line in the list of relatives.

The players' copy keeps the traits: they are what players see. A habit that betrays a secret (some
adult key characters have one, such as watching the door) is replaced there by a harmless one. The
secret itself is never told by the habit.

## How they are made

- **Look**: one of build, face or hair; the clothes; a mark or something they carry. Children and
  babies have pieces of their own.
- **Voice**: one phrase, and for one key character in three a sample line in quotes in the report
  language. No sample line is said twice in a settlement.
- **Habit**: one phrase. Some 30 % of adult key characters have a nervous one instead.

A piece may ask for a gender, an age, wealth (family standing or a rich district), a role, a trade
(read from the occupation), a cold or hot climate (the temperature of an Azgaar cell, else the
land) or the way of life of a culture (naval, nomadic, highland, river, hunting, lake). A piece that
speaks of the person counts three times as much as one that fits anybody. No piece is about body
size, and none draws on the look of a real people.

Every piece of a look says what it occupies (head, hair, eyes, neck, torso, hands, what is carried
and so on), and no look takes two pieces that occupy the same, so nobody wears two hats. Rulers,
nobles and the wealthy never get worn or poor things, and the poor never get fine ones.

Each person draws from a stream of their own (the seed and who they are), after everybody exists,
so no other part of a settlement moves. The least used pieces that fit are drawn first. No two
people of a settlement share a look, a voice or a habit; when the plain voices or habits run out, as
in a large census, a second part is added ("... and nods along to every word").

## Volume and distinctness

Pieces: look 251 (build 21, face 25, hair 22, clothing 65, mark 28, carried 36, and 54 for children
and babies), voices 82 (and 24 for children and babies, 16 second parts), 46 sample lines, habits 104
(and 24 for children and babies, 16 second parts), 20 nervous habits.

Measured over 360 settlements (60 seeds of each type, 8,917 people, no census): no look, voice,
habit or sample line is shared inside any of them. Across them, 7,909 looks are distinct, and 8,853
whole combinations of the three: 122 people (1.4 %) share theirs with somebody of another
settlement. Single phrases do come back elsewhere, as there are far more people than phrases.
