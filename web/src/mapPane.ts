/**
 * The map on the page: zoom, pan, and the card of a district.
 *
 * The drawing comes from `svgView.ts`; the maths of the view is in `mapView.ts` (pure, tested).
 * This file only listens to the mouse, touch and keyboard and moves the SVG `viewBox`.
 * The card is filled with `textContent`: the names come from the file.
 */

import { buildingWord, t, type Lang } from './i18n';
import type { MapDistrict, MapModel } from './mapModel';
import {
  clampState,
  focusState,
  formatBox,
  panBy,
  parseBox,
  viewBox,
  zoomAt,
  type Box,
  type ViewState,
} from './mapView';
import {
  buildPlanCard,
  escapeAction,
  type PlacesByBuilding,
  type PlanCard,
  type PlanIndex,
} from './planCard';
import { districtFacts, drawMap, drawWorld, type WorldView } from './svgView';

/** A tap or click that moves less than this many pixels is not a drag. */
const DRAG_PIXELS = 5;
const ZOOM_STEP = 1.5;
const PAN_STEP = 0.2;
/** How close the view goes to a chosen burg of the world map. */
const BURG_ZOOM = 4;

function byId<T extends HTMLElement>(id: string): T {
  const node = document.getElementById(id);
  if (node === null) throw new Error(`missing element #${id}`);
  return node as T;
}

export interface MapPane {
  /** Draw a model; the view starts fitted. `lang` and `cityName` are for the texts. */
  show(model: MapModel, lang: Lang, cityName: string, plans?: PlanIndex): void;
  /** The places of the lore by building: they get a card line and can be reached with the keyboard. */
  setPlaces(places: PlacesByBuilding): void;
  /** Draw the world map; the view is kept while the map is the same, also after a city map. */
  showWorld(view: WorldView, lang: Lang): void;
  /** Bring a point of the world map to the middle. */
  centerOn(x: number, y: number): void;
  /** A click on the world map: the point, and how many map units a screen pixel is there. */
  onPick(listener: (x: number, y: number, unitsPerPixel: number) => void): void;
  /** Show a message instead of a map. */
  message(text: string, key: string | null): void;
}

