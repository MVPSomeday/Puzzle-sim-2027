import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1500); await pg.mouse.click(683,384); await pg.wait_for_timeout(1700)
        await pg.click('#btnDemo'); await pg.wait_for_timeout(500); await pg.click('#cCount button:has-text("250")'); await pg.click('#cGo')
        await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        await pg.wait_for_timeout(1200)
        for _ in range(3):
            if await pg.is_visible('#modal'): await pg.click('#mBtns button'); await pg.wait_for_timeout(400)
        # click a real piece on the table to select it
        pos=await pg.evaluate('''()=>{ const S=window.__ps,P=S.P,c=S.cam; const pc=P.loose[P.loose.length-1]; const m=[innerWidth/2-c.x*c.z, innerHeight/2-c.y*c.z]; return [m[0]+(pc.x+P.s/2)*c.z, m[1]+(pc.y+P.s/2)*c.z]; }''')
        await pg.mouse.click(pos[0],pos[1]); await pg.wait_for_timeout(500)
        await pg.screenshot(path='h0_selected.png')
        await pg.click('#palHint'); await pg.wait_for_timeout(1300); await pg.screenshot(path='h1_hint.png')
        await pg.wait_for_timeout(4000); print('hint cleared:', await pg.evaluate('hint===null'))
        print('errors',errs); await b.close()
asyncio.run(main())
