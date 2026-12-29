import { start } from './charts.js';
start();

// Mark a table that runs off the side, so a phone shows there's more to scroll to.
const edges = (el) => {
  const left = el.scrollWidth - el.clientWidth;
  el.classList.toggle('more-left', left > 1 && el.scrollLeft > 1);
  el.classList.toggle('more-right', left > 1 && el.scrollLeft < left - 1);
};
const watch = new ResizeObserver((seen) => seen.forEach((s) => edges(s.target)));
for (const el of document.querySelectorAll('.scroll')) { watch.observe(el); el.addEventListener('scroll', () => edges(el), { passive: true }); }
