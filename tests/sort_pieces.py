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
        await pg.wait_for_timeout(500)
        if await pg.is_visible('#modal'): await pg.click('#mBtns button'); await pg.wait_for_timeout(300)
        # join two pieces into a cluster so the "Joined" mat appears
        await pg.evaluate('''()=>{ const P=window.__ps.P; const a=P.pieces[40], b=P.pieces[41]; b.x=a.x+P.s; b.y=a.y; mergeGroups(a.g,b.g); const c2=P.pieces[42]; c2.x=a.x+2*P.s; c2.y=a.y; mergeGroups(a.g,c2.g); }''')
        await pg.click('#tSort'); await pg.wait_for_timeout(400)
        await pg.screenshot(path='s0_modal.png')
        await pg.click('#mBtns button:has-text("Edges apart")'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='s1_both.png')
        info=await pg.evaluate('()=>{ const P=window.__ps.P; return {zones:(P.sortZones||[]).map(z=>z.label), loose:P.loose.length}; }')
        print(info)
        await pg.click('#tSort'); await pg.wait_for_timeout(300); await pg.click('#mBtns button:has-text("By colour only")'); await pg.wait_for_timeout(1500)
        await pg.screenshot(path='s2_colour.png')
        print(await pg.evaluate('()=>window.__ps.P.sortZones.map(z=>z.label)'))
        await pg.click('#tPile'); await pg.wait_for_timeout(900)
        print('after pile', await pg.evaluate('()=>window.__ps.P.sortZones'))
        print('errors',errs); await b.close()
asyncio.run(main())
