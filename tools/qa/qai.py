import asyncio, json
from playwright.async_api import async_playwright
JS = r'''() => {
  const out = { sw: document.documentElement.scrollWidth, h: document.documentElement.scrollHeight, small: [], over: [], taps: [] };
  const W = innerWidth;
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    if (r.right > W + 1 && !el.closest('.strip,.chips,.nav,.sweep,.pswp,.bg,.sparks,.smoke,.gobo,svg,.lb-thumbs')) out.over.push((el.className && el.className.baseVal === undefined ? el.className : el.tagName) + ' ' + Math.round(r.right));
    const own = [...el.childNodes].some(n => n.nodeType === 3 && /[\u0600-\u06FF]/.test(n.textContent));
    if (own && !el.closest('svg') && parseFloat(cs.fontSize) < 12) out.small.push(el.tagName + '.' + (typeof el.className === 'string' ? el.className.split(' ')[0] : '') + ' ' + cs.fontSize + ' «' + el.textContent.trim().slice(0, 18) + '»');
    if ((el.tagName === 'A' || el.tagName === 'BUTTON') && !el.closest('.pswp,footer .cols')) {
      const pr = getComputedStyle(el, '::after');
      const ext = pr.content !== 'none' && pr.position === 'absolute';
      if (!ext && (r.height < 40 || r.width < 40)) out.taps.push((el.textContent.trim().slice(0, 14) || el.getAttribute('aria-label') || el.tagName) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
    }
  }
  out.small = [...new Set(out.small)].slice(0, 12); out.over = [...new Set(out.over)].slice(0, 8); out.taps = [...new Set(out.taps)].slice(0, 12);
  return out;
}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for path in ['/','/services/','/services/qahwajiin/','/services/kosha-qaat/','/hafl-kamil/','/portfolio/','/partners/','/about/','/faq/','/contact/','/cities/','/cities/jeddah/','/privacy/','/links/','/404.html']:
          for w, h in [(320, 640), (390, 844), (768, 1024), (1440, 900)]:
            pg = await b.new_page(viewport={'width': w, 'height': h})
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)[:120]))
            pg.on('console', lambda m: errs.append(m.text[:120]) if m.type == 'error' else None)
            await pg.goto('http://localhost:4321'+path, wait_until='networkidle')
            # reveal everything (IntersectionObserver content)
            await pg.evaluate('document.querySelectorAll(".rv").forEach(e=>e.classList.add("in"))')
            r = await pg.evaluate(JS)
            print(f"{path} {w}x{h} sw={r['sw']} H={r['h']} errs={errs}")
            if r['over']: print('  OVERFLOW', r['over'])
            if r['small']: print('  SMALL', r['small'])
            if r['taps']: print('  TAPS', r['taps'])
            await pg.close()
        await b.close()
asyncio.run(main())
