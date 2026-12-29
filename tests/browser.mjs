// Prints what the browser's simulator and planner give, for tests/test_browser.py to compare with Python.
import { readFileSync } from 'node:fs';
import * as S from '../site/js/simulate.js';
import * as P from '../site/js/planner.js';

const read = (name) => JSON.parse(readFileSync(new URL(`../results/${name}.json`, import.meta.url)));
const sim = read('simulation'), plan = read('planner'), out = { sim: {}, plan: {}, draws: [] };
for (const [name, c] of Object.entries(sim.cases)) {
  const buyers = S.setBuyers(sim.seats, sim.fares, sim.mix, c.sensitivity, sim.full);
  const f = S.flight({ seats: sim.seats, fares: sim.fares, buyers, sensitivity: c.sensitivity }), s = S.solve(f);
  const got = S.play(f, { today: S.windowRule(f, s.today.fares), fixed: S.windowRule(f, s.fixed.fares), ladder: S.windowRule(f, s.ladder.fares), seats: S.seatsRule(f, s.seats.prices) }, 300);
  out.sim[name] = {
    buyers, prices_sum: s.seats.prices.reduce((t, row) => t + row.reduce((a, b) => a + b, 0), 0),
    rules: Object.fromEntries(['today', 'fixed', 'ladder', 'seats'].map((r) => [r, { revenue: s[r].revenue, seats: s[r].seats, fares: s[r].fares ?? null, flights: [...got[r].revenue], sold: [...got[r].seats] }])),
  };
}
const { dollars, weeks } = plan.example;
for (const [a, x] of Object.entries(plan.airlines)) {
  const drop = (x.sensitivity.middle * dollars) / x.fare;
  out.plan[a] = {};
  for (const [carry, rho] of Object.entries(plan.carry)) for (const design of ['split', 'switch']) for (const w of [4, 7, weeks, 26])
    out.plan[a][`${carry} ${design} ${w}`] = [P.routesNeeded(design, w, drop, x.noise.passengers[carry], rho), P.smallest(design, x.routes, w, x.noise.revenue[carry], rho)];
}
const u = S.draws(3, 20261228);
out.draws = [u(), u(), u()];
console.log(JSON.stringify(out));
