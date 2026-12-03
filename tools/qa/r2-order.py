# QA 14469534: «احجز طلبك» replaces «تواصل مباشر», opens the shared order popup in place (city picker = 3-col grid),
# submit opens a WhatsApp message to 966555449674; catalogue pages = Tile grid with sticky filters.  Optional arg = shots dir.
import asyncio, sys, os
from playwright.async_api import async_playwright
B='http://127.0.0.1:4321'; OUT=sys.argv[1] if len(sys.argv)>1 else None; fail=[]
def ok(c,m): print(('PASS ' if c else 'FAIL ')+m); c or fail.append(m)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=2); pg=await ctx.new_page()
        for path in ['/','/services/','/uniforms/','/offerings/','/portfolio/','/contact/','/cities/jeddah/','/hafl-kamil/']:
            await pg.goto(B+path,wait_until='load'); html=await pg.content()
            n=await pg.evaluate("[...document.querySelectorAll('a.btn, a.pill-btn')].filter(a=>/(تواصل|اتصال) مباشر/.test(a.textContent)).length")
            ok(n==0, f'{path} no «تواصل/اتصال مباشر» button')  # the phone channel card on /contact/ stays (as in Tayf)
            ok(await pg.locator('[data-order-open]:visible').count()>0, f'{path} has visible «احجز طلبك»')
        await pg.goto(B+'/',wait_until='networkidle'); await pg.wait_for_timeout(1200)
        cov=await pg.evaluate("(()=>{const e=document.elementFromPoint(195,300);return !!e.closest('.hero')})()")
        ok(cov,'nothing covers the hero (no class collisions)')
        btn=pg.locator('.pill-btn'); ok((await btn.inner_text()).strip()=='احجز طلبك','hero pill reads «احجز طلبك»')
        if OUT: await pg.wait_for_timeout(1500); await pg.screenshot(path=f'{OUT}/hero.png')
        await btn.click(); await pg.wait_for_timeout(500)
        ok(await pg.locator('#order-pop[open]').count()==1 and pg.url.rstrip('/')==B,'popup opens in place (no navigation)')
        if OUT: await pg.screenshot(path=f'{OUT}/popup.png')
        await pg.locator('#order-pop .opk-btn').nth(1).click(); await pg.wait_for_timeout(400)
        cols=await pg.evaluate("getComputedStyle(document.querySelector('.opk.grid .opk-list')).gridTemplateColumns.split(' ').length")
        ok(cols==3,f'city picker = {cols} columns')
        if OUT: await pg.screenshot(path=f'{OUT}/city.png')
        await pg.locator('.opk-opt',has_text='الرياض').click(); await pg.wait_for_timeout(300)
        async with ctx.expect_page() as np:
            await pg.locator('#order-pop .send').click()
        u=(await np.value).url
        ok('966555449674' in u and '%D8%A7%D9%84%D8%B1%D9%8A%D8%A7%D8%B6' in u,'WhatsApp to 0555449674 with chosen city')
        # adjacency: hero buttons in one row
        r=await pg.evaluate("[...document.querySelectorAll('.hero .cta .btn')].map(e=>Math.round(e.getBoundingClientRect().top))")
        ok(len(set(r))==1,f'hero CTA one row {r}')
        for path in ['/services/','/uniforms/','/offerings/']:
            await pg.goto(B+path,wait_until='networkidle')
            n=await pg.locator('.tgrid > .tile:visible').count(); ok(n>0,f'{path} tiles visible {n}')
            ch=pg.locator('.chips [data-f]').nth(1); await ch.click(); await pg.wait_for_timeout(600)
            await pg.evaluate("scrollBy(0,700)"); await pg.wait_for_timeout(700)
            top=await pg.evaluate("document.querySelector('[data-filter] .stick').getBoundingClientRect().top")
            ok(0<=top<=80,f'{path} filter bar sticks at top ({top:.0f}px)')
            acts=await pg.evaluate("[...document.querySelectorAll('.tile:not([hidden]) .t-acts')].every(a=>{const c=[...a.children].map(x=>x.getBoundingClientRect().top);return new Set(c.map(Math.round)).size<=1})")
            ok(acts,f'{path} tile actions side by side')
            if OUT and path=='/uniforms/':
                await pg.goto(B+path,wait_until='networkidle'); await pg.evaluate("scrollBy(0,560)"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'{OUT}/catalog-uniforms.png')
            if OUT and path=='/services/':
                await pg.goto(B+path,wait_until='networkidle'); await pg.evaluate("scrollBy(0,560)"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'{OUT}/catalog-services.png')
        await b.close()
    print('FAILS',len(fail)); sys.exit(1 if fail else 0)
asyncio.run(main())
