/**
 * The map on the page: zoom, pan, and the card of a district.
 *
 * The drawing comes from `svgView.ts`; the maths of the view is in `mapView.ts` (pure, tested).
 * This file only listens to the mouse, touch and keyboard and moves the SVG `viewBox`.
 * The card is filled with `textContent`: the names come from the file.
 */

import { type Lang } from './i18n';
import type { MapDistrict, MapModel } from './mapModel';
import {
  focusState,
  formatBox,
  panBy,
  parseBox,
  viewBox,
  zoomAt,
  type Box,
  type ViewState,
} from './mapView';
import { districtFacts, drawMap } from './svgView';

/** A tap or click that moves less than this many pixels is not a drag. */
const DRAG_PIXELS = 5;
const ZOOM_STEP = 1.5;
const PAN_STEP = 0.2;

function byId<T extends HTMLElement>(id: string): T {
  const node = document.getElementById(id);
  if (node === null) throw new Error(`missing element #${id}`);
  return node as T;
}

export interface MapPane {
  /** Draw a model; the view starts fitted. `lang` and `cityName` are for the texts. */
  show(model: MapModel, lang: Lang, cityName: string): void;
  /** Show a message instead of a map. */
  message(text: string, key: string | null): void;
}

export function createMapPane(stage: HTMLElement): MapPane {
  const card = byId<HTMLElement>('district-card');
  const cardName = byId<HTMLElement>('card-name');
  const cardFacts = byId<HTMLElement>('card-facts');

  let svg: SVGSVGElement | undefined;
  let bounds: Box = { x: 0, y: 0, w: 1, h: 1 };
  /** Where the view starts and where Fit returns: the settlement, not the farmland. */
  let focus: Box = bounds;
  /** True until the reader moves or zooms: then a resize keeps the settlement framed. */
  let pristine = true;
  let state: ViewState = { cx: 0, cy: 0, zoom: 1 };
  let districts: MapDistrict[] = [];
  let currentLang: Lang = 'en';
  let selected: number | null = null;
  let hovered: number | null = null;

  const aspect = (): number => {
    const { clientWidth, clientHeight } = stage;
    return clientWidth > 0 && clientHeight > 0 ? clientWidth / clientHeight : bounds.w / bounds.h;
  };

  function apply(): void {
    svg?.setAttribute('viewBox', formatBox(viewBox(bounds, aspect(), state)));
  }

  function paths(): SVGPathElement[] {
    return svg === undefined
      ? []
      : Array.from(svg.querySelectorAll<SVGPathElement>('path.district'));
  }

  function indexOf(node: EventTarget | null): number | null {
    if (!(node instanceof Element)) return null;
    const path = node.closest('path.district');
    const index = Number(path?.getAttribute('data-index'));
    return path !== null && path !== undefined && Number.isInteger(index) ? index : null;
  }

  /** The card shows the district under the pointer, or else the selected one. */
  function refreshCard(): void {
    const index = hovered ?? selected;
    const district = districts.find((d) => d.index === index);
    if (district === undefined) {
      card.hidden = true;
    } else {
      cardName.textContent = district.name;
      cardFacts.replaceChildren();
      for (const [label, value] of districtFacts(currentLang, district)) {
        const dt = document.createElement('dt');
        dt.textContent = label;
        const dd = document.createElement('dd');
        dd.textContent = value;
        cardFacts.append(dt, dd);
      }
      card.hidden = false;
    }
    for (const path of paths()) {
      const index = Number(path.getAttribute('data-index'));
      path.classList.toggle('selected', index === selected);
      path.setAttribute('aria-pressed', String(index === selected));
      path.classList.toggle('hovered', index === hovered && index !== selected);
    }
  }

  function select(index: number | null): void {
    selected = index === selected ? null : index;
    refreshCard();
  }

  function zoomBy(factor: number, fx = 0.5, fy = 0.5): void {
    pristine = false;
    state = zoomAt(bounds, aspect(), state, factor, fx, fy);
    apply();
  }

  function move(dx: number, dy: number): void {
    pristine = false;
    state = panBy(bounds, aspect(), state, dx, dy);
    apply();
  }

  function fit(): void {
    pristine = true;
    state = focusState(bounds, focus, aspect());
    apply();
  }

  byId('zoom-in').addEventListener('click', () => zoomBy(ZOOM_STEP));
  byId('zoom-out').addEventListener('click', () => zoomBy(1 / ZOOM_STEP));
  byId('zoom-fit').addEventListener('click', fit);
  byId('card-close').addEventListener('click', () => {
    selected = null;
    hovered = null;
    refreshCard();
  });

  /** Where in the stage a pointer is, as fractions (0 to 1). */
  function fraction(clientX: number, clientY: number): [number, number] {
    const rect = stage.getBoundingClientRect();
    return [(clientX - rect.left) / (rect.width || 1), (clientY - rect.top) / (rect.height || 1)];
  }

  stage.addEventListener(
    'wheel',
    (event) => {
      if (svg === undefined) return;
      event.preventDefault();
      const unit = event.deltaMode === 1 ? 16 : event.deltaMode === 2 ? 400 : 1;
      const [fx, fy] = fraction(event.clientX, event.clientY);
      zoomBy(Math.exp((-event.deltaY * unit) / 400), fx, fy);
    },
    { passive: false }
  );

  // drag with one pointer, pinch with two
  const pointers = new Map<number, { x: number; y: number }>();
  let travelled = 0;
  let pinch = 0;

  function pinchDistance(): number {
    const [a, b] = [...pointers.values()];
    return Math.hypot(a.x - b.x, a.y - b.y);
  }

  stage.addEventListener('pointerdown', (event) => {
    if (svg === undefined || (event.pointerType === 'mouse' && event.button !== 0)) return;
    pointers.set(event.pointerId, { x: event.clientX, y: event.clientY });
    if (pointers.size === 1) travelled = 0;
    if (pointers.size === 2) pinch = pinchDistance();
  });

  stage.addEventListener('pointermove', (event) => {
    const last = pointers.get(event.pointerId);
    if (last === undefined) return;
    const rect = stage.getBoundingClientRect();
    if (pointers.size === 1) {
      travelled += Math.abs(event.clientX - last.x) + Math.abs(event.clientY - last.y);
      if (travelled > DRAG_PIXELS) {
        // capture only once it is a drag, so a tap still reaches the district under it
        if (!stage.hasPointerCapture(event.pointerId)) stage.setPointerCapture(event.pointerId);
        move(
          -(event.clientX - last.x) / (rect.width || 1),
          -(event.clientY - last.y) / (rect.height || 1)
        );
      }
      pointers.set(event.pointerId, { x: event.clientX, y: event.clientY });
    } else if (pointers.size === 2) {
      pointers.set(event.pointerId, { x: event.clientX, y: event.clientY });
      const next = pinchDistance();
      const [a, b] = [...pointers.values()];
      const [fx, fy] = fraction((a.x + b.x) / 2, (a.y + b.y) / 2);
      if (pinch > 0 && next > 0) zoomBy(next / pinch, fx, fy);
      pinch = next;
      travelled = DRAG_PIXELS + 1;
    }
  });

  const release = (event: PointerEvent): void => {
    pointers.delete(event.pointerId);
    pinch = 0;
  };
  stage.addEventListener('pointerup', release);
  stage.addEventListener('pointercancel', release);

  stage.addEventListener('click', (event) => {
    if (svg === undefined) return;
    if (travelled > DRAG_PIXELS) {
      travelled = 0;
      return;
    }
    const index = indexOf(event.target);
    if (index === null) {
      selected = null;
      refreshCard();
    } else {
      select(index);
    }
  });

  // pointing at a district shows its card (a mouse; a touch uses the tap above)
  stage.addEventListener('pointerover', (event) => {
    if (event.pointerType !== 'mouse') return;
    hovered = indexOf(event.target);
    refreshCard();
  });
  stage.addEventListener('pointerleave', (event) => {
    if (event.pointerType !== 'mouse') return;
    hovered = null;
    refreshCard();
  });
  // focusing a district (the keyboard) shows its card too, so every district is reachable
  stage.addEventListener('focusin', (event) => {
    const index = indexOf(event.target);
    if (index === null) return;
    hovered = index;
    refreshCard();
  });
  stage.addEventListener('focusout', () => {
    hovered = null;
    refreshCard();
  });

  stage.addEventListener('keydown', (event) => {
    if (svg === undefined || event.altKey || event.ctrlKey || event.metaKey) return;
    const index = indexOf(event.target);
    switch (event.key) {
      case 'Enter':
      case ' ':
        if (index === null) return;
        select(index);
        break;
      case 'Escape':
        selected = null;
        refreshCard();
        break;
      case '+':
      case '=':
        zoomBy(ZOOM_STEP);
        break;
      case '-':
      case '_':
        zoomBy(1 / ZOOM_STEP);
        break;
      case '0':
        fit();
        break;
      case 'ArrowLeft':
        move(-PAN_STEP, 0);
        break;
      case 'ArrowRight':
        move(PAN_STEP, 0);
        break;
      case 'ArrowUp':
        move(0, -PAN_STEP);
        break;
      case 'ArrowDown':
        move(0, PAN_STEP);
        break;
      default:
        return;
    }
    event.preventDefault();
  });

  new ResizeObserver(() => {
    if (pristine && svg !== undefined) state = focusState(bounds, focus, aspect());
    apply();
  }).observe(stage);

  return {
    show(model, lang, cityName) {
      currentLang = lang;
      districts = model.districts;
      selected = null;
      hovered = null;
      stage.classList.remove('placeholder');
      stage.removeAttribute('data-i18n');
      svg = drawMap(model, lang, cityName);
      stage.replaceChildren(svg);
      const next = parseBox(model.viewBox) ?? { x: 0, y: 0, w: 100, h: 100 };
      // the same map redrawn (a new language): keep the view where the reader left it
      const home = parseBox(model.focus) ?? next;
      const moved = formatBox(next) !== formatBox(bounds);
      bounds = next;
      focus = home;
      if (moved) {
        pristine = true;
        state = focusState(bounds, focus, aspect());
      }
      apply();
      refreshCard();
    },
    message(text, key) {
      svg = undefined;
      districts = [];
      selected = null;
      hovered = null;
      refreshCard();
      stage.classList.add('placeholder');
      if (key === null) stage.removeAttribute('data-i18n');
      else stage.dataset.i18n = key;
      stage.textContent = text;
    },
  };
}
