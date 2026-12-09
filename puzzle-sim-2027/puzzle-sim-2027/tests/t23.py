import asyncio, time
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def run(b,count):
    pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL); await pg.wait_for_timeout(1500); await pg.mouse.click(683,384); await pg.wait_for_timeout(1700)
    await pg.click('#btnDemo'); await pg.wait_for_timeout(500); await pg.click(f'#cCount button:has-text("{count}")')
    t0=time.time(); await pg.click('#cGo')
    await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=240000)
    tc=time.time()-t0
    await pg.wait_for_timeout(1200)
    for _ in range(3):
        if await pg.is_visible('#modal'): await pg.click('#mBtns button'); await pg.wait_for_timeout(500)
    await pg.evaluate('()=>{ const o=renderTable; window.__rt=[]; renderTable=function(n){ const t=performance.now(); o(n); window.__rt.push(performance.now()-t); }; }')
    # find a loose piece on screen and drag it around, counting frames
    pos=await pg.evaluate('''()=>{ const S=window.__ps,P=S.P,c=S.cam; const pc=P.loose[P.loose.length-1]; const m=[innerWidth/2-c.x*c.z, innerHeight/2-c.y*c.z]; return [m[0]+(pc.x+P.s/2)*c.z, m[1]+(pc.y+P.s/2)*c.z, P.N, c.z]; }''')
    await pg.evaluate('()=>{ window.__fr=0; const f=()=>{ window.__fr++; window.__raf=requestAnimationFrame(f); }; f(); }')
    await pg.mouse.move(pos[0],pos[1]); await pg.mouse.down(); t1=time.time()
    for i in range(60): await pg.mouse.move(pos[0]-i*4,pos[1]-i*2); await pg.wait_for_timeout(16)
    await pg.mouse.up(); dt=time.time()-t1; fr=await pg.evaluate('window.__fr'); rt=await pg.evaluate('()=>{ const a=window.__rt.slice(2).sort((x,y)=>x-y); return [a.length, a[a.length>>1], a[Math.floor(a.length*.95)]]; }'); print('render frames, median ms, p95 ms:',rt)
    t2=time.time(); await pg.evaluate('window.__ps.saveNow()'); ts=time.time()-t2
    # sort tool on the big puzzle
    print('modal?', await pg.is_visible('#modal'), await pg.evaluate("document.getElementById('mTitle').textContent")); await pg.screenshot(path='dbg.png')
    if await pg.is_visible('#modal'): await pg.click('#mBtns button')
    t3=time.time(); await pg.click('#tSort'); await pg.click('#mBtns button:has-text("Edges apart")'); await pg.wait_for_timeout(1500); tso=time.time()-t3
    print(f'{pos[2]} pieces: cut {tc:.1f}s, drag ~{fr/dt:.0f} fps (headless, no GPU), save {ts:.2f}s, sort {tso:.1f}s incl. 1.5s wait, errors {errs}')
    await pg.screenshot(path=f'big_{count.replace(",","")}.png'); await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        for c in ['2,000','10,000']: await run(b,c)
        await b.close()
asyncio.run(main())
