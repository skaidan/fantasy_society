// ==UserScript==
// @name         Fantasy Society bridge for watabou
// @namespace    https://github.com/skaidan/fantasy-society
// @version      1.0.0
// @description  When the Fantasy Society page opens a watabou city with export=json, hands the JSON export to that page instead of saving a file.
// @match        https://watabou.github.io/city-generator/*
// @run-at       document-start
// @grant        none
// @license      MIT
// ==/UserScript==

/*
 * What it does, and only this:
 *  - it acts only in a tab that the Fantasy Society page opened with window.open(url, NAME), where
 *    NAME is "fantasy-society-bridge|<origin of that page>" and the origin is on a short allowlist;
 *  - watabou's app makes its export with URL.createObjectURL(blob) and a click on an <a download>:
 *    the script remembers the blobs and, at that click, reads the blob as text and posts it to
 *    window.opener, to the exact origin from the name (never "*");
 *  - when the message was sent it skips the file download; in any other case the download is normal.
 * It makes no network request of its own and loads no code.
 */
(function () {
  'use strict';

  var PREFIX = 'fantasy-society-bridge|';
  var MESSAGE_TYPE = 'fantasy-society/watabou-json';
  var MESSAGE_VERSION = 1;
  var MAX_BYTES = 20 * 1024 * 1024;
  var ALLOWED = [
    /^https:\/\/skaidan\.github\.io$/,
    /^http:\/\/localhost:\d{1,5}$/,
    /^http:\/\/127\.0\.0\.1:\d{1,5}$/,
  ];

  /** The origin a window name asks to answer to, or null when the name is not ours or not allowed. */
  function allowedOriginOf(name) {
    if (typeof name !== 'string' || name.indexOf(PREFIX) !== 0) return null;
    var origin = name.slice(PREFIX.length);
    var ok = ALLOWED.some(function (pattern) {
      return pattern.test(origin);
    });
    if (!ok) return null;
    try {
      // the text must be an origin and nothing else
      return new URL(origin).origin === origin ? origin : null;
    } catch (error) {
      return null;
    }
  }

  /** Whether a click on this anchor is a file download the page makes from a blob we know. */
  function isBlobDownload(anchor, blobs) {
    return (
      anchor instanceof HTMLAnchorElement &&
      anchor.hasAttribute('download') &&
      typeof anchor.href === 'string' &&
      anchor.href.indexOf('blob:') === 0 &&
      blobs.has(anchor.href)
    );
  }

  function showNote(text) {
    function put() {
      var note = document.createElement('div');
      note.textContent = text;
      note.setAttribute('role', 'status');
      note.style.cssText =
        'position:fixed;left:50%;top:12px;transform:translateX(-50%);z-index:2147483647;' +
        'background:#222;color:#fff;font:14px sans-serif;padding:8px 14px;border-radius:6px';
      document.body.appendChild(note);
    }
    if (document.body) put();
    else document.addEventListener('DOMContentLoaded', put, { once: true });
  }

  function install(win) {
    var origin = allowedOriginOf(win.name);
    if (origin === null) return;
    var opener = win.opener;
    if (!opener || opener.closed) return;

    var blobs = new Map();
    var sent = false;
    var originalCreate = win.URL.createObjectURL;
    win.URL.createObjectURL = function (object) {
      var url = originalCreate.apply(win.URL, arguments);
      // only a blob that can be the export: not too large, kept until the click
      if (object instanceof Blob && object.size <= MAX_BYTES) blobs.set(url, object);
      return url;
    };

    /** True when the click is taken over (the file is not saved by the browser). */
    function take(anchor, passOn) {
      if (sent || !isBlobDownload(anchor, blobs)) return false;
      var blob = blobs.get(anchor.href);
      var name = anchor.getAttribute('download') || '';
      blob.text().then(function (text) {
        try {
          opener.postMessage(
            {
              type: MESSAGE_TYPE,
              version: MESSAGE_VERSION,
              url: win.location.href,
              name: name,
              text: text,
            },
            origin
          );
          sent = true;
          showNote('Sent to Fantasy Society. You can close this tab.');
          win.setTimeout(function () {
            win.close();
          }, 1500);
        } catch (error) {
          passOn();
        }
      }, passOn);
      return true;
    }

    var originalClick = win.HTMLAnchorElement.prototype.click;
    win.HTMLAnchorElement.prototype.click = function () {
      var anchor = this;
      var args = arguments;
      if (
        take(anchor, function () {
          originalClick.apply(anchor, args);
        })
      )
        return undefined;
      return originalClick.apply(anchor, args);
    };

    var originalDispatch = win.EventTarget.prototype.dispatchEvent;
    win.EventTarget.prototype.dispatchEvent = function (event) {
      var target = this;
      var args = arguments;
      if (
        event &&
        event.type === 'click' &&
        take(target, function () {
          originalDispatch.apply(target, args);
        })
      ) {
        return true;
      }
      return originalDispatch.apply(target, args);
    };
  }

  if (typeof module !== 'undefined' && module.exports) {
    // loaded by the tests of the page, not by a browser: expose the pure parts, run nothing
    module.exports = { allowedOriginOf: allowedOriginOf, PREFIX: PREFIX, MAX_BYTES: MAX_BYTES };
    return;
  }
  install(window);
})();
