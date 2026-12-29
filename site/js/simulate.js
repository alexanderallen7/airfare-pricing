// One flight selling out, at today's average fares and under three ways to set them. The same code as src/fares/simulate.py, and tests/test_browser.py holds the two together.
// This is a simulation: the demand in it is assumed.
export const DAYS = [60, 69, 22];                                                  // on sale: 150 to 91 days ahead, 90 to 22, 21 to 0
export const LEVELS = [[0.7, 0.25], [1.0, 0.5], [1.3, 0.25]];                      // slow, normal and busy flights, and their odds
export const GRID = Array.from({ length: 86 }, (_, i) => 50 + 10 * i);
export const CASES = { low: [0.787, 0.595], middle: [1.3, 0.9], high: [1.743, 1.428] };

export const flight = (o) => ({ grid: GRID, days: DAYS, levels: LEVELS, ...o });
const e = (f, w) => (w === 2 ? f.sensitivity[1] : f.sensitivity[0]);
const share = (f, w, fare) => Math.exp((-e(f, w) * fare) / f.fares[w]);
const shoppers = (f, w) => f.buyers[w] * Math.exp(e(f, w));

function poisson(mean, top) {
  const p = new Float64Array(top + 1);
  p[0] = Math.exp(-mean);
  let sum = p[0];
  for (let k = 1; k <= top; k++) { p[k] = (p[k - 1] * mean) / k; if (k < top) sum += p[k]; }
  p[top] = Math.max(0, 1 - sum);
  return p;
}

export function seatsSold(mean, seats) {
  let p = Math.exp(-mean), below = 0, sold = 0;
  for (let k = 0; k < seats; k++) { below += p; sold += k * p; p *= mean / (k + 1); }
  return sold + seats * (1 - below);
}

export function byWindow(f, fares) {
  const sold = [0, 0, 0];
  for (const [level, odds] of f.levels) {
    let done = 0, mean = 0;
    for (let w = 0; w < 3; w++) {
      mean += level * shoppers(f, w) * share(f, w, fares[w]);
      const now = seatsSold(mean, f.seats);
      sold[w] += odds * (now - done);
      done = now;
    }
  }
  return { revenue: sold[0] * fares[0] + sold[1] * fares[1] + sold[2] * fares[2], seats: sold[0] + sold[1] + sold[2], sold };
}

export function bestFixed(f) {
  let best = -Infinity, at = 0;
  for (const p of f.grid) { const v = byWindow(f, [p, p, p]).revenue; if (v > best) { best = v; at = p; } }
  return [at, at, at];
}

export function bestLadder(f) {
  const g = f.grid, n = g.length;
  const m = [0, 1, 2].map((w) => g.map((p) => shoppers(f, w) * share(f, w, p)));
  const size = Math.trunc(4 * (f.levels[f.levels.length - 1][0] * (m[0][0] + m[1][0] + m[2][0]) + 2));
  const s = Float64Array.from({ length: size }, (_, x) => seatsSold(x / 4, f.seats));
  const read = (x) => { const t = x * 4, i = Math.min(size - 2, Math.floor(t)); return t >= size - 1 ? s[size - 1] : s[i] + (s[i + 1] - s[i]) * (t - i); };
  const found = [];
  for (let i = 0; i < n; i++) for (let j = i; j < n; j++) for (let k = j; k < n; k++) {
    let v = 0;
    for (const [level, odds] of f.levels) {
      const a = level * m[0][i], b = a + level * m[1][j], sa = read(a), sb = read(b);
      v += odds * (g[i] * sa + g[j] * (sb - sa) + g[k] * (read(b + level * m[2][k]) - sb));
    }
    found.push([v, i, j, k]);
  }
  found.sort((x, y) => y[0] - x[0]);
  let best = null, top = -Infinity;
  for (const [, i, j, k] of found.slice(0, 20)) {                                   // the few best are worked out exactly
    const fares = [g[i], g[j], g[k]], v = byWindow(f, fares).revenue;
    const later = best && v === top && (fares[0] - best[0] || fares[1] - best[1] || fares[2] - best[2]) > 0;
    if (v > top || later) { top = v; best = fares; }
  }
  return best;
}

const calendar = (f) => f.days.flatMap((n, w) => Array(n).fill(w));
const reach = (mean) => Math.ceil(mean + 8 * Math.sqrt(mean) + 4);

