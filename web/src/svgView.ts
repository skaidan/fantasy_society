/**
 * Draw a `MapModel` as SVG.
 *
 * Elements are made with `createElementNS`, and every piece of text from the file goes in with
 * `textContent` or `setAttribute`: nothing from the map is ever parsed as markup.
 */

import { t, word, type Lang } from './i18n';
import type { MapModel } from './mapModel';

const NS = 'http://www.w3.org/2000/svg';

function el(name: string, attributes: Record<string, string> = {}): SVGElement {
  const node = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
  return node;
}

/** The hover text of a district: name, population and character. */
export function districtTitle(
  lang: Lang,
  district: { name: string; info: { population?: number; type?: string; wealth?: string } }
): string {
  const lines = [district.name];
  const { population, type, wealth } = district.info;
  if (population !== undefined) lines.push(`${t(lang, 'population')}: ${population}`);
  if (type !== undefined || wealth !== undefined) {
    const parts: string[] = [];
    if (type !== undefined) parts.push(word(lang, type));
    if (wealth !== undefined) parts.push(`${t(lang, 'wealth')} ${word(lang, wealth)}`);
    lines.push(`${t(lang, 'character')}: ${parts.join(', ')}`);
  }
  return lines.join('\n');
}

export function drawMap(model: MapModel, lang: Lang, cityName: string): SVGSVGElement {
  const svg = el('svg', {
    viewBox: model.viewBox,
    role: 'img',
    'aria-labelledby': 'map-title',
    preserveAspectRatio: 'xMidYMid meet',
  }) as SVGSVGElement;
  const title = el('title', { id: 'map-title' });
  title.textContent = t(lang, 'mapTitle', { name: cityName });
  svg.append(title);

  for (const layer of model.layers) {
    const group = el('g', { class: `layer layer-${layer.id}` });
    for (const path of layer.paths) {
      const attributes: Record<string, string> = { d: path.d };
      if (path.width !== undefined) attributes['stroke-width'] = String(path.width);
      group.append(el('path', attributes));
    }
    svg.append(group);
  }

  const districts = el('g', { class: 'districts' });
  for (const district of model.districts) {
    const path = el('path', { d: district.d, class: `district tone-${district.tone}` });
    const hover = el('title');
    hover.textContent = districtTitle(lang, district);
    path.append(hover);
    districts.append(path);
  }
  svg.append(districts);

  const labels = el('g', { class: 'labels' });
  for (const district of model.districts) {
    if (district.label === null) continue;
    const text = el('text', {
      x: String(district.label.x),
      y: String(district.label.y),
      'font-size': String(Math.round(district.label.fontSize * 10) / 10),
      class: 'district-label',
    });
    text.textContent = district.name;
    labels.append(text);
  }
  svg.append(labels);
  return svg;
}
