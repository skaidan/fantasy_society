/**
 * The sheet that is printed: the map, scaled to the page width, then the report.
 *
 * The report is shown in an iframe, and a browser prints an iframe at the size of its box
 * instead of paging its content. So just before printing the report's own HTML is parsed (parsing
 * runs nothing) and put in `#print-sheet`, which style.css shows only for print; after printing
 * it is removed again. What the page shows (the players' copy, the language) is what is printed,
 * since the source is the iframe's own `srcdoc`.
 */

const FORBIDDEN = 'script, iframe, object, embed, link, base, meta, form';

/** Drop what could run or load: the report is our own, but the sheet takes no risk. */
function scrub(root: Element): void {
  for (const node of root.querySelectorAll(FORBIDDEN)) node.remove();
  for (const node of [root, ...root.querySelectorAll('*')]) {
    for (const name of node.getAttributeNames()) {
      if (name.startsWith('on')) node.removeAttribute(name);
    }
  }
}

/** The map's SVG as it is on screen, for the print: a copy that scales to the page width. */
function mapCopy(stage: HTMLElement): SVGSVGElement | undefined {
  const svg = stage.querySelector('svg');
  if (svg === null) return undefined;
  const copy = svg.cloneNode(true) as SVGSVGElement;
  const box = (copy.getAttribute('viewBox') ?? '').split(/\s+/).map(Number);
  const [, , width, height] = box;
  copy.setAttribute('class', 'print-map');
  copy.removeAttribute('tabindex');
  copy.removeAttribute('width');
  copy.removeAttribute('height');
  if (width !== undefined && height !== undefined && width > 0 && height > 0) {
    // a map as wide as the page, but never taller than a page
    copy.style.aspectRatio = `${width} / ${height}`;
    copy.style.maxHeight = '55vh';
  }
  return copy;
}

/** Remove the sheet, if there is one. */
export function removePrintSheet(): void {
  document.getElementById('print-sheet')?.remove();
}

/**
 * Fill `#print-sheet` from the map stage and the report's HTML. Nothing is added when there is no
 * report yet, so printing an empty page prints an empty page.
 */
export function buildPrintSheet(stage: HTMLElement, reportHtml: string, withMap: boolean): void {
  removePrintSheet();
  if (reportHtml === '') return;
  const parsed = new DOMParser().parseFromString(reportHtml, 'text/html');
  const sheet = document.createElement('div');
  sheet.id = 'print-sheet';
  const map = withMap ? mapCopy(stage) : undefined;
  if (map !== undefined) sheet.append(map);
  const report = document.createElement('div');
  report.className = 'print-report';
  for (const style of parsed.querySelectorAll('style')) {
    // only for print, so that these rules never touch the page on screen
    const copy = document.createElement('style');
    copy.media = 'print';
    copy.textContent = style.textContent;
    report.append(copy);
  }
  const body = document.importNode(parsed.body, true);
  scrub(body);
  report.append(...Array.from(body.childNodes));
  sheet.append(report);
  document.body.append(sheet);
}
