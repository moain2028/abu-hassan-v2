import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=1.5)
        errs=[]; pg.on('console',lambda m: m.type=='error' and errs.append(m.text[:100])); pg.on('pageerror',lambda e: errs.append(str(e)[:100]))
        await pg.goto('http://localhost:4321/sharqiya/khobar/',wait_until='networkidle'); await pg.wait_for_timeout(1500)
        await pg.click('[data-menu-open]'); await pg.wait_for_timeout(700)
        await pg.screenshot(path='r7-menu.jpg',type='jpeg',quality=70)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
        await pg.goto('http://localhost:4321/munasabat/',wait_until='networkidle'); await pg.wait_for_timeout(800)
        await pg.evaluate("window.scrollTo(0,520)"); await pg.wait_for_timeout(600)
        await pg.screenshot(path='r7-occ.jpg',type='jpeg',quality=70)
        await pg.goto('http://localhost:4321/',wait_until='networkidle')
        await pg.evaluate("document.querySelector('#services').scrollIntoView()"); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='r7-svc.jpg',type='jpeg',quality=70)
        # strip drift check
        await pg.evaluate("document.querySelector('#works').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(3000)
        x1=await pg.evaluate("document.querySelector('#works .strip').scrollLeft"); await pg.wait_for_timeout(2000)
        x2=await pg.evaluate("document.querySelector('#works .strip').scrollLeft")
        print('strip drift px/2s', abs(x2-x1), 'auto', await pg.evaluate("document.querySelector('#works .strip').classList.contains('auto')"))
        await pg.goto('http://localhost:4321/sharqiya/khobar/',wait_until='networkidle')
        await pg.evaluate('document.querySelectorAll(".rv").forEach(e=>e.classList.add("in"))'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='r7-city.jpg',type='jpeg',quality=60,full_page=True)
        print('errs',errs)
        await b.close()
asyncio.run(main())
