import {
  MAX_ZOOM,
  MIN_ZOOM,
  clampState,
  fitBox,
  focusState,
  fitState,
  formatBox,
  panBy,
  parseBox,
  viewBox,
  zoomAt,
} from '../src/mapView';

const bounds = { x: -100, y: -50, w: 200, h: 100 };

describe('view box maths', () => {
  it('parses a viewBox attribute and refuses nonsense', () => {
    expect(parseBox('-100 -50 200 100')).toEqual(bounds);
    expect(parseBox('0,0,10,5')).toEqual({ x: 0, y: 0, w: 10, h: 5 });
    expect(parseBox('0 0 10')).toBeNull();
    expect(parseBox('0 0 0 5')).toBeNull();
    expect(parseBox('0 0 NaN 5')).toBeNull();
  });

  it('writes a box with at most two decimals', () => {
    expect(formatBox({ x: 1.23456, y: -2, w: 10, h: 5.5 })).toBe('1.23 -2 10 5.5');
  });

  it('fits the bounds to the window aspect, centred', () => {
    // a window twice as wide as tall: the bounds (also 2:1) fit exactly
    expect(fitBox(bounds, 2)).toEqual(bounds);
    // a square window: as wide as the bounds, taller, same centre
    expect(fitBox(bounds, 1)).toEqual({ x: -100, y: -100, w: 200, h: 200 });
    // a very wide window: as tall as the bounds
    expect(fitBox(bounds, 4)).toEqual({ x: -200, y: -50, w: 400, h: 100 });
  });

  it('falls back to the bounds aspect when the window has none yet', () => {
    expect(fitBox(bounds, 0)).toEqual(bounds);
    expect(fitBox(bounds, NaN)).toEqual(bounds);
  });

  it('shows the whole bounds at zoom 1 and half the size at zoom 2', () => {
    expect(viewBox(bounds, 2, fitState(bounds))).toEqual(bounds);
    expect(viewBox(bounds, 2, { cx: 0, cy: 0, zoom: 2 })).toEqual({
      x: -50,
      y: -25,
      w: 100,
      h: 50,
    });
  });

  it('zooms keeping the point under the pointer still', () => {
    const start = fitState(bounds);
    // the pointer at the right edge, middle height: that map point stays at the right edge
    const next = zoomAt(bounds, 2, start, 2, 1, 0.5);
    const box = viewBox(bounds, 2, next);
    expect(box.x + box.w).toBeCloseTo(100);
    expect(box.y + box.h / 2).toBeCloseTo(0);
    expect(box.w).toBeCloseTo(100);
  });

  it('zooms at the centre without moving it', () => {
    const next = zoomAt(bounds, 2, fitState(bounds), 4);
    expect(next).toEqual({ cx: 0, cy: 0, zoom: 4 });
  });

  it('limits the zoom in both directions', () => {
    const state = fitState(bounds);
    expect(zoomAt(bounds, 2, state, 1000).zoom).toBe(MAX_ZOOM);
    expect(zoomAt(bounds, 2, state, 0.0001).zoom).toBe(MIN_ZOOM);
    expect(clampState(bounds, { cx: 0, cy: 0, zoom: 99 }).zoom).toBe(MAX_ZOOM);
  });

  it('pans by fractions of the visible box and keeps the centre on the map', () => {
    const zoomed = { cx: 0, cy: 0, zoom: 2 };
    expect(panBy(bounds, 2, zoomed, 0.5, 0)).toEqual({ cx: 50, cy: 0, zoom: 2 });
    expect(panBy(bounds, 2, zoomed, -0.25, 0.5)).toEqual({ cx: -25, cy: 25, zoom: 2 });
    // far beyond the edge: stopped at the edge
    expect(panBy(bounds, 2, zoomed, 50, -50)).toEqual({ cx: 100, cy: -50, zoom: 2 });
  });

  it('starts on a part of the map: the focus fills the window', () => {
    const focus = { x: -50, y: -25, w: 100, h: 50 };
    const state = focusState(bounds, focus, 2);
    expect(state).toEqual({ cx: 0, cy: 0, zoom: 2 });
    expect(viewBox(bounds, 2, state)).toEqual(focus);
    // a taller window: the focus still fits whole
    const tall = viewBox(bounds, 1, focusState(bounds, focus, 1));
    expect(tall.w).toBeGreaterThanOrEqual(focus.w - 1e-9);
    expect(tall.h).toBeGreaterThanOrEqual(focus.h - 1e-9);
  });
});
