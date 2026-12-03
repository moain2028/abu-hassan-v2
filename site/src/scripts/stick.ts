// Sticky filter bars (.stick): add .stuck while pinned under the header (shadow + rule). One observer per bar, no scroll handler.
document.querySelectorAll<HTMLElement>('.stick').forEach((bar) => {
  const probe = document.createElement('div');
  probe.style.cssText = 'height:1px;margin-bottom:-1px;pointer-events:none';
  bar.before(probe);
  const top = () => parseFloat(getComputedStyle(bar).top) || 0;
  new IntersectionObserver(([e]) => bar.classList.toggle('stuck', !e.isIntersecting && e.boundingClientRect.top < top() + 2),
    { rootMargin: `-${Math.round(top()) + 1}px 0px 0px 0px` }).observe(probe);
});
