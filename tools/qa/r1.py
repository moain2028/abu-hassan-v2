# QA: every built page at 390px & 1440px — (1) adjacent .btn pairs that stack vertically, (2) horizontal overflow,
# (3) internal links resolving to a built page, (4) one H1, title ≤ 60.
import asyncio, glob, os, re
from playwright.async_api import async_playwright
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","site","dist")
pages=sorted('/'+os.path.relpath(p,D).replace('index.html','') for p in glob.glob(D+'/**/index.html',recursive=True))
JS='''() => { const out=[]; const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
 document.querySelectorAll('.btn').forEach(b=>{ const n=b.nextElementSibling; if(!n||!n.classList.contains('btn')||!vis(b)||!vis(n)) return;
   const a=b.getBoundingClientRect(), c=n.getBoundingClientRect(); if(Math.abs(a.top-c.top)>8) out.push('STACKED: '+b.textContent.trim().slice(0,20)+' / '+n.textContent.trim().slice(0,20)); });
 if(document.documentElement.scrollWidth>innerWidth+1) out.push('OVERFLOW '+document.documentElement.scrollWidth);
 const h1=document.querySelectorAll('h1').length; if(h1!==1) out.push('H1='+h1);
 if(document.title.length>60) out.push('TITLE '+document.title.length);
 return {out, links:[...document.querySelectorAll('a[href^="/"]')].map(a=>a.getAttribute('href'))}; }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        links=set(); bad=0
        for w,mob in [(390,True),(1440,False)]:
            ctx=await b.new_context(viewport={'width':w,'height':900},is_mobile=mob); pg=await ctx.new_page()
            for path in pages:
                await pg.goto('http://127.0.0.1:4321'+path,wait_until='load')
                r=await pg.evaluate(JS); links|=set(r['links'])
                if r['out']: bad+=1; print(w,path,r['out'][:6])
            await ctx.close()
        for l in sorted(links):
            u=l.split('#')[0].split('?')[0]
            if not (os.path.exists(D+u+'index.html') or os.path.exists(D+u) or u=='/'): print('BROKEN LINK',l)
        print('pages',len(pages),'issues',bad,'links',len(links))
        await b.close()
asyncio.run(main())
