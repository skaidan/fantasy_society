import { readFileSync } from 'fs';
import { join } from 'path';
import {
  REPORT_BASE,
  REPORT_COLORS,
  REPORT_STYLE,
  styleReport,
  worldReportView,
} from '../src/reportStyle';

const css = readFileSync(join(__dirname, '..', 'style.css'), 'utf-8');

describe('report style', () => {
  it('adds the stylesheet once, at the end of the head, and changes nothing else', () => {
    const html =
      '<!DOCTYPE html>\n<html><head><title>x</title><style>a{}</style></head><body>b</body></html>';
    const styled = styleReport(html);
    expect(styled.split('<style>').length).toBe(3);
    expect(styled.replace(`${REPORT_BASE}<style>${REPORT_STYLE}</style>`, '')).toBe(html);
    expect(styled.indexOf(REPORT_STYLE)).toBeGreaterThan(styled.indexOf('a{}'));
  });

  it('opens links in a new tab, from a sandbox that runs no scripts', () => {
    const page = readFileSync(join(__dirname, '..', 'index.html'), 'utf-8');
    const sandbox = /<iframe\s+id="report"\s+sandbox="([^"]*)"/.exec(page)?.[1]?.split(' ');
    expect(sandbox).toEqual(['allow-popups', 'allow-popups-to-escape-sandbox']);
    expect(styleReport('<html><head></head><body></body></html>')).toContain(
      '<base target="_blank">'
    );
  });

  it('still styles a document without a head', () => {
    expect(styleReport('<p>x</p>').endsWith('<p>x</p>')).toBe(true);
    expect(styleReport('<p>x</p>')).toContain(REPORT_STYLE);
  });

  it('uses the colours of the page, light and dark', () => {
    const [light, dark] = [
      css.indexOf(':root {'),
      css.indexOf('@media (prefers-color-scheme: dark)'),
    ];
    expect(light).toBeGreaterThan(-1);
    expect(dark).toBeGreaterThan(light);
    const lightCss = css.slice(light, dark);
    const darkCss = css.slice(dark, css.indexOf('}\n}', dark));
    for (const [name, value] of Object.entries(REPORT_COLORS.light)) {
      expect(lightCss).toContain(`${name}: ${value};`);
    }
    for (const [name, value] of Object.entries(REPORT_COLORS.dark)) {
      expect(darkCss).toContain(`${name}: ${value};`);
    }
  });

  it('only asks for font files that the page ships', () => {
    for (const [, file] of REPORT_STYLE.matchAll(/url\((fonts\/[\w-]+\.woff2)\)/g)) {
      expect(css).toContain(`url('${file}')`);
    }
  });
});

describe('the page of a burg of a world, for the page', () => {
  const page = [
    '<body>',
    '<nav class="top"><a href="index.html">Back to the index</a></nav>',
    '<article>Lore <a href="https://watabou.github.io/x?a=1">outside</a> <a href="#top">up</a></article>',
    '<nav class="nearby"><h2>Nearby</h2><ul><li><a href="2-ad-ostia.html">Ad Ostia</a> (5 km north)</li></ul></nav>',
    '</body>',
  ].join('\n');

  it('drops the link to the index and turns the links to other files into text', () => {
    const view = worldReportView(page);
    expect(view).not.toContain('index.html');
    expect(view).not.toContain('2-ad-ostia.html');
    expect(view).toContain('<li>Ad Ostia (5 km north)</li>');
  });

  it('keeps the links that go somewhere', () => {
    const view = worldReportView(page);
    expect(view).toContain('<a href="https://watabou.github.io/x?a=1">outside</a>');
    expect(view).toContain('<a href="#top">up</a>');
  });
});
