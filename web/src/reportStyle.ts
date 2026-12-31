/**
 * The look of the report inside the page.
 *
 * The report is the exported HTML, untouched. To show it in the page's colours and type, a
 * stylesheet is added to a copy of it when the `srcdoc` of the iframe is built. The download is
 * never styled: it is the bytes the command line writes.
 */

/** The colours of the page, which the report shares: the same values as `:root` in style.css. */
export const REPORT_COLORS = {
  light: {
    '--sheet': '#fbfcf8',
    '--land': '#dfe5d2',
    '--ink': '#16252b',
    '--muted': '#4a5c63',
    '--head': '#1f5566',
    '--madder': '#a8324a',
    '--rule': '#c5cfbc',
  },
  dark: {
    '--sheet': '#141b1d',
    '--land': '#212c27',
    '--ink': '#e4ece6',
    '--muted': '#a1b3b4',
    '--head': '#8fc1cf',
    '--madder': '#e27d92',
    '--rule': '#2f3d40',
  },
} as const;

const SUBSETS = [
  [
    'latin',
    'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122',
  ],
  [
    'latin-ext',
    'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+2020,U+20A0-20C0',
  ],
] as const;

/** The faces the report uses: `[weight, style]` of Alegreya (files are in fonts/). */
const FACES = [
  [400, 'normal'],
  [400, 'italic'],
  [700, 'normal'],
] as const;

function fontFaces(): string {
  const rules: string[] = [];
  for (const [weight, style] of FACES) {
    for (const [subset, range] of SUBSETS) {
      rules.push(
        `@font-face{font-family:Alegreya;font-style:${style};font-weight:${weight};font-display:swap;` +
          `src:url(fonts/alegreya-${subset}-${weight}-${style}.woff2) format("woff2");unicode-range:${range}}`
      );
    }
  }
  return rules.join('\n');
}

function variables(colors: Record<string, string>): string {
  return Object.entries(colors)
    .map(([name, value]) => `${name}:${value}`)
    .join(';');
}

export const REPORT_STYLE = `
${fontFaces()}
:root{color-scheme:light dark;${variables(REPORT_COLORS.light)}}
@media (prefers-color-scheme:dark){:root{${variables(REPORT_COLORS.dark)}}}
body{font-family:Alegreya,Georgia,serif;font-size:1.125rem;line-height:1.55;color:var(--ink);
  background:var(--sheet);max-width:40rem;margin:0 auto;padding:1.25rem 1.5rem 3rem}
h1{display:none}
h2{font-size:1.3rem;margin:2.2rem 0 .6rem;color:var(--head);border-bottom:1px solid var(--rule)}
article>section:first-of-type h2{margin-top:.4rem}
h3{font-size:1.1rem;margin:1.2rem 0 .2rem}
dl{gap:.15rem 1.25rem}
dt{font-weight:700;color:var(--muted)}
a{color:var(--madder);text-underline-offset:.15em}
dd{min-width:0;overflow-wrap:anywhere}
a:focus-visible{outline:2px solid var(--madder);outline-offset:2px}
section.master{border:0;border-left:4px solid var(--madder);background:var(--land);padding:.2rem 1.1rem;margin:1.4rem 0}
ul{padding-left:1.3rem}
section.notices>ul+ul>li{border-color:var(--rule);border-radius:4px;background:var(--land)}
`;

/** Links of the report open in a new tab: inside the iframe the page's policy blocks them, and the
 * report would be replaced by the browser's error page. */
export const REPORT_BASE = '<base target="_blank">';

/**
 * The page of a burg of a world, for showing in the page: `fantasy-lore world` writes it as a file
 * of a folder, with a link back to the index and links to the nearby burgs' files. Here there is
 * no folder, so those links would open nothing: the back link goes and the others stay as text.
 * The download is never changed.
 */
export function worldReportView(html: string): string {
  return html
    .replace(/<nav class="top">[\s\S]*?<\/nav>\n?/, '')
    .replace(/<a href="(?![a-z][a-z0-9+.-]*:|\/|#)[^"]*">([\s\S]*?)<\/a>/gi, '$1');
}

/** The report's HTML with the page's stylesheet and link target at the end of its `<head>`. */
export function styleReport(html: string): string {
  const style = `${REPORT_BASE}<style>${REPORT_STYLE}</style>`;
  const end = html.search(/<\/head>/i);
  return end === -1 ? `${style}${html}` : `${html.slice(0, end)}${style}${html.slice(end)}`;
}
