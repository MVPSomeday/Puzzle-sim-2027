import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.evaluate("localStorage.setItem(Object.keys(localStorage).find(k=>k.includes('uzzle'))||'x','{}')")
        await pg.evaluate("()=>{ settings.textSize=1.3; saveSettings(); }"); await pg.reload(); await pg.wait_for_timeout(1500)
        await pg.mouse.click(683,384); await pg.wait_for_timeout(1700); await pg.screenshot(path='x1_menu.png')
        await pg.click('#btnSettingsHome'); await pg.wait_for_timeout(400); await pg.screenshot(path='x2_settings.png'); await pg.click('#mBtns button')
        await pg.click('#btnDemo'); await pg.wait_for_timeout(500); await pg.screenshot(path='x3_creator.png')
        await pg.click('#cCount button:has-text("250")'); await pg.click('#cGo')
        await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        await pg.wait_for_timeout(1200)
        for _ in range(3):
            if await pg.is_visible('#modal'): await pg.click('#mBtns button'); await pg.wait_for_timeout(400)
        await pg.screenshot(path='x4_table.png')
        print('errors',errs); await b.close()
asyncio.run(main())
