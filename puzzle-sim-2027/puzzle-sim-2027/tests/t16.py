import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
JS='''()=>{ const V=homeView(), F=homeFG(); const fx=LAMP.x, fy=LAMP.y-240*LAMP.s; const bx=800+(fx-800)*F.f, by=900+F.dy+(fy-900)*F.f; return [V.ox+bx*V.s, V.oy+by*V.s]; }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(2500)
        await pg.screenshot(path='l1_on.png')
        x,y=await pg.evaluate(JS); print('lamp at',x,y)
        await pg.mouse.click(x,y); await pg.wait_for_timeout(500)
        print('lampOn',await pg.evaluate('settings.lampOn'), 'awake', await pg.evaluate('homeAwake'))
        await pg.screenshot(path='l2_off.png')
        await pg.mouse.click(x,y); await pg.wait_for_timeout(300)
        print('lampOn',await pg.evaluate('settings.lampOn'))
        await pg.mouse.click(700,380); await pg.wait_for_timeout(2000)
        print('awake', await pg.evaluate('homeAwake'))
        await pg.screenshot(path='l3_awake.png')
        print('errors',errs)
        await b.close()
asyncio.run(main())
