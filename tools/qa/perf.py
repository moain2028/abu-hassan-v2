import asyncio, json, sys
from playwright.async_api import async_playwright
# Frame pacing in the hero with 4x CPU throttling (mid-range phone proxy): rAF intervals over 6 s.
JS = '''() => new Promise(res => { const t=[]; let last=performance.now(); const end=last+6000;
  const f=(now)=>{ t.push(now-last); last=now; if(now<end) requestAnimationFrame(f); else {
    t.sort((a,b)=>a-b); const n=t.length, p=(q)=>t[Math.floor(n*q)];
    const v=document.querySelector('[data-alpha-video] video');
    res({frames:n, fps:+(n/6).toFixed(1), p50:+p(.5).toFixed(1), p95:+p(.95).toFixed(1), max:+t[n-1].toFixed(1), long50:t.filter(x=>x>50).length,
         dropped: v && v.getVideoPlaybackQuality ? v.getVideoPlaybackQuality().droppedVideoFrames : null,
         total: v && v.getVideoPlaybackQuality ? v.getVideoPlaybackQuality().totalVideoFrames : null}); } };
  requestAnimationFrame(f); })'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for w,h,dpr in [(390,844,3),(1366,768,1)]:
            ctx = await b.new_context(viewport={'width':w,'height':h}, device_scale_factor=dpr)
            pg = await ctx.new_page()
            cdp = await ctx.new_cdp_session(pg)
            await pg.goto('http://localhost:4321/', wait_until='networkidle'); await pg.wait_for_timeout(2500)
            await cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
            r = await pg.evaluate(JS)
            print(sys.argv[1] if len(sys.argv)>1 else '', w, json.dumps(r))
            await ctx.close()
        await b.close()
asyncio.run(main())
