# watabou bridge: a userscript hands the JSON export to the page

Today the page asks the user to open watabou with `export=json`, let watabou save the file and
choose it. With an optional userscript the file never touches the disk: one click, and the JSON
arrives in the page. This is a prototype; see "Open question" before advertising it.

## How watabou's city generator downloads (measured, one headless load)

With `?...&export=json` the app builds the export by itself, a few seconds after loading, with
`URL.createObjectURL(blob)` (a `Blob` of type `application/json`, about 700 KB for a medium city)
and a click on an `<a download="name.json">` that points at that `blob:` URL. The click is made
with `dispatchEvent(new MouseEvent('click'))` on the anchor (not `anchor.click()`); the browser
reports it as a download named after the city. Afterwards the app rewrites its address (the
`export` parameter goes away). The script wraps both ways of clicking, so a change from
`dispatchEvent` to `click()` is covered.

## What the userscript hooks

`web/userscript/fantasy-society-bridge.user.js` (`@match https://watabou.github.io/city-generator/*`,
`@run-at document-start`, `@grant none`: it runs in the page itself, so it can wrap page functions).

1. `URL.createObjectURL`: remembers each `Blob` (up to 20 MB) by its `blob:` URL.
2. `EventTarget.prototype.dispatchEvent` and `HTMLAnchorElement.prototype.click`: a click on an
   anchor that has a `download` attribute and a remembered `blob:` URL is taken over: the blob is read
   as text and posted to `window.opener`; the browser does not save a file.
3. After posting it shows a note ("Sent to Fantasy Society. You can close this tab.") and closes the
   tab 1.5 s later with `window.close()` (a tab opened by a script may close itself; if the browser
   refuses, the note stays). If the post throws, or the blob cannot be read, the original click runs
   and the file is saved as usual.

It makes no request of its own and loads no code.

## The protocol

Page to script, through the tab's name: `window.open(exportUrl, 'fantasy-society-bridge|' +
location.origin)` (no `noopener`: the script needs `window.opener`; a `target=_blank` link sets
`noopener` by default, which is why the button uses `window.open` and the plain link stays as it was).

Script to page, one message:

```json
{ "type": "fantasy-society/watabou-json", "version": 1, "url": "<watabou url>", "name": "<download name>", "text": "<the JSON text>" }
```

## Security checks

Script side (it does nothing at all unless all hold):

- `window.name` starts with `fantasy-society-bridge|` and the rest is exactly an origin on the
  allowlist: `https://skaidan.github.io`, `http://localhost:<port>`, `http://127.0.0.1:<port>`.
- There is a live `window.opener`.
- The post uses that exact origin as `targetOrigin`, never `*`, so a different page that ends up in
  the opener (a navigation of the opener) does not receive the file.
- Only blobs up to 20 MB are remembered.

Page side (`web/src/bridge.ts`): the message is accepted only when `event.origin` is
`https://watabou.github.io`, `event.source` is the window the page opened, `type` and `version` match
and `text` is a non-empty string up to 20 MB. The listener stops after the first accepted message or
after 60 s ("no answer from watabou: is the userscript installed and enabled?"). The text then goes
through the same function as the file input (`setSource`), so it gets the same validation and the same
errors; nothing is evaluated.

What it does not protect against: a malicious page in the allowlist origins (a `localhost` server of
the user) could ask for the data of a watabou tab it opened itself, which is only a watabou map it
could fetch anyway. The JSON is public map data, not a secret.

## Browsers

Chrome and Edge with Tampermonkey or Violentmonkey, and Firefox with the same, should work: the
script uses only standard APIs. Greasemonkey 4 is likely fine but untested. Safari and mobile
browsers are not covered. Only the headless Edge flow was run (`web/tests/bridge-e2e.mjs`, 3 loads of
watabou: the bridge, a tab with no window name, a tab with a name for an origin that is not allowed;
the last two get the normal download and no message). A pop-up blocker can stop `window.open`; the page
then says so in its timeout message. A page opened from `file://` has no origin to answer to, so
the page has to be served over http(s).

The village generator (`/village-generator/`) was not loaded (to spare watabou's site), so whether it
exports the same way is unknown; the script is limited to the city generator and the page only offers
the button for city URLs.

## Fragility

- It depends on how watabou's page builds its download (a `Blob`, `createObjectURL`, an anchor with
  `download`). If watabou changes that (a `data:` URL, `showSaveFilePicker`, a service worker), the
  script silently does nothing and the page times out after 60 s; the manual way still works.
- The script is installed by the user from a link on the page; the page never injects it.
- watabou's own page requests a few other hosts (a CDN, an analytics tag and Azgaar's armoria
  service). The e2e blocks everything that is not watabou or the page, so none of them is reached.

## Open question

This turns watabou's page into a data source for another site through a script the user installs.
Ask its author before advertising it, and drop it if they prefer not.
