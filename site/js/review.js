// Which rows of the review list to show, and in what order. A row holds its place on each list, or nothing if it isn't on it.
const rows = [...document.querySelectorAll('tbody tr')], body = rows[0].parentNode, airline = document.getElementById('airline'), count = document.getElementById('count');
const buttons = { d: document.getElementById('by-dollars'), p: document.getElementById('by-percent') };
let by = 'd';
function show() {
  let n = 0;
  for (const r of [...rows].sort((a, b) => (a.dataset[by] === '' ? 1e6 : +a.dataset[by]) - (b.dataset[by] === '' ? 1e6 : +b.dataset[by]))) {
    const on = r.dataset[by] !== '' && (!airline.value || r.dataset.a === airline.value);
    r.hidden = !on;
    n += on;
    body.append(r);
  }
  const who = airline.value ? ` at ${airline.selectedOptions[0].text}` : '';
  count.textContent = by === 'p' ? `${n} routes${who || ', 25 at each airline'}, furthest from normal in percent first.` : n === 100 ? 'The 100 routes furthest from normal in dollars, over every airline.' : n ? `${n} of the 100 routes furthest from normal in dollars ${n === 1 ? 'is' : 'are'}${who}.` : `None of the 100 routes furthest from normal in dollars are${who}.`;
}
airline.addEventListener('change', show);
for (const [k, b] of Object.entries(buttons)) b.addEventListener('click', () => { by = k; for (const [j, x] of Object.entries(buttons)) x.setAttribute('aria-pressed', j === k); show(); });
show();
