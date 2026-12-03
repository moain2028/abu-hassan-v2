// Scroll reveal + small UI toggles. No dependencies.
const io = new IntersectionObserver(
  (entries) => {
    for (const e of entries) {
      if (e.isIntersecting) {
        e.target.classList.add('in');
        io.unobserve(e.target);
      }
    }
  },
  { rootMargin: '0px 0px -6% 0px', threshold: 0.06 },
);
document.querySelectorAll('.rv').forEach((el) => io.observe(el));

// "show more" toggles: <button data-toggle="#id" data-less="..."> removes .collapsed
document.querySelectorAll<HTMLButtonElement>('[data-toggle]').forEach((b) => {
  const target = document.querySelector(b.dataset.toggle!);
  if (!target) return;
  const more = b.textContent;
  b.addEventListener('click', () => {
    const open = target.classList.toggle('collapsed') === false;
    b.textContent = open ? (b.dataset.less ?? 'عرض أقل') : more;
    b.setAttribute('aria-expanded', String(open));
  });
});
