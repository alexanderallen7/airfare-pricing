// Line charts and interval charts, drawn as SVG at the width they're given. Every chart also has its numbers in a table.
const NS = 'http://www.w3.org/2000/svg';
const COLOR = { late: '#0b2c8a', middle: '#2f62e0', early: '#8fb3f5', context: '#7a879c', ink: '#101b33', rule: '#d3dbe8', unknown: '#ffd23f', wash: '#eef3fb' };

const make = (tag, attrs, text) => {
  const n = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) if (v != null) n.setAttribute(k, v);
  if (text != null) n.textContent = text;
  return n;
};
const html = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };

export const format = {
  usd: (v) => `${v < 0 ? '-' : ''}$${Math.abs(Math.round(v)).toLocaleString('en-US')}`,
  pct: (v) => `${(v * 100).toFixed(0)}%`,
  pct1: (v) => `${(v * 100).toFixed(1)}%`,
  signed: (v) => { const t = (v * 100).toFixed(1); return `${v >= 0 && t !== '0.0' ? '+' : ''}${t === '-0.0' ? '0.0' : t}%`; },
  signed0: (v) => `${v > 0 ? '+' : ''}${(v * 100).toFixed(0)}%`,
  int: (v) => Math.round(v).toLocaleString('en-US'),
};

function ticks(low, high, want) {
  const raw = (high - low) / want, size = 10 ** Math.floor(Math.log10(raw)), step = [1, 2, 5, 10].map((x) => x * size).find((x) => x >= raw * 0.999);
  const out = [];
  for (let v = Math.ceil(low / step - 1e-9) * step; v <= high + step * 1e-6; v += step) out.push(+v.toFixed(10));
  return out;
}

function key(series) {
  const list = html('ul', 'legend');
  for (const s of series) {
    const li = html('li'), svg = make('svg', { viewBox: '0 0 26 12', 'aria-hidden': 'true' });
    if (s.dot) svg.append(make('circle', { cx: 13, cy: 6, r: 5, fill: COLOR.unknown, stroke: COLOR.ink, 'stroke-width': 1.5 }));
    else svg.append(make('line', { x1: 1, x2: 25, y1: 6, y2: 6, stroke: COLOR[s.color], 'stroke-width': 3, 'stroke-dasharray': s.dash ? '6 4' : null }));
    li.append(svg, s.name);
    list.append(li);
  }
  return list;
}

// The whole number in an input, kept inside its limits. Something that isn't a number counts as the usual value.
export const inside = (input, usual) => { const v = Math.round(parseFloat(input.value)); return Number.isFinite(v) ? Math.max(+input.min, Math.min(+input.max, v)) : usual; };

const redraw = new Map();
const watch = new ResizeObserver((seen) => { for (const x of seen) redraw.get(x.target)?.(); });
function fit(el, draw) {
  let width = 0;
  redraw.set(el, () => { const w = Math.round(el.clientWidth); if (w && w !== width) { width = w; draw(w); } });
  watch.observe(el);
  redraw.get(el)();
}

function tip(el, x, y, rows, width) {
  el.querySelector('.tip')?.remove();
  if (!rows) return;
  const t = html('div', 'tip');
  rows.forEach((r, i) => { const d = html('div'); if (i) d.textContent = r; else d.append(html('b', '', r)); t.append(d); });
  el.append(t);
  const w = t.offsetWidth;
  t.style.left = `${Math.max(0, Math.min(width - w, x + 14 + w > width ? x - w - 14 : x + 14))}px`;
  t.style.top = `${Math.max(0, y)}px`;
}