export function bestBySeats(f) {
  const window = calendar(f), g = f.grid, S = f.seats;
  let value = new Float64Array(S + 1);
  const prices = Array.from({ length: window.length }, () => new Int32Array(S + 1));
  const chances = [0, 1, 2].map((w) => {
    if (!f.days[w]) return null;
    const mean = g.map((p) => (shoppers(f, w) * share(f, w, p)) / f.days[w]), top = reach(mean[0]);
    return mean.map((x) => poisson(x, top));
  });
  for (let d = window.length - 1; d >= 0; d--) {
    const p = chances[window[d]], next = new Float64Array(S + 1);
    for (let n = 0; n <= S; n++) {
      let best = -Infinity, at = 0;
      for (let i = 0; i < g.length; i++) {
        const q = p[i];
        let sold = 0, left = 0;
        for (let k = 0; k < q.length; k++) { const t = k < n ? k : n; sold += q[k] * t; left += q[k] * value[n - t]; }
        const v = g[i] * sold + left;
        if (v > best) { best = v; at = i; }
      }
      prices[d][n] = at;
      next[n] = best;
    }
    value = next;
  }
  return { prices, value: value[S] };
}

export function outcome(f, prices) {
  const window = calendar(f), S = f.seats;
  let revenue = 0, seats = 0;
  for (const [level, odds] of f.levels) {
    let at = new Float64Array(S + 1);
    at[S] = 1;
    window.forEach((w, d) => {
      const now = new Float64Array(S + 1);
      const mean = Array.from({ length: S + 1 }, (_, n) => (level * shoppers(f, w) * share(f, w, f.grid[prices[d][n]])) / f.days[w]);
      const top = reach(Math.max(...mean)), seen = new Map();
      for (let n = 0; n <= S; n++) {
        if (!at[n]) continue;
        const i = prices[d][n];
        if (!seen.has(i)) seen.set(i, poisson(mean[n], top));
        const p = seen.get(i), fare = f.grid[i];
        for (let k = 0; k <= top; k++) { const t = Math.min(k, n); revenue += odds * at[n] * p[k] * t * fare; now[n - t] += at[n] * p[k]; }
      }
      at = now;
    });
    for (let n = 0; n <= S; n++) seats += odds * at[n] * (S - n);
  }
  return { revenue, seats };
}

// mulberry32, one stream for each flight
export function draws(flight, seed) {
  let state = (Math.imul(flight, 2654435761) + seed) >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = Math.imul(state ^ (state >>> 15), state | 1);
    t = (t + Math.imul(t ^ (t >>> 7), t | 61)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// The same random shoppers under every rule. A rule is a function of the day and the seats left that gives the fare in dollars.
export function play(f, rules, flights, seed = 20261228) {
  const names = Object.keys(rules), out = Object.fromEntries(names.map((r) => [r, { revenue: new Float64Array(flights), seats: new Int32Array(flights) }]));
  for (let q = 0; q < flights; q++) {
    const u = draws(q, seed), x = u();
    const level = x < f.levels[0][1] ? f.levels[0][0] : x < f.levels[0][1] + f.levels[1][1] ? f.levels[1][0] : f.levels[2][0];
    const left = names.map(() => f.seats), earned = names.map(() => 0);
    let d = 0;
    for (let w = 0; w < 3; w++) for (let i = 0; i < f.days[w]; i++, d++) {
      const fare = names.map((r, j) => rules[r](d, left[j])), y = u(), mean = (level * shoppers(f, w)) / f.days[w];
      let p = Math.exp(-mean), total = p, k = 0;
      while (y > total && k < 200) { k++; p *= mean / k; total += p; }
      for (let b = 0; b < k; b++) {
        const pays = (-Math.log(1 - u()) * f.fares[w]) / e(f, w);
        for (let j = 0; j < names.length; j++) if (pays >= fare[j] && left[j] > 0) { left[j]--; earned[j] += fare[j]; }
      }
    }
    names.forEach((r, j) => { out[r].revenue[q] = earned[j]; out[r].seats[q] = f.seats - left[j]; });
  }
  return out;
}

export const windowRule = (f, fares) => { const c = calendar(f); return (d) => fares[c[d]]; };
export const seatsRule = (f, prices) => (d, n) => f.grid[prices[d][n]];

export function setBuyers(seats, fares, mix, sensitivity, full) {
  let low = 0, high = 5 * seats, mid = 0;
  for (let i = 0; i < 80; i++) {
    mid = (low + high) / 2;
    const f = flight({ seats, fares, buyers: mix.map((x) => mid * x), sensitivity });
    if (byWindow(f, fares).seats < full * seats) low = mid; else high = mid;
  }
  return mix.map((x) => mid * x);
}

export function solve(f) {
  const fixed = bestFixed(f), ladder = bestLadder(f), { prices } = bestBySeats(f);
  const exact = (fares) => { const x = byWindow(f, fares); return { fares, revenue: x.revenue, seats: x.seats }; };
  return { today: exact(f.fares), fixed: exact(fixed), ladder: exact(ladder), seats: { prices, ...outcome(f, prices) } };
}
