import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(2500); await pg.mouse.click(640,380); await pg.wait_for_timeout(1700)
        await pg.screenshot(path='30_office.png')
        # make and finish two puzzles quickly
        for name,cnt in [('London by night','100'),('Second picture','250')]:
            await pg.click('#btnDemo'); await pg.wait_for_timeout(500)
            await pg.fill('#cName', name); await pg.click(f'#cCount button:has-text("{cnt}")'); await pg.click('#cGo')
            await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
            await pg.wait_for_timeout(300)
            if await pg.is_visible('#modal'): await pg.click('#mBtns button')
            await pg.evaluate('''()=>{const P=__ps.P; for(const pc of P.pieces.slice()){ if(pc.locked) continue; pc.x=pc.hx;pc.y=pc.hy; __ps.dropGroup(pc.g);} }''')
            await pg.wait_for_timeout(1500)
            if name=='London by night':
                await pg.click('#winGallery'); await pg.wait_for_timeout(1200)
                await pg.screenshot(path='31_detail.png')
                await pg.fill('#gdCap','The view from the top floor, the night we finished it together.')
                await pg.fill('#gdNewCol','Family'); await pg.click('#gdAddCol'); await pg.click('#gdFav'); await pg.wait_for_timeout(600)
                await pg.click('#gdClose'); await pg.wait_for_timeout(600)
                await pg.click('#galBack'); await pg.wait_for_timeout(800)
            else:
                await pg.click('#winHome'); await pg.wait_for_timeout(800)
        await pg.click('#btnGallery'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='32_gallery.png')
        await pg.click('#galChips .chip:has-text("Family")'); await pg.wait_for_timeout(500)
        await pg.screenshot(path='33_gallery_family.png')
        print('errors',errs); await b.close()
asyncio.run(main())
