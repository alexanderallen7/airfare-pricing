// One route: every airline's fares by booking window, from data/routes.json.
import { lines, format } from './charts.js';
const from = document.getElementById('from'), to = document.getElementById('to'), about = document.getElementById('about'), box = document.getElementById('carriers');
const WINDOWS = [['Bought 0 to 21 days ahead', 'late'], ['Bought 22 to 90 days ahead', 'middle'], ['Bought 91 days or more ahead', 'early']];
const NAMES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
let d, near;

const place = (c) => `${d.places[c]} (${c})`;
const option = (c) => new Option(place(c), c);
const byName = (a, b) => d.places[a].localeCompare(d.places[b]) || a.localeCompare(b);

function fill(keep) {
  to.replaceChildren(...[...near.get(from.value)].sort(byName).map(option));
  if (keep && near.get(from.value).has(keep)) to.value = keep;
}

function table(months, x) {
  const t = el('table'), head = t.createTHead().insertRow(), body = t.createTBody(), rows = months.map((m, i) => [`${NAMES[(m % 100) - 1]} ${Math.floor(m / 100)}`, ...x.f.map((f) => (f[i] == null ? '' : format.usd(f[i])))]);
  if (x.c) rows.push([`${NAMES[(d.forecast % 100) - 1]} ${Math.floor(d.forecast / 100)} forecast`, ...x.c.map((c) => (c ? `${format.usd(c[0])} (${format.usd(c[1])} to ${format.usd(c[2])})` : ''))]);
  for (const h of ['Month', '0 to 21 days', '22 to 90 days', '91 days or more']) { const th = el('th', h === 'Month' ? 'l' : '', h); th.scope = 'col'; head.append(th); }
  for (const r of rows) { const tr = body.insertRow(); r.forEach((c, i) => { tr.insertCell().textContent = c; if (!i) tr.cells[0].className = 'l'; }); }
  const wrap = el('div', 'scroll'), details = el('details');
  wrap.append(t);
  details.append(el('summary', '', 'Show the numbers'), wrap);
  return details;
}

function show() {
  const [a, b] = [from.value, to.value].sort(), r = d.routes[`${a}-${b}`];
  history.replaceState(null, '', `#${from.value}-${to.value}`);
  const waiting = d.forecast && !d.months.includes(d.forecast), months = waiting ? [...d.months, d.forecast] : d.months, last = d.months.length - 1;
  const flying = Object.entries(r.x).filter(([, x]) => x.p).sort((x, y) => y[1].p - x[1].p), gone = Object.entries(r.x).filter(([, x]) => !x.p);
  const month = `${NAMES[(d.months[last] % 100) - 1]} ${Math.floor(d.months[last] / 100)}`;
  about.textContent = `${place(from.value)} to ${place(to.value)}${r.m ? `, ${r.m.toLocaleString('en-US')} miles` : ''}. ${flying.length ? `${flying.length} airline${flying.length > 1 ? 's' : ''} had enough tickets to show in ${month}` : `No airline had enough tickets to show in ${month}`}${gone.length ? `. Earlier only: ${gone.map(([k]) => d.names[k]).join(', ')}` : ''}.`;
  const every = Object.values(r.x).flatMap((x) => [...x.f.flat(), ...(x.c || []).filter(Boolean).map((c) => c[0])]).filter((v) => v != null), top = Math.max(...every) * 1.06;
  box.replaceChildren();
  for (const [k, x] of [...flying, ...gone]) {
    const card = el('section'), chart = el('div', 'chart'), bits = [];
    if (x.p) bits.push(`About ${format.int(Math.round(x.p / 100) * 100)} passengers in ${month}.`);
    if (x.n) bits.push(`Average fare in July to September 2026: ${format.usd(x.n[0])}. Normal for a route like this: ${format.usd(x.n[1])}.`);
    card.append(el('h2', '', d.names[k]), el('p', 'quiet', bits.join(' ') || 'No longer enough tickets to show.'), chart);
    box.append(card);
    lines(chart, {
      label: `${d.names[k]} fares, ${a} to ${b}`, format: 'usd', low: 0, high: top, height: 256, side: 'Average fare each way',
      labels: months.map((m) => `${NAMES[(m % 100) - 1].slice(0, 3)} ’${Math.floor(m / 100) % 100}`), full: months.map((m) => `${NAMES[(m % 100) - 1]} ${Math.floor(m / 100)}`),
      series: WINDOWS.map(([name, color], i) => ({ name, color, values: waiting ? [...x.f[i], x.c?.[i]?.[0] ?? null] : x.f[i], open: waiting ? [last + 1] : null })),
    });
    card.append(table(d.months, x));
  }
}

const answer = await fetch('data/routes.json').catch(() => null);
if (!answer?.ok) about.textContent = 'The fares didn\'t load. Reload the page to try again.';
else {
  d = await answer.json();
  near = new Map(Object.keys(d.places).map((c) => [c, new Set()]));
  for (const k of Object.keys(d.routes)) { const [a, b] = k.split('-'); near.get(a).add(b); near.get(b).add(a); }
  from.replaceChildren(...[...near.keys()].filter((c) => near.get(c).size).sort(byName).map(option));
  const go = () => { const [a, b] = decodeURIComponent(location.hash.slice(1)).toUpperCase().split('-'); const ok = near.get(a)?.has(b); from.value = ok ? a : 'ATL'; fill(ok ? b : 'LGA'); show(); };
  from.addEventListener('change', () => { fill(to.value); show(); });
  to.addEventListener('change', show);
  addEventListener('hashchange', go);
  go();
}
