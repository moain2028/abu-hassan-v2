# QA (super.moain 14472096 «ايش ذا بالووسط»): on every built page at 390 & 1440 px, after a full scroll —
#  (1) no element is position:fixed/sticky unless it is a known overlay (header, sticky filter bar, WhatsApp float,
#      closed <dialog>s, lightbox), and no OPEN dialog on load;
#  (2) top-level sections of <main> never overlap each other vertically;
#  (3) the point at the middle of the first screen belongs to the first section (nothing floats over the hero).
# Cause of the bug: a global class (.pk picker popup) collided with Packages.astro's .pk card → card became fixed.
import asyncio, glob, os, sys
from playwright.async_api import async_playwright
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","site","dist")
pages=sorted('/'+os.path.relpath(p,D).replace('index.html','') for p in glob.glob(D+'/**/index.html',recursive=True))
ALLOW="header,.hdr,.hdr *,.stick,.stick *,dialog,dialog *,.wa-float,.wa-float *,.pswp,.pswp *,.fab,.fab *,.skip,.to-top"
JS='''(allow) => { const out=[];
 document.querySelectorAll('body *').forEach(e=>{ const cs=getComputedStyle(e); if(cs.position!=='fixed'&&cs.position!=='sticky') return;
   if(e.matches(allow)) return; const r=e.getBoundingClientRect(); if(r.width<2||r.height<2||cs.visibility==='hidden'||cs.display==='none'||+cs.opacity===0) return;
   out.push('FIXED '+e.tagName+'.'+String(e.className).slice(0,40)+' '+Math.round(r.width)+'x'+Math.round(r.height)); });
 document.querySelectorAll('dialog[open]').forEach(d=>out.push('OPEN DIALOG #'+d.id));
 const secs=[...document.querySelectorAll('main > section, main > div > section')].filter(s=>s.offsetHeight>0).map(s=>{const r=s.getBoundingClientRect();return [r.top+scrollY,r.bottom+scrollY,s.className]});
 for(let i=1;i<secs.length;i++) if(secs[i][0] < secs[i-1][1]-2) out.push('SECTION OVERLAP '+secs[i-1][2].slice(0,25)+' / '+secs[i][2].slice(0,25));
 scrollTo(0,0); const first=document.querySelector('main > section, main > *'); const fr=first?first.getBoundingClientRect():null; const hb=document.querySelector('header')?.getBoundingClientRect().bottom||0;
 const e=fr?document.elementFromPoint(innerWidth/2, (Math.max(fr.top,hb)+Math.min(fr.bottom,innerHeight))/2):null;
 if(first&&e&&!first.contains(e)&&!e.closest('header')) out.push('COVERED HERO by '+e.tagName+'.'+String(e.className).slice(0,30));
 return out; }'''
async def main():
    bad=0
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for w,h,mob in [(390,844,True),(1440,900,False)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=mob,has_touch=mob); pg=await ctx.new_page()
            for path in pages:
                await pg.goto('http://127.0.0.1:4321'+path,wait_until='networkidle')
                H=await pg.evaluate('document.body.scrollHeight')
                for y in range(0,H,700): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(25)
                await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300)
                r=await pg.evaluate(JS,ALLOW)
                if r: bad+=1; print(w,path,r[:5])
            await ctx.close()
        await b.close()
    print('overlap: pages',len(pages),'x2 widths, issues',bad); sys.exit(1 if bad else 0)
asyncio.run(main())
