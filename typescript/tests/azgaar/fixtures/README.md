# Azgaar fixtures

Small worlds for the tests of `src/azgaar`, trimmed from one world generated with Azgaar's
Fantasy Map Generator 1.162.0 (commit 65c74ff of github.com/Azgaar/Fantasy-Map-Generator), seed
`123456789`, 1536 x 722, `options=default`. Azgaar's licence (MIT, plus a sentence that maps made
with the generator may be used without restriction, commercially too) lets us keep them here.

- `world-full.json`: the Full JSON export, with only the cells of the eight burgs and of the
  water next to them.
- `world-minimal.json`: the Minimal JSON export (no cells at all).
- `world.map`: the `.map` save, plain text (57 records joined by CRLF); only the records the
  reader uses are filled. The base64 and gzip forms are made by the tests.
- `expected-links.json`: the watabou link Azgaar's app wrote for each burg (`FMG.Burgs.getPreview`),
  captured from the live app.

The eight burgs: 1 capital (port, city link with `sea`), 2 city on a river and the coast, 3 city on a
river inland, 20 village, 30 village on water, 94 fort (no link), 69 town on a crossroads, 16 town
that is a port. Data is unchanged except what was left out; the ids of the burgs, the states and the
cells are the world's own (the files are not renumbered).

The files carry the distance unit and scale (km, 2 per map unit). The routes are made by hand, as
the real ones are too large to keep: 900 a road 16, 1, 2; 901 a trail 94, 69; 902 a trail 20, 3;
903 a sea route between the havens of burgs 2 and 30 (only in the Full JSON, the others have no
cells); 904 a trail 2, 94.

`world-1163.map` is not from Azgaar: a few lines made by hand in the shape of a 1.163 `.map` (a
4 x 3 grid, three burgs, two goods, one market, a few deals) for `economy.test.ts`, and
three states, a calendar and five events of the Chronicle for `history.test.ts`, and seven markers and one road for `around.test.ts`.
