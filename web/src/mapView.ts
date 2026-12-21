/**
 * The maths of zooming and panning the map. No DOM: the view is a centre and a zoom, and the
 * visible box is always given the aspect of the window it is shown in, so what the maths says is
 * what the screen shows (no letterboxing to account for).
 */

export interface Box {
  x: number;
  y: number;
  w: number;
  h: number;
}

/** Where the view looks: the centre in map units, and how many times closer than the fit. */
export interface ViewState {
  cx: number;
  cy: number;
  zoom: number;
}

export const MIN_ZOOM = 0.85;
export const MAX_ZOOM = 24;

/** A `viewBox` attribute as a box, or null when it is not four finite numbers with a size. */
export function parseBox(text: string): Box | null {
  const parts = text
    .trim()
    .split(/[\s,]+/)
    .map(Number);
  if (parts.length !== 4 || !parts.every(Number.isFinite)) return null;
  const [x, y, w, h] = parts;
  return w > 0 && h > 0 ? { x, y, w, h } : null;
}

export function formatBox(box: Box): string {
  const n = (value: number): string => String(Math.round(value * 100) / 100);
  return `${n(box.x)} ${n(box.y)} ${n(box.w)} ${n(box.h)}`;
}

/** The smallest box of the given aspect (width over height) that holds `bounds`, same centre. */
export function fitBox(bounds: Box, aspect: number): Box {
  const safe = Number.isFinite(aspect) && aspect > 0 ? aspect : bounds.w / bounds.h;
  const w = Math.max(bounds.w, bounds.h * safe);
  const h = w / safe;
  return { x: bounds.x + (bounds.w - w) / 2, y: bounds.y + (bounds.h - h) / 2, w, h };
}

/** The state that shows all of `bounds`. */
export function fitState(bounds: Box): ViewState {
  return { cx: bounds.x + bounds.w / 2, cy: bounds.y + bounds.h / 2, zoom: 1 };
}

/** The state that shows all of `focus` (a part of the bounds) in a window of this aspect. */
export function focusState(bounds: Box, focus: Box, aspect: number): ViewState {
  const zoom = fitBox(bounds, aspect).w / fitBox(focus, aspect).w;
  return clampState(bounds, { cx: focus.x + focus.w / 2, cy: focus.y + focus.h / 2, zoom });
}

/** Keep the zoom in range and the centre inside the bounds. */
export function clampState(bounds: Box, state: ViewState): ViewState {
  const zoom = Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, state.zoom));
  return {
    zoom,
    cx: Math.min(bounds.x + bounds.w, Math.max(bounds.x, state.cx)),
    cy: Math.min(bounds.y + bounds.h, Math.max(bounds.y, state.cy)),
  };
}

/** The box to show for a state, in a window of this aspect. */
export function viewBox(bounds: Box, aspect: number, state: ViewState): Box {
  const fit = fitBox(bounds, aspect);
  const { cx, cy, zoom } = clampState(bounds, state);
  const w = fit.w / zoom;
  const h = fit.h / zoom;
  return { x: cx - w / 2, y: cy - h / 2, w, h };
}

/**
 * Zoom by `factor` keeping the map point under the window fraction (fx, fy) where it is
 * (0, 0 is the top left, 1, 1 the bottom right).
 */
export function zoomAt(
  bounds: Box,
  aspect: number,
  state: ViewState,
  factor: number,
  fx = 0.5,
  fy = 0.5
): ViewState {
  const before = viewBox(bounds, aspect, state);
  const zoom = Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, state.zoom * factor));
  const fit = fitBox(bounds, aspect);
  const w = fit.w / zoom;
  const h = fit.h / zoom;
  const px = before.x + fx * before.w;
  const py = before.y + fy * before.h;
  return clampState(bounds, { zoom, cx: px - (fx - 0.5) * w, cy: py - (fy - 0.5) * h });
}

/** Move the view by fractions of the visible box: positive `dx` shows what is further right. */
export function panBy(
  bounds: Box,
  aspect: number,
  state: ViewState,
  dx: number,
  dy: number
): ViewState {
  const box = viewBox(bounds, aspect, state);
  return clampState(bounds, { ...state, cx: state.cx + dx * box.w, cy: state.cy + dy * box.h });
}
