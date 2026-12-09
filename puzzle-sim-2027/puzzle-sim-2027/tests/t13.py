import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1500); await pg.mouse.click(640,380); await pg.wait_for_timeout(1700)
        await pg.click('#btnDemo'); await pg.wait_for_timeout(500); await pg.click('#cCount button:has-text("250")'); await pg.click('#cGo')
        await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        await pg.wait_for_timeout(300)
        if await pg.is_visible('#modal'): await pg.click('#mBtns button')
        await pg.evaluate('''()=>{const P=__ps.P; let n=0; for(const pc of P.pieces.slice()){ if(pc.locked) continue; if(n++>60) break; pc.x=pc.hx;pc.y=pc.hy; __ps.dropGroup(pc.g);} }''')
        await pg.click('#btnHome'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='90_resume.png')
        await pg.click('#btnPuzzles'); await pg.wait_for_timeout(600); await pg.screenshot(path='91_puzzles.png'); await pg.click('#puzClose')
        await pg.click('#btnResume'); await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        print('resumed locked', await pg.evaluate('__ps.P.lockedCount'), errs); await b.close()
asyncio.run(main())
