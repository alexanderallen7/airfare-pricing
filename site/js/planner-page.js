// The planner page's controls. The sums are in planner.js.
import * as P from './planner.js';
import { lines, bars, format, inside } from './charts.js';
const $ = (id) => document.getElementById(id), int = format.int;
const d = await (await fetch('data/planner.json')).json();
const WEEKS = Array.from({ length: 12 }, (_, i) => 4 + 2 * i);

function run() {
  const x = d.airlines[$('airline').value], dollars = inside($('dollars'), 5), weeks = +$('weeks').value, rho = d.carry[$('carry').value], noise = x.noise.passengers[$('carry').value];
  $('weeks-out').textContent = weeks;
  const drop = (x.sensitivity[$('case').value] * dollars) / x.fare, need = (design, w) => P.routesNeeded(design, w, drop, noise, rho), split = need('split', weeks), swap = need('switch', weeks);
  const has = (n) => (n <= x.routes ? 'it has enough' : 'more than it has');
  $('answer').textContent = `${x.name} would need ${int(swap)} routes for a switchback (${has(swap)}) or ${int(split)} for a plain split (${has(split)}). It has ${int(x.routes)}.`;
  bars($('needs'), [{ label: 'Plain split', value: split, text: int(split), color: 'middle' }, { label: 'Switchback', value: swap, text: int(swap), color: 'late' }, { label: `Routes ${x.name} has`, value: x.routes, text: int(x.routes), color: 'context' }]);
  $('under').textContent = `To find the ${format.pct1(1 - Math.exp(-drop))} drop in passengers a $${dollars} higher price should cause, on an average fare of ${format.usd(x.fare)}. For the plain split, add as many weeks before the test.`;
  const top = Math.max(x.routes, ...WEEKS.map((w) => need('split', w)));
  lines($('curve'), {
    label: 'Routes needed by length of test', format: 'int', low: 0, high: top * 1.05, height: 330, below: 'Weeks the test runs', side: 'Routes needed', labels: WEEKS.map(String), full: WEEKS.map((w) => `${w} weeks`),
    series: [{ name: 'Plain split', color: 'middle', values: WEEKS.map((w) => need('split', w)), dots: true }, { name: 'Switchback', color: 'late', values: WEEKS.map((w) => need('switch', w)), dots: true }, { name: `Routes ${x.name} has`, color: 'context', dash: true, values: WEEKS.map(() => x.routes) }],
  });
}
$('airline').value = 'AA';
for (const id of ['airline', 'dollars', 'weeks', 'case', 'carry']) $(id).addEventListener('input', run);
$('dollars').addEventListener('change', () => { $('dollars').value = inside($('dollars'), 5); });
$('settings').addEventListener('submit', (e) => e.preventDefault());
run();
