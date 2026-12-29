// The simulator page's controls. The simulation itself is simulate.js.
import * as S from './simulate.js';
import { lines, bars, format, inside } from './charts.js';
const $ = (id) => document.getElementById(id), usd = format.usd, FLIGHTS = 2000;
const base = await (await fetch('data/simulation.json')).json();
const RULES = [['today', 'Today\'s average fares', 'context'], ['fixed', 'One fare the whole time', 'early'], ['ladder', 'A fare for each window', 'middle'], ['seats', 'Fares that follow the seats left', 'late']];
const start = { seats: base.seats, full: Math.round(base.full * 100), late: Math.round(base.mix[2] * 100) };

function reset() { for (const [k, v] of Object.entries(start)) $(k).value = v; $('case').value = 'middle'; }

function run() {
  const c = $('case').value, seats = inside($('seats'), base.seats), untouched = Object.entries(start).every(([k, v]) => +$(k).value === v);
  const full = untouched ? base.full : $('full').value / 100, late = $('late').value / 100, early = base.mix[0] + base.mix[1];
  const mix = untouched ? base.mix : [((1 - late) * base.mix[0]) / early, ((1 - late) * base.mix[1]) / early, late];
  const f = S.flight({ seats, fares: base.fares, buyers: S.setBuyers(seats, base.fares, mix, S.CASES[c], full), sensitivity: S.CASES[c] }), s = S.solve(f);
  const got = S.play(f, { today: S.windowRule(f, s.today.fares), fixed: S.windowRule(f, s.fixed.fares), ladder: S.windowRule(f, s.ladder.fares), seats: S.seatsRule(f, s.seats.prices) }, FLIGHTS);
  const gain = (a, b) => s[a].revenue / s[b].revenue - 1;
  const than = (k) => { const v = gain(k, 'today'); return `${format.pct1(Math.abs(v))} ${v < 0 ? 'less' : 'more'}`; };
  $('answer').textContent = `Next to today's average fares, the best fare for each window earns ${than('ladder')} and following the seats left earns ${than('seats')}. One fare the whole time earns ${than('fixed')}.`;
  bars($('earns'), RULES.map(([k, label, color]) => ({ label, value: s[k].revenue, text: `${usd(s[k].revenue)} a flight`, color })));
  const middle = (x) => { const v = [...x].sort((a, b) => a - b); return `${usd(v[Math.floor(0.1 * v.length)])} to ${usd(v[Math.floor(0.9 * v.length)])}`; };
  const t = document.createElement('table'), head = t.createTHead().insertRow(), body = t.createTBody();
  for (const h of ['How the fare is set', 'Fares', 'Seats sold', 'Flights that sell out', 'Middle 80% of flights']) { const th = document.createElement('th'); th.scope = 'col'; th.textContent = h; if (h[0] === 'H' || h === 'Fares') th.className = 'l'; head.append(th); }
  for (const [k, label] of RULES) {
    const row = body.insertRow(), x = s[k].fares;
    const shown = k === 'fixed' ? usd(x[0]) : x ? `${usd(x[0])}, then ${usd(x[1])}, then ${usd(x[2])}` : 'Changes by day';
    [label, shown, format.pct(s[k].seats / seats), format.pct(got[k].seats.filter((n) => n === seats).length / FLIGHTS), middle(got[k].revenue)].forEach((v, i) => { const td = row.insertCell(); td.textContent = v; if (i < 2) td.className = 'l'; });
  }
  const wrap = document.createElement('div');
  wrap.className = 'scroll';
  wrap.append(t);
  $('details').replaceChildren(wrap);
  // the best fare each day with the seats left on track, well ahead and well behind
  const days = s.seats.prices.length, plan = s.seats.seats, at = (day, k) => Math.max(1, Math.min(seats, Math.round(seats - ((plan * (day + 1)) / days) * k)));
  const pick = Array.from({ length: 38 }, (_, i) => Math.min(days - 1, i * 4 + 2));
  lines($('path'), {
    label: 'The best fare on each day', format: 'usd', low: 0, height: 330, below: 'Days before departure', side: 'Fare each way', labels: pick.map((x) => `${days - 1 - x}`), full: pick.map((x) => (days - 1 - x ? `${days - 1 - x} days before departure` : 'Departure day')),
    series: [['Selling fast', 'late', 1.12], ['On track', 'middle', 1], ['Selling slowly', 'early', 0.7]].map(([name, color, k]) => ({ name, color, values: pick.map((x) => f.grid[s.seats.prices[x][at(x, k)]]) })),
  });
}

let wait;
function changed() { $('full-out').textContent = `${$('full').value}%`; $('late-out').textContent = `${$('late').value}%`; clearTimeout(wait); wait = setTimeout(run, 120); }
for (const id of ['case', 'seats', 'full', 'late']) $(id).addEventListener('input', changed);
$('seats').addEventListener('change', () => { $('seats').value = inside($('seats'), base.seats); });
$('reset').addEventListener('click', () => { reset(); changed(); });
$('settings').addEventListener('submit', (e) => e.preventDefault());
reset();
changed();
