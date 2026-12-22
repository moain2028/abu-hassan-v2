// Image viewer — PhotoSwipe v5 (MIT, photoswipe.com): the industry-standard mobile/desktop gallery.
// Why: it computes the exact fit for every viewport (no cropping/overflow on laptops or phones),
// zooms from the tapped thumbnail and back, pinch / double-tap / wheel zoom, swipe, keyboard, focus trap,
// and loads only the responsive candidate it needs.
//
// Contract (no imports needed in pages): any element with [data-lb="group"] that contains an <img> opens the
// gallery of its group. Optional data-cap / data-sub on the trigger = caption lines.
// The library JS (≈54 KB) is loaded on first intent/tap only — never in the initial bundle (LCP/INP).
import 'photoswipe/style.css'; // 7 KB, inlined with the page CSS (Astro inlineStylesheets) — only the JS is lazy
import type PhotoSwipe from 'photoswipe';
import type { SlideData } from 'photoswipe';

type Item = SlideData & { cap: string; sub: string; thumb: string };

/** largest srcset candidate + its pixel width; height keeps the <img> aspect (Astro writes width/height attrs) */
function full(img: HTMLImageElement): { src: string; w: number; h: number } {
  const aw = +(img.getAttribute('width') || img.naturalWidth || 1200);
  const ah = +(img.getAttribute('height') || img.naturalHeight || 900);
  let src = img.currentSrc || img.src, w = img.naturalWidth || aw;
  const set = img.getAttribute('srcset');
  if (set) {
    for (const part of set.split(',')) {
      const [u, d] = part.trim().split(/\s+/);
      const n = parseFloat(d);
      if (d?.endsWith('w') && n >= w) { w = n; src = u; }
    }
  }
  return { src, w, h: Math.round((w * ah) / aw) };
}

function items(group: string): { els: HTMLElement[]; data: Item[] } {
  // loop clones made by strip.ts (inside [data-clone]) are not separate photos
  const els = [...document.querySelectorAll<HTMLElement>(`[data-lb="${CSS.escape(group)}"]`)].filter((e) => e.querySelector('img') && !e.closest('[data-clone]'));
  const data = els.map((el) => {
    const img = el.querySelector('img')!;
    const f = full(img);
    return {
      src: f.src, width: f.w, height: f.h, alt: img.alt,
      msrc: img.currentSrc || img.src, element: el, thumbCropped: true,
      cap: el.dataset.cap || img.alt, sub: el.dataset.sub || '', thumb: img.currentSrc || img.src,
    } as Item;
  });
  return { els, data };
}

let lib: Promise<typeof PhotoSwipe> | null = null;
const load = () => (lib ??= import('photoswipe').then((m) => m.default));

const esc = (s: string) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]!);

async function open(group: string, index: number) {
  const { data } = items(group);
  if (!data.length) return;
  const PS = await load();
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const pswp = new PS({
    dataSource: data,
    index,
    bgOpacity: 0.94,
    showHideAnimationType: reduce ? 'none' : 'zoom',
    showAnimationDuration: 380,
    hideAnimationDuration: 320,
    imageClickAction: 'zoom',
    tapAction: 'toggle-controls',
    doubleTapAction: 'zoom',
    wheelToZoom: true,
    maxZoomLevel: 3,
    preload: [1, 2],
    // reserve room for the top bar and the caption + thumbnails at the bottom — the image is always fully visible
    paddingFn: (vp) => {
      const wide = vp.x >= 900;
      const caption = vp.y <= 480 ? 44 : 94;
      const bottom = caption + (data.length > 1 ? (wide ? 96 : 76) : 18);
      return { top: wide ? 70 : 58, bottom, left: wide ? 84 : 0, right: wide ? 84 : 0 };
    },
    closeTitle: 'إغلاق', zoomTitle: 'تكبير', arrowPrevTitle: 'السابقة', arrowNextTitle: 'التالية',
    errorMsg: 'تعذّر تحميل الصورة',
    mainClass: 'pswp--ks',
  });

  pswp.on('uiRegister', () => {
    pswp.ui!.registerElement({
      name: 'ks-caption', order: 9, isButton: false, appendTo: 'root', html: '',
      onInit: (el, ps) => {
        el.setAttribute('aria-live', 'polite');
        ps.on('change', () => {
          const d = ps.currSlide?.data as Item | undefined;
          el.innerHTML = d ? `<b>${esc(d.cap)}</b>${d.sub ? `<small>${esc(d.sub)}</small>` : ''}` : '';
        });
      },
    });
    if (data.length > 1) {
      pswp.ui!.registerElement({
        name: 'ks-thumbs', order: 10, isButton: false, appendTo: 'root', html: '',
        onInit: (el, ps) => {
          el.setAttribute('role', 'tablist');
          el.innerHTML = data.map((d, i) => `<button type="button" role="tab" aria-label="${esc(d.cap)}" data-i="${i}"><img src="${d.thumb}" alt="" loading="lazy" decoding="async"></button>`).join('');
          el.addEventListener('click', (e) => { const b = (e.target as HTMLElement).closest<HTMLElement>('[data-i]'); if (b) ps.goTo(+b.dataset.i!); });
          ps.on('change', () => {
            el.querySelectorAll<HTMLElement>('button').forEach((b, i) => {
              const on = i === ps.currIndex;
              b.toggleAttribute('aria-current', on); b.setAttribute('aria-selected', String(on));
              if (on) b.scrollIntoView({ inline: 'center', block: 'nearest', behavior: reduce ? 'auto' : 'smooth' });
            });
          });
        },
      });
    }
  });
  pswp.init();
}

document.addEventListener('click', (e) => {
  let el = (e.target as HTMLElement).closest<HTMLElement>('[data-lb]');
  if (!el || e.defaultPrevented) return;
  e.preventDefault();
  // tapped a loop clone → open its original (same data-k inside the same strip)
  const cl = el.closest<HTMLElement>('[data-clone]');
  if (cl) {
    const o = cl.parentElement?.querySelector<HTMLElement>(`:scope > [data-k="${cl.dataset.k}"]:not([data-clone])`);
    const t = o?.matches('[data-lb]') ? o : o?.querySelector<HTMLElement>('[data-lb]');
    if (t) el = t;
  }
  const group = el.dataset.lb || 'all';
  const { els } = items(group);
  open(group, Math.max(0, els.indexOf(el)));
});
document.addEventListener('keydown', (e) => {
  const el = (e.target as HTMLElement).closest?.<HTMLElement>('[data-lb]');
  if (el && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); el.click(); }
});
// keyboard-reachable triggers + warm the library on intent (hover/touch) so the first open is instant
document.querySelectorAll<HTMLElement>('[data-lb]').forEach((el) => {
  if (el.tagName !== 'A' && el.tagName !== 'BUTTON' && !el.hasAttribute('tabindex')) { el.tabIndex = 0; el.setAttribute('role', 'button'); }
  if (!el.getAttribute('aria-label')) el.setAttribute('aria-label', `تكبير: ${el.dataset.cap || el.querySelector('img')?.alt || 'صورة'}`);
  const warm = () => { load(); };
  el.addEventListener('pointerenter', warm, { once: true, passive: true });
  el.addEventListener('touchstart', warm, { once: true, passive: true });
});
