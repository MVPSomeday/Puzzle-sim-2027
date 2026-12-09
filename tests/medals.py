import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1500); await pg.mouse.click(640,380); await pg.wait_for_timeout(1700)
        # pretend 9 puzzles were already finished, then finish the 10th for real
        await pg.evaluate("()=>{ __ps.settings.completedIds=['a','b','c','d','e','f','g','h','i']; }")
        await pg.click('#btnDemo'); await pg.wait_for_timeout(500); await pg.click('#cCount button:has-text("100")'); await pg.click('#cGo')
        await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        await pg.wait_for_timeout(300)
        if await pg.is_visible('#modal'): await pg.click('#mBtns button')
        await pg.evaluate('''()=>{const P=__ps.P; for(const pc of P.pieces.slice()){ if(pc.locked) continue; pc.x=pc.hx;pc.y=pc.hy; __ps.dropGroup(pc.g);} }''')
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path='40_win_medal.png')
        await pg.click('#winHome'); await pg.wait_for_timeout(1000)
        await pg.click('#btnAch'); await pg.wait_for_timeout(700)
        await pg.screenshot(path='41_cabinet.png')
        print('errors',errs); await b.close()
asyncio.run(main())