/* spec: labels, full (long labels for the tooltip), series [{name, color, dash, values, low, high, open}], format, tip, low, high, height, below (what the bottom axis counts), side (what the left axis counts), unknown {at, text}, change {at, text}, legend */
export function lines(el, spec) {
  const f = format[spec.format], ft = format[spec.tip || spec.format], n = spec.labels.length;
  fit(el, (W) => {
    el.replaceChildren();
    const extra = spec.series.some((s) => s.open?.some((i) => s.values[i] != null)) ? [{ name: spec.openName || 'Forecast', dot: true }] : [];
    if (spec.legend !== false) el.append(key([...spec.series, ...extra]));
    const H = spec.height || Math.max(230, Math.min(360, W * 0.42)), m = { l: spec.format === 'usd' ? 46 : 44, r: 14, t: 24 + (spec.side ? 16 : 0), b: 30 + (spec.below ? 20 : 0) };
    const every = spec.series.flatMap((s) => [...s.values, ...(s.low || []), ...(s.high || [])]).filter((v) => v != null);
    let lo = spec.low ?? Math.min(...every), hi = spec.high ?? Math.max(...every);
    const pad = (hi - lo) * 0.06 || 1;
    if (spec.low == null) lo -= pad;
    if (spec.high == null) hi += pad;
    const x = (i) => m.l + ((W - m.l - m.r) * (i + 0.5)) / n, y = (v) => H - m.b - ((H - m.t - m.b) * (v - lo)) / (hi - lo);
    const svg = make('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': spec.label });
    if (spec.unknown) {
      const at = spec.unknown.at, w = (W - m.l - m.r) / n;
      svg.append(make('rect', { x: x(at) - w / 2, y: m.t - 6, width: w * (n - at), height: H - m.b - m.t + 6, fill: COLOR.wash }));
      svg.append(make('text', { x: W - m.r, y: m.t - 11, 'text-anchor': 'end', class: 'strong' }, spec.unknown.text));
    }
    for (const v of ticks(lo, hi, H < 260 ? 4 : 5)) {
      svg.append(make('line', { x1: m.l, x2: W - m.r, y1: y(v), y2: y(v), stroke: v === 0 && lo < 0 ? COLOR.ink : COLOR.rule, 'stroke-width': 1 }));
      svg.append(make('text', { x: m.l - 8, y: y(v) + 4.5, 'text-anchor': 'end' }, f(v)));
    }
    if (spec.change) {
      const at = (x(spec.change.at) + x(spec.change.at - 1)) / 2;
      svg.append(make('line', { x1: at, x2: at, y1: m.t - 6, y2: H - m.b, stroke: COLOR.context, 'stroke-width': 1.5, 'stroke-dasharray': '6 4' }));
      const right = at < W * 0.55;
      svg.append(make('text', { x: at + (right ? 6 : -6), y: m.t - 8, 'text-anchor': right ? 'start' : 'end' }, spec.change.text));
    }
    const widest = Math.max(...spec.labels.map((t) => t.length)) * 7.2 + 14, gap = Math.max(1, Math.ceil(widest / ((W - m.l - m.r) / n)));
    spec.labels.forEach((t, i) => { if ((n - 1 - i) % gap === 0) svg.append(make('text', { x: x(i), y: H - m.b + 22, 'text-anchor': 'middle' }, t)); });
    if (spec.below) svg.append(make('text', { x: m.l + (W - m.l - m.r) / 2, y: H - 6, 'text-anchor': 'middle' }, spec.below));
    if (spec.side) svg.append(make('text', { x: 0, y: 12 }, spec.side));
    for (const s of spec.series) {
      if (s.low) {
        for (let i = 0; i < n; i++) if (s.low[i] != null) svg.append(make('line', { x1: x(i), x2: x(i), y1: y(s.low[i]), y2: y(s.high[i]), stroke: COLOR[s.color], 'stroke-width': 5, opacity: 0.28 }));
      }
      let d = '', on = false;
      s.values.forEach((v, i) => { if (v == null || s.open?.includes(i)) { on = false; return; } d += `${on ? 'L' : 'M'}${x(i).toFixed(1)} ${y(v).toFixed(1)}`; on = true; });
      svg.append(make('path', { d, fill: 'none', stroke: COLOR[s.color], 'stroke-width': 2.5, 'stroke-linejoin': 'round', 'stroke-linecap': 'round', 'stroke-dasharray': s.dash ? '7 5' : null }));
      s.values.forEach((v, i) => {
        if (v == null) return;
        const open = s.open?.includes(i), alone = s.values[i - 1] == null && s.values[i + 1] == null;
        if (open && s.values[i - 1] != null) svg.append(make('line', { x1: x(i - 1), x2: x(i), y1: y(s.values[i - 1]), y2: y(v), stroke: COLOR[s.color], 'stroke-width': 2, 'stroke-dasharray': '2 5', 'stroke-linecap': 'round' }));
        if (open) svg.append(make('circle', { cx: x(i), cy: y(v), r: 6, fill: COLOR.unknown, stroke: COLOR.ink, 'stroke-width': 1.5 }));
        else if (s.dots || alone) svg.append(make('circle', { cx: x(i), cy: y(v), r: 4, fill: COLOR[s.color], stroke: '#fff', 'stroke-width': 2 }));
      });
    }
    const guide = make('line', { y1: m.t - 6, y2: H - m.b, stroke: COLOR.ink, 'stroke-width': 1, visibility: 'hidden' });
    svg.append(guide);
    const move = (ev) => {
      const r = svg.getBoundingClientRect(), i = Math.max(0, Math.min(n - 1, Math.floor((((ev.clientX - r.left) * W) / r.width - m.l) / ((W - m.l - m.r) / n))));
      guide.setAttribute('x1', x(i)); guide.setAttribute('x2', x(i)); guide.setAttribute('visibility', 'visible');
      const rows = spec.series.filter((s) => s.values[i] != null).map((s) => `${s.name}: ${ft(s.values[i])}${s.open?.includes(i) ? ' forecast' : ''}${s.low?.[i] != null ? ` (${ft(s.low[i])} to ${ft(s.high[i])})` : ''}`);
      tip(el, x(i), svg.offsetTop + m.t, rows.length ? [(spec.full || spec.labels)[i], ...rows] : [(spec.full || spec.labels)[i], spec.empty || 'Fewer than 50 tickets'], W);
      const t = el.querySelector('.tip'); if (t) t.style.top = `${r.top - el.getBoundingClientRect().top + m.t}px`;
    };
    const off = () => { guide.setAttribute('visibility', 'hidden'); tip(el); };
    svg.addEventListener('pointermove', move); svg.addEventListener('pointerdown', move); svg.addEventListener('pointerleave', off);
    el.append(svg);
  });
}

