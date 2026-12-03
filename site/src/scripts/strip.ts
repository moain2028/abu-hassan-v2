// Horizontal strips that drift slowly on their own AND can be dragged/swiped (owner request; Keif v7 «Strip» pattern).
// Every child is cloned once before and once after → an endless loop in both directions without jumps.
// Pauses on: mouse hover · touch · strip off-screen · hidden tab · prefers-reduced-motion. Starts in idle time
// (never competes with the LCP or the dallah video). No layout reads per frame: the loop width is measured once
// (and on resize); the user's own scrolling is captured from the scroll event.
// Lightbox: clones keep data-lb but carry data-clone; lightbox.ts maps a clone tap to its original (data-k).

const SPEED = 0.022; // px per ms ≈ 22 px/s — slow, readable

function loop(el: HTMLElement) {
  const kids = [...el.children].filter((k) => !(k as HTMLElement).dataset.clone) as HTMLElement[];
  if (kids.length < 3) return;
  kids.forEach((k, i) => (k.dataset.k = String(i)));
  const rtl = getComputedStyle(el).direction === 'rtl';
  const clone = (k: HTMLElement) => {
    const c = k.cloneNode(true) as HTMLElement;
    c.dataset.clone = '1';
    c.setAttribute('aria-hidden', 'true');
    c.querySelectorAll('img').forEach((i) => { i.loading = 'lazy'; i.decoding = 'async'; i.removeAttribute('fetchpriority'); });
    c.querySelectorAll('[id]').forEach((n) => n.removeAttribute('id'));
    if (c.matches('a,[tabindex]')) c.tabIndex = -1;
    c.querySelectorAll<HTMLElement>('a,button,[tabindex]').forEach((n) => (n.tabIndex = -1));
    return c;
  };
  kids.map(clone).forEach((c) => el.insertBefore(c, kids[0]));
  kids.map(clone).forEach((c) => el.appendChild(c));
  el.classList.add('auto');

  const pos = () => Math.abs(el.scrollLeft);
  const setPos = (v: number) => { el.scrollLeft = rtl ? -v : v; };
  let w = 0, x = 0;
  const measure = () => { w = Math.abs(kids[0].offsetLeft - (el.firstElementChild as HTMLElement).offsetLeft); };
  measure(); x = w; setPos(x);
  new ResizeObserver(() => { const b = w; measure(); if (b && w && b !== w) { x = (x / b) * w; setPos(Math.round(x)); } }).observe(el);

  let paused = false, seen = false, hold = 0, last = 0, dragging = false, ours = false, raf = 0;
  const norm = () => { if (!w) return; if (x >= w * 1.5) x -= w; else if (x < w * 0.5) x += w; };
  const tick = (t: number) => {
    if (!seen || document.hidden) { raf = 0; last = 0; return; }   // sleeps off-screen: no frame callbacks at all
    if (!paused && !dragging && t > hold && w) {
      x += Math.min(48, t - (last || t)) * SPEED; norm(); ours = true; setPos(Math.round(x));
    }
    last = t; raf = requestAnimationFrame(tick);
  };
  const wake = () => { if (seen && !document.hidden && !raf) raf = requestAnimationFrame(tick); };
  document.addEventListener('visibilitychange', wake);
  const rest = (ms: number) => { hold = performance.now() + ms; };

  el.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') paused = true; });
  el.addEventListener('pointerleave', () => { paused = false; rest(600); });
  el.addEventListener('touchstart', () => { paused = true; }, { passive: true });
  el.addEventListener('touchend', () => { paused = false; rest(2600); }, { passive: true });
  el.addEventListener('scroll', () => { if (ours) { ours = false; return; } x = pos(); const b = x; norm(); if (b !== x) setPos(Math.round(x)); }, { passive: true });
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; wake(); }, { threshold: 0.05 }).observe(el);

  // mouse drag on desktop (touch already scrolls natively)
  let sx = 0, sp = 0, moved = 0;
  el.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' || e.button !== 0) return; dragging = true; moved = 0; sx = e.clientX; sp = pos(); el.classList.add('drag'); });
  el.addEventListener('pointermove', (e) => { if (!dragging) return; const d = rtl ? sx - e.clientX : e.clientX - sx; moved = Math.max(moved, Math.abs(d)); setPos(sp + d); });
  const end = () => { if (!dragging) return; dragging = false; el.classList.remove('drag'); rest(1800); };
  el.addEventListener('pointerup', end); el.addEventListener('pointercancel', end); addEventListener('pointerup', end);
  // a drag must not open the lightbox / follow a link
  el.addEventListener('click', (e) => { if (moved > 6) { e.preventDefault(); e.stopPropagation(); moved = 0; } }, true);
  el.addEventListener('dragstart', (e) => e.preventDefault());
}

if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const go = () => document.querySelectorAll<HTMLElement>('.strip[data-auto]').forEach(loop);
  const idle = () => ('requestIdleCallback' in window ? requestIdleCallback(go, { timeout: 2500 }) : setTimeout(go, 1200));
  document.readyState === 'complete' ? idle() : addEventListener('load', idle, { once: true });
}
