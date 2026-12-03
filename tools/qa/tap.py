import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':390,'height':844})
        await pg.goto('http://localhost:4321/',wait_until='networkidle')
        print(await pg.evaluate('''()=>[...document.querySelectorAll('a,button')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.height<32&&!e.closest('.lb,footer')}).map(e=>(e.className||e.tagName)+' "'+e.textContent.trim().slice(0,20)+'" '+Math.round(e.getBoundingClientRect().height)).join('\\n')'''))
        await b.close()
asyncio.run(main())
