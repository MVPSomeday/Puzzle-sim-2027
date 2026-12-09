import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(2000)
        m=[await pg.evaluate('mugName')]
        await pg.mouse.click(700,380); await pg.wait_for_timeout(1800); m.append(await pg.evaluate('mugName'))
        await pg.screenshot(path='m_awake.png')
        await pg.click('#btnSleep'); await pg.wait_for_timeout(1500); m.append(await pg.evaluate('mugName'))
        print(m,'errors',errs); await b.close()
asyncio.run(main())
