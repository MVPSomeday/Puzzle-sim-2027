import asyncio
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1366,'height':768}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1500); await pg.mouse.click(683,384); await pg.wait_for_timeout(1700)
        await pg.set_input_files('#file',''+str(pathlib.Path(__file__).resolve().parents[1]/'docs/screenshots/2_menu.jpg')+''); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='p1_creator.png')
        print('creator opts', await pg.evaluate("()=>[...document.querySelectorAll('#creator button')].map(b=>b.textContent.trim()).join(' | ')"))
        await pg.click('#cCount button:has-text("500")'); await pg.click('#cGo')
        await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        await pg.wait_for_timeout(600); await pg.screenshot(path='p2_intro.png')
        if await pg.is_visible('#modal'): await pg.click('#mBtns button')
        await pg.wait_for_timeout(400); await pg.screenshot(path='p3_table.png')
        n=await pg.evaluate('''()=>{ const S=window.__ps, P=S.P; let k=0; for(const pc of P.pieces){ if(pc.locked||pc===P.pieces[P.pieces.length-1]) continue; pc.g.pieces.forEach(q=>{q.x=q.hx;q.y=q.hy;}); S.dropGroup(pc.g); k++; } S.markDirty(); return [k,P.lockedCount,P.N]; }''')
        print('solved',n); await pg.wait_for_timeout(500); await pg.screenshot(path='p4_almost.png')
        await pg.evaluate('''()=>{ const S=window.__ps, P=S.P, pc=P.pieces[P.pieces.length-1]; pc.x=pc.hx+3; pc.y=pc.hy+2; S.dropGroup(pc.g); }''')
        await pg.wait_for_timeout(2500); await pg.screenshot(path='p5_win.png')
        await pg.click('#winGallery'); await pg.wait_for_timeout(1500); await pg.screenshot(path='p6_gallery.png')
        print('errors',errs); await b.close()
asyncio.run(main())
