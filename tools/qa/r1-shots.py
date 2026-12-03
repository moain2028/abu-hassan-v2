# usage: python3 shot.py <outdir> <path> [<path>...]  — phone 390x844 + desktop 1440x900, full page, reveal forced
import sys, asyncio, re
from playwright.async_api import async_playwright
out=sys.argv[1]; paths=sys.argv[2:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for name,vp,mob in [('m',{'width':390,'height':844},True),('d',{'width':1440,'height':900},False)]:
            ctx=await b.new_context(viewport=vp,device_scale_factor=1,is_mobile=mob,has_touch=mob)
            pg=await ctx.new_page()
            for path in paths:
                await pg.goto('http://127.0.0.1:4321'+path,wait_until='networkidle')
                await pg.add_style_tag(content='.rv{opacity:1!important;transform:none!important}')
                for y in range(0,30000,700):
                    await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(40)
                await pg.evaluate('window.scrollTo(0,0)'); await pg.wait_for_timeout(500)
                slug=re.sub(r'[^a-z0-9]+','-',path.strip('/')) or 'home'
                await pg.screenshot(path=f'{out}/{slug}-{name}.png',full_page=True)
                await pg.screenshot(path=f'{out}/{slug}-{name}-top.png')
            await ctx.close()
        await b.close()
asyncio.run(main())