/* spec: rows [{label, value, low, high, text, head}], format, label */
export function intervals(el, spec) {
  const f = format[spec.format];
  fit(el, (W) => {
    el.replaceChildren();
    const narrow = W < 560, left = narrow ? 8 : 250, right = 64, step = narrow ? 48 : 34, top = 26;
    const all = spec.rows.filter((r) => r.value != null), reach = [Math.min(0, ...all.map((r) => r.low)), Math.max(0, ...all.map((r) => r.high))];
    const pad = (reach[1] - reach[0]) * 0.05, lo = reach[0] - pad, hi = reach[1] + pad, x = (v) => left + ((W - left - right) * (v - lo)) / (hi - lo);
    const tall = spec.rows.map((r) => (r.value == null ? 34 : step)), H = top + tall.reduce((a, b) => a + b, 0) + 8;
    const svg = make('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': spec.label });
    for (const v of ticks(lo, hi, narrow ? 4 : 7)) {
      svg.append(make('line', { x1: x(v), x2: x(v), y1: top - 4, y2: H - 6, stroke: v === 0 ? COLOR.ink : COLOR.rule, 'stroke-width': v === 0 ? 1.5 : 1 }));
      svg.append(make('text', { x: x(v), y: 14, 'text-anchor': 'middle' }, format.signed0(v)));
    }
    let at = top;
    spec.rows.forEach((r, i) => {
      if (r.value == null) { svg.append(make('text', { x: narrow ? left : 0, y: at + 23, class: 'strong halo' }, r.label)); at += tall[i]; return; }
      const cy = at + (narrow ? 32 : step / 2), clear = !r.note && (r.low > 0 || r.high < 0);
      svg.append(make('text', { x: narrow ? left : 14, y: narrow ? at + 16 : cy + 4.5, class: 'halo' }, r.label));
      svg.append(make('line', { x1: x(r.low), x2: x(r.high), y1: cy, y2: cy, stroke: clear ? COLOR.middle : COLOR.context, 'stroke-width': 3, 'stroke-linecap': 'round' }));
      svg.append(make('circle', { cx: x(r.value), cy, r: 6, fill: clear ? COLOR.middle : '#fff', stroke: clear ? '#fff' : COLOR.context, 'stroke-width': clear ? 1.5 : 2.5 }));
      svg.append(make('text', { x: W, y: cy + 4.5, 'text-anchor': 'end', class: 'strong' }, f(r.value)));
      const hit = make('rect', { x: 0, y: at, width: W, height: step, fill: 'transparent' }), y0 = at;
      const show = () => tip(el, x(r.value), y0 + step, [`${r.head ? `${r.head}: ` : ''}${r.label}`, `${f(r.value)} (95% interval ${f(r.low)} to ${f(r.high)})`, ...(r.note ? [r.note] : [])], W);
      hit.addEventListener('pointermove', show); hit.addEventListener('pointerdown', show); hit.addEventListener('pointerleave', () => tip(el));
      svg.append(hit);
      at += tall[i];
    });
    el.append(svg);
  });
}

export function bars(el, rows) {
  el.className = 'bars';
  const top = Math.max(...rows.map((r) => r.value));
  el.replaceChildren(...rows.flatMap((r) => {
    const name = html('div', '', r.label), bar = html('div', 'bar'), i = document.createElement('i');
    i.style.width = `${(60 * r.value) / top}%`;
    if (r.color) i.style.background = COLOR[r.color];
    bar.append(i, html('span', '', r.text));
    return [name, bar];
  }));
}

export function start() {
  for (const el of document.querySelectorAll('[data-chart]')) {
    const spec = JSON.parse(document.getElementById(el.dataset.spec).textContent);
    ({ lines, intervals })[el.dataset.chart](el, spec);
  }
}
