/**
 * Draw a `MapModel` as SVG.
 *
 * Elements are made with `createElementNS`, and every piece of text from the file goes in with
 * `textContent` or `setAttribute`: nothing from the map is ever parsed as markup.
 *
 * Layers go from the ground up: land, fields, greens, the tint of each district, water, roads
 * (with a casing under them), squares, roofs, walls; then, on top, the districts as shapes to
 * point at, and their names.
 */

import { t, word, type Lang } from './i18n';
import type { MapModel } from './mapModel';
import type { BurgDot, PlaceDot } from './worldMap';

const NS = 'http://www.w3.org/2000/svg';
/** Layers drawn twice, a wider line under (the casing: roads' edge, the shore of a river). */
const CASINGS: Partial<Record<string, number>> = { roads: 2.4, rivers: 3 };

function el(name: string, attributes: Record<string, string> = {}): SVGElement {
  const node = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attributes)) node.setAttribute(key, value);
  return node;
}

type DistrictInfo = { name: string; info: { population?: number; type?: string; wealth?: string } };

/** What the card of a district says, as label and value pairs (the name is the card's title). */
export function districtFacts(lang: Lang, district: DistrictInfo): Array<[string, string]> {
  const { population, type, wealth } = district.info;
  const facts: Array<[string, string]> = [];
  if (type !== undefined) facts.push([t(lang, 'districtType'), word(lang, type)]);
  if (wealth !== undefined) facts.push([t(lang, 'districtWealth'), word(lang, wealth)]);
  if (population !== undefined) facts.push([t(lang, 'population'), String(population)]);
  return facts;
}

/** The text of a district on one line, for screen readers: name, population and character. */
export function districtTitle(lang: Lang, district: DistrictInfo): string {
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

function layerGroup(
  id: string,
  paths: Array<{ d: string; width?: number }>,
  extra = 0
): SVGElement {
  const group = el('g', { class: `layer layer-${id}` });
  for (const path of paths) {
    const attributes: Record<string, string> = { d: path.d };
    if (path.width !== undefined) attributes['stroke-width'] = String(path.width + extra);
    group.append(el('path', attributes));
  }
  return group;
}

export function drawMap(model: MapModel, lang: Lang, cityName: string): SVGSVGElement {
  const svg = el('svg', {
    viewBox: model.viewBox,
    role: 'group',
    'aria-label': t(lang, 'mapTitle', { name: cityName }),
    preserveAspectRatio: 'xMidYMid meet',
  }) as SVGSVGElement;

  const tints = el('g', { class: 'district-fills' });
  for (const district of model.districts) {
    tints.append(el('path', { d: district.d, class: `tint tone-${district.tone}` }));
  }

  for (const layer of model.layers) {
    if (layer.id === 'water') svg.append(tints);
    const casing = CASINGS[layer.id];
    if (casing !== undefined) svg.append(layerGroup(`${layer.id}-casing`, layer.paths, casing));
    svg.append(layerGroup(layer.id, layer.paths));
  }
  if (!tints.isConnected) svg.append(tints);

  const districts = el('g', { class: 'districts' });
  for (const district of model.districts) {
    const path = el('path', {
      d: district.d,
      class: `district tone-${district.tone}`,
      tabindex: '0',
      role: 'button',
      'aria-pressed': 'false',
      'aria-label': districtTitle(lang, district).replace(/\n/g, '. '),
      'data-index': String(district.index),
    });
    districts.append(path);
  }
  svg.append(districts);

  // above the districts, so a click on a roof reaches the building and not the district under it
  const hits = el('g', { class: 'building-hits' });
  for (const hit of model.buildingHits) {
    hits.append(
      el('path', { d: hit.d, class: 'building-hit', 'data-building': String(hit.index) })
    );
  }
  svg.append(hits);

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

/** The world map: Azgaar's drawing (or a plain ground), the burgs and the chosen one. */
export interface WorldView {
  width: number;
  height: number;
  /** The address of the image of Azgaar's SVG; without it the dots are the map. */
  image?: string;
  dots: readonly BurgDot[];
  /** The places within a day's travel of the chosen burg. */
  places?: readonly PlaceDot[];
  /** The chosen burg. */
  marker?: { x: number; y: number; name: string };
}

/**
 * A pin stays the same size on screen at every zoom: the pane scales each `g.pin` from its
 * `data-x` and `data-y`, so the shapes inside are in screen pixels.
 */
function pin(x: number, y: number, className: string): SVGElement {
  return el('g', { class: `pin ${className}`, 'data-x': String(x), 'data-y': String(y) });
}

export function drawWorld(view: WorldView, lang: Lang): SVGSVGElement {
  const size = { width: String(view.width), height: String(view.height) };
  const svg = el('svg', {
    viewBox: `0 0 ${view.width} ${view.height}`,
    class: view.image === undefined ? 'world-map simple' : 'world-map',
    role: 'img',
    'aria-label':
      view.marker === undefined
        ? t(lang, 'worldMapTitle')
        : t(lang, 'worldMapChosen', { name: view.marker.name }),
    preserveAspectRatio: 'xMidYMid meet',
  }) as SVGSVGElement;
  svg.append(el('rect', { class: 'world-ground', ...size }));
  // the file's SVG only ever as an image: it runs nothing and loads nothing
  if (view.image !== undefined) svg.append(el('image', { href: view.image, ...size }));
  for (const dot of view.dots) {
    const node = pin(dot.x, dot.y, 'burg-pin');
    node.append(
      el('circle', {
        class: dot.tone === null ? 'burg-dot' : `burg-dot tone-${dot.tone}`,
        r: String((view.image === undefined ? 3.5 : 2.5) * (dot.capital ? 1.6 : 1)),
      })
    );
    svg.append(node);
  }
  for (const place of view.places ?? []) {
    const node = pin(place.x, place.y, 'around-pin');
    node.append(el('circle', { class: 'around-dot', r: '5' }));
    // the name is the file's own: set as text, never as markup
    const title = el('title', {});
    title.textContent = place.name;
    node.append(title);
    svg.append(node);
  }
  if (view.marker !== undefined) {
    const node = pin(view.marker.x, view.marker.y, 'chosen-pin');
    node.append(el('circle', { class: 'chosen-ring', r: '11' }));
    node.append(el('circle', { class: 'chosen-dot', r: '4' }));
    const label = el('text', { class: 'chosen-label', y: '-17' });
    label.textContent = view.marker.name;
    node.append(label);
    svg.append(node);
  }
  return svg;
}
