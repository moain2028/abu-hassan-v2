// عارض صور بـ <dialog> أصلي بلا مكتبات (نمط qahwajeen + Diafat-al-Kaif2):
// أي عنصر [data-lb] يفتح الصورة الأكبر من srcset؛ التنقل يشمل الظاهر فقط (بعد الفلترة)، أسهم معكوسة للعربية، سحب للتنقل، Esc/نقر الخلفية يغلق.
const items = () => [...document.querySelectorAll<HTMLElement>('[data-lb]')].filter((el) => el.offsetParent !== null);
let dlg: HTMLDialogElement | null = null;
let idx = 0;

const bigSrc = (el: HTMLElement) => {
  const img = el.querySelector('img');
  if (!img) return '';
  const srcs = [...el.querySelectorAll('source[type="image/webp"]'), img]
    .flatMap((n) => (n.getAttribute('srcset') || '').split(',').map((s) => s.trim().split(/\s+/)))
    .filter((p) => p[0])
    .map(([u, w]) => ({ u, w: parseInt(w) || 0 }))
    .sort((a, b) => b.w - a.w);
  return srcs[0]?.u || img.currentSrc || img.src;
};

function build() {
  dlg = document.createElement('dialog');
  dlg.className = 'lb';
  dlg.setAttribute('aria-label', 'عارض الصور');
  dlg.innerHTML = `<figure><img alt="" /><figcaption></figcaption></figure>
  <button class="lb-x" type="button" aria-label="إغلاق">×</button>
  <button class="lb-n lb-prev" type="button" aria-label="الصورة السابقة">›</button>
  <button class="lb-n lb-next" type="button" aria-label="الصورة التالية">‹</button>`;
  document.body.appendChild(dlg);
  dlg.querySelector('.lb-x')!.addEventListener('click', () => dlg!.close());
  dlg.querySelector('.lb-prev')!.addEventListener('click', () => show(idx - 1));
  dlg.querySelector('.lb-next')!.addEventListener('click', () => show(idx + 1));
  dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg!.close(); });
  dlg.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') show(idx + 1);
    if (e.key === 'ArrowRight') show(idx - 1);
  });
  let x0 = 0;
  dlg.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  dlg.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 50) show(idx + (dx > 0 ? 1 : -1));
  });
}

function show(i: number) {
  const list = items();
  if (!list.length || !dlg) return;
  idx = (i + list.length) % list.length;
  const el = list[idx];
  const img = dlg.querySelector('img')!;
  const src = el.querySelector('img');
  img.src = bigSrc(el);
  img.alt = src?.alt || '';
  dlg.querySelector('figcaption')!.textContent = el.dataset.cap || src?.alt || '';
}

document.addEventListener('click', (e) => {
  const el = (e.target as HTMLElement).closest<HTMLElement>('[data-lb]');
  if (!el) return;
  e.preventDefault();
  if (!dlg) build();
  show(items().indexOf(el));
  dlg!.showModal();
});
document.querySelectorAll<HTMLElement>('[data-lb]').forEach((el) => {
  if (!el.hasAttribute('tabindex') && el.tagName !== 'BUTTON' && el.tagName !== 'A') el.tabIndex = 0;
  el.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); el.click(); } });
});
