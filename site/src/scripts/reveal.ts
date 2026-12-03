// ظهور هادئ للعناصر عند دخولها الشاشة (يُلغى مع prefers-reduced-motion عبر CSS).
const io = new IntersectionObserver(
  (es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }),
  { rootMargin: '0px 0px -8% 0px', threshold: 0.06 },
);
document.querySelectorAll('.reveal').forEach((el) => io.observe(el));
