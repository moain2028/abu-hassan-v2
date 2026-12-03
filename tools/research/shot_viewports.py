import sys, asyncio, json
from playwright.async_api import async_playwright
SITES={"keif":"https://keifaldiafa.com/","keif-dammam":"https://keifaldiafa.com/qahwajiin-dammam","qahwa":"https://qahwajeen.com/","asoul":"https://asoulaldiafa.com/","kaif":"https://8080-i0q26m5q6lop4ke7b2opc-02b9cc79.sandbox.novita.ai/"}
JS="""()=>{const out=[];document.querySelectorAll('header,section,footer,main>div').forEach((s,i)=>{const r=s.getBoundingClientRect();const hs=[...s.querySelectorAll('h1,h2,h3')].slice(0,14).map(h=>h.tagName+': '+h.innerText.trim().replace(/\\s+/g,' '));const btn=[...s.querySelectorAll('a,button')].map(a=>a.innerText.trim().replace(/\\s+/g,' ')).filter(t=>t&&t.length<40).slice(0,12);const imgs=s.querySelectorAll('img').length;const vids=s.querySelectorAll('video').length;out.push({i,tag:s.tagName,id:s.id,cls:(s.className||'').toString().slice(0,60),top:Math.round(r.top+scrollY),h:Math.round(r.height),hs,btn,imgs,vids,words:(s.innerText||'').split(/\\s+/).length})});return out}"""
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(); res={}
    for n in sys.argv[1:]:
      for vp,(w,h,dpr,mob) in {"m":(390,844,1.5,True),"d":(1440,900,1,False)}.items():
        if n=="keif-dammam" and vp=="d": continue
        c=await b.new_context(viewport={"width":w,"height":h},device_scale_factor=dpr,is_mobile=mob,locale="ar-SA")
        pg=await c.new_page(); await pg.goto(SITES[n],wait_until="networkidle",timeout=60000)
        try: await pg.click("text=موافق",timeout=2000)
        except: pass
        H=await pg.evaluate("document.documentElement.scrollHeight"); k=0; y=0
        while y<H:
          await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(900)
          await pg.screenshot(path=f"{n}-{vp}-{k:02d}.jpg",type="jpeg",quality=72); k+=1; y+=h-60
          H=await pg.evaluate("document.documentElement.scrollHeight")
        if vp=="m": res[n]=await pg.evaluate(JS)
        await c.close(); print(n,vp,k)
    json.dump(res,open("dom.json","w"),ensure_ascii=False,indent=1)
    await b.close()
asyncio.run(run())
