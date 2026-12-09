import asyncio, sys, time
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.goto(URL); await pg.wait_for_timeout(1500); await pg.mouse.click(640,380); await pg.wait_for_timeout(1700)
        await pg.screenshot(path='01_home.png')
        await pg.click('#btnDemo'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='02_creator.png')
        await pg.click('#cCount button:has-text("250")'); await pg.wait_for_timeout(300)
        t=time.time(); await pg.click('#cGo')
        await pg.wait_for_selector('#busy.hidden', state='attached', timeout=60000); await pg.wait_for_timeout(800)
        print('cut time', time.time()-t)
        await pg.screenshot(path='03_table_help.png')
        await pg.click('#mBtns button'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='04_table.png')
        # drag a piece to its home: piece index 0
        info=await pg.evaluate('''()=>{const P=__ps.P, c=__ps.cam, W=innerWidth,H=innerHeight; const pc=P.loose[P.loose.length-1]; const s=P.s;
          const sx=(pc.x+s/2-c.x)*c.z+W/2, sy=(pc.y+s/2-c.y)*c.z+H/2, tx=(pc.hx+s/2-c.x)*c.z+W/2, ty=(pc.hy+s/2-c.y)*c.z+H/2; return {sx,sy,tx,ty,i:pc.i,N:P.N}}''')
        print(info)
        await pg.mouse.move(info['sx'],info['sy']); await pg.mouse.down(); await pg.mouse.move(info['tx']+3,info['ty']+2,steps=12); await pg.mouse.up()
        await pg.wait_for_timeout(500)
        print('locked', await pg.evaluate('__ps.P.lockedCount'), await pg.evaluate('document.getElementById("ptext").textContent'))
        await pg.click('#tSpread'); await pg.wait_for_timeout(900)
        await pg.click('#tFit'); await pg.wait_for_timeout(800)
        await pg.screenshot(path='05_spread.png')
        await pg.click('#tSort'); await pg.wait_for_timeout(300); await pg.click('#mBtns button:has-text("Edges only")'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='06_edges.png')
        # magnifier
        await pg.click('#tMag'); await pg.mouse.move(500,330); await pg.wait_for_timeout(300)
        await pg.screenshot(path='07_mag.png')
        await pg.click('#tMag')
        # palette click thumbnail
        await pg.click('#palGrid canvas >> nth=0'); await pg.wait_for_timeout(700)
        await pg.screenshot(path='08_bring.png')
        # solve all programmatically except a couple, then last via drag to test win
        await pg.evaluate('''()=>{const P=__ps.P; for(const pc of P.pieces.slice()){ if(pc.locked) continue; if(P.loose.length<=1) break; pc.x=pc.hx+3; pc.y=pc.hy+2; __ps.dropGroup(pc.g);} }''')
        await pg.wait_for_timeout(300)
        info=await pg.evaluate('''()=>{const P=__ps.P, c=__ps.cam, W=innerWidth,H=innerHeight; const pc=P.loose[0]; const s=P.s;
          return {sx:(pc.x+s/2-c.x)*c.z+W/2, sy:(pc.y+s/2-c.y)*c.z+H/2, tx:(pc.hx+s/2-c.x)*c.z+W/2, ty:(pc.hy+s/2-c.y)*c.z+H/2, left:P.loose.length}}''')
        print(info)
        await pg.mouse.move(info['sx'],info['sy']); await pg.mouse.down(); await pg.mouse.move(info['tx'],info['ty'],steps=10); await pg.mouse.up()
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path='09_win.png')
        await pg.click('#winHome'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='10_home_saved.png')
        print('errors', errs)
        await b.close()
asyncio.run(main())
