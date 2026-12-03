import sys, json, asyncio
from playwright.async_api import async_playwright
import os
SITES = [(n,u) for n,u in [("keif","https://keifaldiafa.com/"),("keif-dammam","https://keifaldiafa.com/qahwajiin-dammam"),("asoul","https://asoulaldiafa.com/"),("qahwa","https://qahwajeen.com/")] if n in sys.argv[1:]]
async def run():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        out = {}
        for name, url in SITES:
            for vp, (w, h, dpr, mob) in {"m": (390, 844, 2, True), "d": (1440, 900, 1, False)}.items():
              try:
                ctx = await b.new_context(viewport={"width": w, "height": h}, device_scale_factor=dpr, is_mobile=mob, locale="ar-SA")
                pg = await ctx.new_page(); reqs = []
                pg.on("response", lambda r: reqs.append(r))
                await pg.goto(url, wait_until="networkidle", timeout=60000)
                await pg.wait_for_timeout(1500)
                perf = await pg.evaluate("""() => { const n = performance.getEntriesByType('navigation')[0];
                  const lcp = new Promise(r => { new PerformanceObserver(l => { const e = l.getEntries(); r(e[e.length-1].startTime) }).observe({type:'largest-contentful-paint', buffered:true}); setTimeout(()=>r(null),1500) });
                  return lcp.then(l => ({ttfb: Math.round(n.responseStart), dcl: Math.round(n.domContentLoadedEventEnd), load: Math.round(n.loadEventEnd), lcp: l && Math.round(l),
                     height: document.documentElement.scrollHeight, fonts: [...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family+' '+f.weight)})) }""")
                tot = 0; kinds = {}
                for r in reqs:
                    try:
                        body = await r.body(); n = len(body)
                    except Exception: n = 0
                    t = r.request.resource_type; kinds[t] = kinds.get(t, 0) + n; tot += n
                perf.update({"requests": len(reqs), "kb_total": tot // 1024, "kb_by_type": {k: v // 1024 for k, v in kinds.items()}})
                out[f"{name}-{vp}"] = perf
                await pg.screenshot(path=f"{name}-{vp}-top.png")
                await pg.screenshot(path=f"{name}-{vp}-full.png", full_page=True, timeout=90000, animations="disabled")
                await ctx.close()
              except Exception as e:
                out[f"{name}-{vp}"] = out.get(f"{name}-{vp}", {}) | {"error": str(e)[:160]}
              json.dump(out, open("metrics.json","a" if os.path.exists("metrics.json") else "w"), ensure_ascii=False); open("metrics.json","a").write("\n")
        await b.close()
        print(json.dumps(out, ensure_ascii=False, indent=1))
asyncio.run(run())