export function createMapPane(stage: HTMLElement): MapPane {
  const card = byId<HTMLElement>('district-card');
  const cardName = byId<HTMLElement>('card-name');
  const cardFacts = byId<HTMLElement>('card-facts');
  const bCard = byId<HTMLElement>('building-card');
  const bName = byId<HTMLElement>('building-name');
  const bFacts = byId<HTMLElement>('building-facts');
  const bPlan = byId<HTMLElement>('building-plan');
  const bCredit = byId<HTMLElement>('building-credit');
  const bClose = byId<HTMLButtonElement>('building-close');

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
  let plans: PlanIndex | undefined;
  let places: PlacesByBuilding = new Map();
  /** The building whose card is open. */
  let selectedBuilding: number | null = null;

  const aspect = (): number => {
    const { clientWidth, clientHeight } = stage;
    return clientWidth > 0 && clientHeight > 0 ? clientWidth / clientHeight : bounds.w / bounds.h;
  };

  /** The world map on screen (its image and size), or `null` when a city or a message is. */
  let worldKey: string | null = null;
  /** Where the reader left the world map, to come back to it from a city map. */
  let worldLeft: { key: string; state: ViewState; pristine: boolean } | undefined;
  let pinScale = 0;
  let pick: ((x: number, y: number, unitsPerPixel: number) => void) | undefined;

  const unitsPerPixel = (): number => viewBox(bounds, aspect(), state).w / (stage.clientWidth || 1);

  /** The pins of the world map keep their size on screen. */
  function scalePins(): void {
    const scale = unitsPerPixel();
    if (worldKey === null || svg === undefined || Math.abs(scale - pinScale) < 1e-9) return;
    pinScale = scale;
    for (const pin of svg.querySelectorAll('g.pin')) {
      const { x, y } = (pin as SVGGElement).dataset;
      pin.setAttribute('transform', `translate(${x} ${y}) scale(${scale})`);
    }
  }

  function apply(): void {
    svg?.setAttribute('viewBox', formatBox(viewBox(bounds, aspect(), state)));
    scalePins();
  }

  /** Keep the world map's view before something else is drawn. */
  function leaveWorld(): void {
    if (worldKey !== null) worldLeft = { key: worldKey, state, pristine };
    worldKey = null;
  }

  /** No districts, cards or plans: what the world map and a message have in common. */
  function forgetCity(): void {
    plans = undefined;
    selectedBuilding = null;
    districts = [];
    selected = null;
    hovered = null;
    refreshCard();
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
    refreshBuildingCard();
    if (district === undefined || selectedBuilding !== null) {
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

  function districtNameOf(buildingIndex: number): string | undefined {
    const id = plans?.buildings[buildingIndex]?.districtId;
    return districts.find((d) => `district_${d.index}` === id)?.name;
  }

  function hitPaths(): SVGPathElement[] {
    return svg === undefined
      ? []
      : Array.from(svg.querySelectorAll<SVGPathElement>('path.building-hit'));
  }

  function buildingIndexOf(node: EventTarget | null): number | null {
    if (!(node instanceof Element)) return null;
    const path = node.closest('path.building-hit');
    const text = path?.getAttribute('data-building');
    const index = text === null || text === undefined ? NaN : Number(text);
    return Number.isInteger(index) ? index : null;
  }

  function fillBuildingCard(card: PlanCard): void {
    bName.textContent = card.title;
    bFacts.replaceChildren();
    for (const [label, value] of card.facts) {
      const dt = document.createElement('dt');
      dt.textContent = label;
      const dd = document.createElement('dd');
      dd.textContent = value;
      bFacts.append(dt, dd);
    }
    bPlan.replaceChildren();
    if (card.plan.kind === 'link') {
      const link = document.createElement('a');
      link.href = card.plan.url;
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.textContent = card.plan.text;
      bPlan.append(link);
      bCredit.textContent = card.plan.credit;
      bCredit.hidden = false;
    } else {
      bPlan.textContent = `${t(currentLang, 'noPlan')}: ${card.plan.reason}`;
      bCredit.hidden = true;
    }
  }

  function refreshBuildingCard(): void {
    const card =
      plans !== undefined && selectedBuilding !== null
        ? buildPlanCard(
            currentLang,
            plans,
            selectedBuilding,
            districtNameOf(selectedBuilding),
            places
          )
        : undefined;
    if (card === undefined) {
      selectedBuilding = null;
      bCard.hidden = true;
    } else {
      fillBuildingCard(card);
      bCard.hidden = false;
    }
    for (const hit of hitPaths()) {
      hit.classList.toggle(
        'selected',
        Number(hit.getAttribute('data-building')) === selectedBuilding
      );
    }
  }

  /** The buildings the lore names can be reached with the keyboard; the others by pointer. */
  function markPlaces(): void {
    for (const hit of hitPaths()) {
      const index = Number(hit.getAttribute('data-building'));
      const place = places.get(index);
      if (place === undefined || plans?.buildings[index] === undefined) {
        hit.removeAttribute('tabindex');
        hit.removeAttribute('role');
        hit.removeAttribute('aria-label');
        continue;
      }
      hit.setAttribute('tabindex', '0');
      hit.setAttribute('role', 'button');
      hit.setAttribute(
        'aria-label',
        `${place[currentLang]}. ${buildingWord(currentLang, plans.buildings[index].type)}`
      );
    }
  }

  function selectBuilding(index: number | null, focusCard = false): void {
    selectedBuilding = index;
    if (index !== null) selected = null;
    refreshCard();
    if (index !== null && focusCard) (bPlan.querySelector('a') ?? bClose).focus();
  }

  function closeBuilding(): void {
    const was = selectedBuilding;
    selectBuilding(null);
    // back to the building, when it can take focus (a keyboard user opened it there)
    if (was !== null && bCard.contains(document.activeElement)) {
      hitPaths()
        .find(
          (hit) => Number(hit.getAttribute('data-building')) === was && hit.hasAttribute('tabindex')
        )
        ?.focus();
    }
  }

  function select(index: number | null): void {
    selectedBuilding = null;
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
  bClose.addEventListener('click', closeBuilding);
  // the card sits beside the stage, so Escape on its link or button is heard here
  bCard.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape') return;
    event.preventDefault();
    closeBuilding();
  });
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
    if (worldKey !== null) {
      const [fx, fy] = fraction(event.clientX, event.clientY);
      const box = viewBox(bounds, aspect(), state);
      pick?.(box.x + fx * box.w, box.y + fy * box.h, unitsPerPixel());
      return;
    }
    const building = buildingIndexOf(event.target);
    if (building !== null) {
      selectBuilding(building);
      return;
    }
    const index = indexOf(event.target);
    if (index === null) {
      selected = null;
      selectedBuilding = null;
      refreshCard();
    } else {
      select(index);
    }
  });

  // pointing at a district shows its card (a mouse; a touch uses the tap above)
  stage.addEventListener('pointerover', (event) => {
    if (event.pointerType !== 'mouse') return;
    const building = buildingIndexOf(event.target);
    const id = building === null ? undefined : plans?.buildings[building]?.districtId;
    const over = districts.find((d) => `district_${d.index}` === id);
    // pointing at a roof lights the district under it, as before the roofs could be clicked
    hovered = over?.index ?? indexOf(event.target);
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

  /** Enter or Space: opens the building under the focus, or the district; false when there is none. */
  const activate = (target: EventTarget | null): boolean => {
    const building = buildingIndexOf(target);
    if (building !== null && target instanceof Element && target.hasAttribute('tabindex')) {
      selectBuilding(building, true);
      return true;
    }
    const index = indexOf(target);
    if (index === null) return false;
    select(index);
    return true;
  };

  const escape = (): void => {
    if (
      escapeAction({ building: selectedBuilding !== null, district: selected !== null }) ===
      'close-building'
    ) {
      closeBuilding();
    } else {
      selected = null;
      refreshCard();
    }
  };

  const keyActions = new Map<string, () => void>([
    ['Escape', escape],
    ['+', () => zoomBy(ZOOM_STEP)],
    ['=', () => zoomBy(ZOOM_STEP)],
    ['-', () => zoomBy(1 / ZOOM_STEP)],
    ['_', () => zoomBy(1 / ZOOM_STEP)],
    ['0', fit],
    ['ArrowLeft', () => move(-PAN_STEP, 0)],
    ['ArrowRight', () => move(PAN_STEP, 0)],
    ['ArrowUp', () => move(0, -PAN_STEP)],
    ['ArrowDown', () => move(0, PAN_STEP)],
  ]);

  stage.addEventListener('keydown', (event) => {
    if (svg === undefined || event.altKey || event.ctrlKey || event.metaKey) return;
    if (event.key === 'Enter' || event.key === ' ') {
      if (!activate(event.target)) return;
    } else {
      const action = keyActions.get(event.key);
      if (action === undefined) return;
      action();
    }
    event.preventDefault();
  });

  new ResizeObserver(() => {
    if (pristine && svg !== undefined) state = focusState(bounds, focus, aspect());
    apply();
  }).observe(stage);

  return {
    show(model, lang, cityName, planIndex) {
      const fromWorld = worldKey !== null;
      leaveWorld();
      currentLang = lang;
      const sameMap = planIndex !== undefined && planIndex.buildings === plans?.buildings;
      plans = planIndex;
      if (!sameMap) selectedBuilding = null;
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
      const moved = fromWorld || formatBox(next) !== formatBox(bounds);
      bounds = next;
      focus = home;
      if (moved) {
        pristine = true;
        state = focusState(bounds, focus, aspect());
      }
      apply();
      markPlaces();
      refreshCard();
    },
    setPlaces(next) {
      places = next;
      markPlaces();
      refreshBuildingCard();
    },
    showWorld(view, lang) {
      currentLang = lang;
      const key = `${view.width} ${view.height} ${view.image ?? ''}`;
      const same = key === worldKey;
      worldKey = key;
      forgetCity();
      stage.classList.remove('placeholder');
      stage.removeAttribute('data-i18n');
      svg = drawWorld(view, lang);
      stage.replaceChildren(svg);
      pinScale = 0;
      bounds = { x: 0, y: 0, w: view.width, h: view.height };
      focus = bounds;
      if (!same) {
        const left = worldLeft?.key === key ? worldLeft : undefined;
        pristine = left?.pristine ?? true;
        state = left?.state ?? focusState(bounds, focus, aspect());
      }
      apply();
    },
    centerOn(x, y) {
      if (worldKey === null) return;
      pristine = false;
      state = clampState(bounds, { cx: x, cy: y, zoom: Math.max(state.zoom, BURG_ZOOM) });
      apply();
    },
    onPick(listener) {
      pick = listener;
    },
    message(text, key) {
      leaveWorld();
      svg = undefined;
      forgetCity();
      stage.classList.add('placeholder');
      if (key === null) stage.removeAttribute('data-i18n');
      else stage.dataset.i18n = key;
      stage.textContent = text;
    },
  };
}
