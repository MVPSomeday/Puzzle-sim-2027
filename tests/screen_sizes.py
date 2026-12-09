import asyncio, sys
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def shots(b,w,h,tag):
    pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(URL); await pg.wait_for_timeout(1800)
    await pg.screenshot(path=f'r_{tag}_0office.png')
    await pg.mouse.click(w//2,h//2); await pg.wait_for_timeout(1800); await pg.screenshot(path=f'r_{tag}_1menu.png')
    await pg.click('#btnNew'); await pg.wait_for_timeout(400); await pg.screenshot(path=f'r_{tag}_2new.png')
    if await pg.is_visible('#cCancel'): await pg.click('#cCancel')
    await pg.wait_for_timeout(300)
    for bid,name in [('#btnSettingsHome','3settings'),('#btnHelpHome','4help'),('#btnAch','5trophies'),('#btnPuzzles','6puzzles')]:
        await pg.click(bid); await pg.wait_for_timeout(500); await pg.screenshot(path=f'r_{tag}_{name}.png')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(200)
        for sel in ['#mBtns button','#achClose','#puzClose']:
            if await pg.is_visible(sel):
                try: await pg.click(sel, timeout=1500)
                except Exception: pass
        await pg.wait_for_timeout(300)
    await pg.click('#btnGallery'); await pg.wait_for_timeout(900); await pg.screenshot(path=f'r_{tag}_7gallery.png')
    print(tag,'errors',errs); await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        for w,h,tag in [(1366,768,'a'),(1280,1024,'b'),(1920,1080,'c')]:
            await shots(b,w,h,tag)
        await b.close()
asyncio.run(main())
