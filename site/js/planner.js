// How many routes and weeks a price test needs. The same code as src/fares/planner.py, and tests/test_browser.py holds the two together.
export const NEED = 1.959963984540054 + 0.8416212335729143;                         // 5% level, 80% of the time

const covariance = (i, j, comes, drift, carry) => comes * (i === j ? 1 : carry ** Math.abs(i - j)) + drift * Math.min(i, j);

function variance(c, comes, drift, carry) {
  let v = 0;
  for (let i = 0; i < c.length; i++) for (let j = 0; j < c.length; j++) v += c[i] * c[j] * covariance(i + 1, j + 1, comes, drift, carry);
  return v;
}

export function designVariance(design, weeks, comes, drift, carry) {
  if (design === 'split') return 4 * variance(Array.from({ length: 2 * weeks }, (_, i) => (i < weeks ? -1 : 1) / weeks), comes, drift, carry);
  return variance(Array.from({ length: weeks }, (_, i) => (i % 2 ? -2 : 2) / weeks), comes, drift, carry);
}

export const routesNeeded = (design, weeks, effect, [comes, drift], carry) =>
  Math.max(2, 2 * Math.ceil((designVariance(design, weeks, comes, drift, carry) * (NEED / effect) ** 2) / 2 - 1e-9));

export const smallest = (design, routes, weeks, [comes, drift], carry) => NEED * Math.sqrt(designVariance(design, weeks, comes, drift, carry) / routes);
