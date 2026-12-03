import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for w,h in [(320,568),(360,640),(375,667),(390,664),(390,844),(412,780),(768,1024),(1366,768),(1440,900)]:
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2 if w<900 else 1)
            await pg.goto('http://localhost:4321/',wait_until='networkidle'); await pg.wait_for_timeout(2600)
            r=await pg.evaluate('''()=>{const q=s=>{const e=document.querySelector(s);const r=e.getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom),Math.round(r.left),Math.round(r.right)]};
              return {card:q('.hero .card'),pour:q('.hero .pour'),pill:q('.hero .pill'),cta:q('.hero .cta'),proof:q('.hero .proof'),sw:document.documentElement.scrollWidth,ready:document.querySelector('.pour').dataset.ready}}''')
            fits = r['proof'][1] <= h
            print(f"{w}x{h} fits={fits} proofBottom={r['proof'][1]} card={r['card']} pour={r['pour']} pill={r['pill'][:2]} sw={r['sw']} video={r['ready']}",flush=True)
            await pg.screenshot(path=f'h6-{w}x{h}.jpg',type='jpeg',quality=78)
            await pg.close()
        await b.close()
asyncio.run(main())
