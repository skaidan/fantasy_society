import { htmlToText } from '../../src/azgaar/htmlText';

const text = (html: string, max = 1500) => htmlToText(html, max);

describe('htmlToText', () => {
  it('gives plain text back unchanged', () => {
    expect(text('The founder built it.')).toBe('The founder built it.');
  });

  it('leaves nothing for nothing', () => {
    expect(htmlToText(undefined, 100)).toBeUndefined();
    expect(text('')).toBeUndefined();
    expect(text('   \n ')).toBeUndefined();
    expect(text('<p></p><br><img src="x.png">')).toBeUndefined();
  });

  it('drops tags and keeps their text, also nested', () => {
    expect(text('<p>A <b>bold <i>and <u>deep</u></i></b> word</p>')).toBe('A bold and deep word');
    expect(text('<a href="https://x.test/?a=1&amp;b=2">a link</a>')).toBe('a link');
    expect(text('x<sub>2</sub> y<sup>3</sup>')).toBe('x2 y3');
  });

  it('turns paragraphs, breaks, headings and list items into lines', () => {
    expect(text('<h3>Title</h3><p>One</p><p>Two<br>Three</p>')).toBe('Title\nOne\nTwo\nThree');
    expect(text('<ul><li>a</li><li>b</li></ul><ol><li>c</li></ol>')).toBe('a\nb\nc');
    expect(text('<div>x</div><hr><blockquote>y</blockquote>')).toBe('x\ny');
    expect(text('<table><tr><td>a</td><td>b</td></tr><tr><td>c</td></tr></table>')).toBe('a b\nc');
  });

  it('collapses white space and drops empty lines', () => {
    expect(text('  a \t b  \n\n\n  c  ')).toBe('a b\nc');
    expect(text('<p>  </p><p>x</p><p></p>')).toBe('x');
  });

  it('decodes entities once, in the text only', () => {
    expect(text('Fish &amp; chips &lt;3 &quot;q&quot; &apos;a&apos; caf&eacute;')).toBe(
      'Fish & chips <3 "q" \'a\' café'
    );
    expect(text('&#65;&#x42;&#x1F600;')).toBe('AB\u{1F600}');
    expect(text('&amp;lt;')).toBe('&lt;');
    expect(text('&lt;script&gt;alert(1)&lt;/script&gt;')).toBe('<script>alert(1)</script>');
    expect(text('a&nbsp;b')).toBe('a b');
  });

  it('keeps an entity it does not know and refuses a bad number', () => {
    expect(text('&unknownentity; &#0; &#xD800; &#99999999;')).toBe('&unknownentity;');
  });

  it('drops script and style with what is inside them', () => {
    expect(text('a<script>alert("x")</script>b')).toBe('ab');
    expect(text('a<SCRIPT type="text/javascript">1<2</SCRIPT >b')).toBe('ab');
    expect(text('a<style>p { color: red }</style>b')).toBe('ab');
    expect(text('<p>one</p><script>evil()</script><p>two</p>')).toBe('one\ntwo');
  });

  it('drops the rest of the note after a script that never closes', () => {
    expect(text('before<script>evil() and then all the rest')).toBe('before');
  });

  it('drops comments, doctypes and instructions', () => {
    expect(text('a<!-- hidden <b>x</b> -->b')).toBe('ab');
    expect(text('a<!-- never closed')).toBe('a');
    expect(text('<!DOCTYPE html>a<?php echo 1 ?>b')).toBe('ab');
    expect(text('a<![CDATA[ x ]]>b')).toBe('ab');
  });

  it('survives broken markup', () => {
    expect(text('1 < 2 and 3 > 2')).toBe('1 < 2 and 3 > 2');
    expect(text('<<<a>>>')).toBe('<<>>');
    expect(text('a <b>unclosed bold')).toBe('a unclosed bold');
    expect(text('</p></div>stray closers')).toBe('stray closers');
    expect(text('text <p class="x')).toBe('text');
    expect(text('a <b title="x>y">bold</b> c')).toBe('a bold c');
    expect(text("a <b title='x>y'>bold</b> c")).toBe('a bold c');
    expect(text('a < b')).toBe('a < b');
    expect(text('x<')).toBe('x<');
  });

  it('never evaluates or follows anything', () => {
    expect(text('<img src=x onerror=alert(1)>hi')).toBe('hi');
    expect(text('<a href="javascript:alert(1)">click</a>')).toBe('click');
    expect(text('<iframe src="https://evil.test"></iframe>safe')).toBe('safe');
    expect(text('<object data="x">inside</object>')).toBe('inside');
  });

  it('removes control characters and the invisible ones that move text', () => {
    expect(text('a\u0000b\u0007c\u001bd\u007fe')).toBe('abcde');
    expect(text('a‮b‪c⁦d​e﻿')).toBe('abcde');
    expect(text('a\u0085b')).toBe('ab');
    expect(text('tab\there')).toBe('tab here');
  });

  it('cuts a long text at a word end, with an ellipsis, at most max characters', () => {
    const words = Array.from({ length: 400 }, (_, i) => `word${i}`).join(' ');
    const out = text(words, 100) as string;
    expect(Array.from(out).length).toBeLessThanOrEqual(100);
    expect(out.endsWith('…')).toBe(true);
    expect(out).toMatch(/word\d+…$/);
    expect(text('short', 100)).toBe('short');
    expect(Array.from(text('x'.repeat(500), 50) as string)).toHaveLength(50);
  });

  it('counts characters, not UTF-16 units', () => {
    const out = text('\u{1F600}'.repeat(300), 40) as string;
    expect(Array.from(out)).toHaveLength(40);
  });

  it('copes with huge input in a bounded time', () => {
    const started = Date.now();
    const huge = '<p>text</p>'.repeat(500_000);
    const out = text(huge, 1500) as string;
    expect(Array.from(out).length).toBeLessThanOrEqual(1500);
    const scripts = text('<script>x</script>'.repeat(8_000) + 'end') as string;
    expect(scripts).toBe('end');
    const quotes = text("<a '".repeat(100_000) + 'tail');
    expect(quotes === undefined || typeof quotes === 'string').toBe(true);
    const lts = text('<'.repeat(300_000));
    expect(lts).toBeDefined();
    expect(Date.now() - started).toBeLessThan(5000);
  });
});
