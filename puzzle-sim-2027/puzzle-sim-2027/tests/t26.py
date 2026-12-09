import asyncio, base64
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
TREE='''async ()=>{ async function tree(d,p){ let out=[]; for await (const [n,h] of d.entries()){ out.push(p+n+(h.kind==='directory'?'/':'')); if(h.kind==='directory') out=out.concat(await tree(h,p+'   ')); } return out; } return (await tree(await navigator.storage.getDirectory(),'')).join('\\n'); }'''
pics=[(''+str(pathlib.Path(__file__).resolve().parents[1]/'docs/screenshots/2_menu.jpg')+'','Office in New York.png'),(''+str(pathlib.Path(__file__).resolve().parents[1]/'docs/screenshots/2_menu.jpg')+'','IMG_2041.jpg'),(''+str(pathlib.Path(__file__).resolve().parents[1]/'docs/screenshots/2_menu.jpg')+'','Grand flat.png')]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        ctx=await b.new_context(viewport={'width':1366,'height':768}); pg=await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1200)
        await pg.evaluate("async ()=>{ settings.fsAsked=true; saveSettings(); const r=await navigator.storage.getDirectory(); for await (const [n] of r.entries()) await r.removeEntry(n,{recursive:true}); await window.__ps.FS.adopt(r); }")
        for path,name in pics:
            data=base64.b64encode(open(path,'rb').read()).decode()
            await pg.evaluate("async ([d,n])=>{ const bin=atob(d), u=new Uint8Array(bin.length); for(let i=0;i<bin.length;i++) u[i]=bin.charCodeAt(i); const FS=window.__ps.FS; const fh=await FS.pics.getFileHandle(n,{create:true}); const w=await fh.createWritable(); await w.write(u); await w.close(); }",[data,name])
        print('--- folder after setup:\n'+await pg.evaluate(TREE))
        await pg.mouse.click(683,384); await pg.wait_for_timeout(1800)
        await pg.click('#btnNew'); await pg.wait_for_timeout(1800); await pg.screenshot(path='f1_picker.png')
        await pg.click('.pkItem >> nth=1'); await pg.wait_for_timeout(900); await pg.screenshot(path='f2_creator.png')
        print('name:', await pg.input_value('#cName'))
        await pg.click('#cCount button:has-text("100")'); await pg.click('#cGo')
        await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        await pg.wait_for_timeout(1200)
        for _ in range(3):
            if await pg.is_visible('#modal'): await pg.click('#mBtns button'); await pg.wait_for_timeout(400)
        await pg.evaluate('''async ()=>{ const S=window.__ps,P=S.P; let k=0; for(const pc of P.pieces){ if(k++>30) break; if(pc.locked) continue; pc.g.pieces.forEach(q=>{q.x=q.hx;q.y=q.hy;}); S.dropGroup(pc.g); } await S.saveNow(); await S.FS.flush(); }''')
        print('--- after playing a bit:\n'+await pg.evaluate(TREE))
        await pg.evaluate('''async ()=>{ const S=window.__ps,P=S.P; for(const pc of P.pieces){ if(pc.locked) continue; pc.g.pieces.forEach(q=>{q.x=q.hx;q.y=q.hy;}); S.dropGroup(pc.g); } }''')
        await pg.wait_for_timeout(2500); await pg.evaluate('async ()=>{ await window.__ps.saveNow(); await window.__ps.FS.flush(); }')
        print('--- after finishing:\n'+await pg.evaluate(TREE))
        # wipe the browser copy and reload: everything should come back from the folder
        await pg.evaluate("async ()=>{ const all=await DB.all(); for(const r of all) if(!String(r.id).startsWith('__')) await DB._del(r.id); }")
        await pg.reload(); await pg.wait_for_timeout(2500)
        print('restored from folder:', await pg.evaluate("async ()=>{ await window.__ps.FS.q; return (await DB.all()).filter(r=>!String(r.id).startsWith('__')).map(r=>r.name+' '+r.lockedCount+'/'+r.N); }"))
        # make a second puzzle via the file input (picture from elsewhere) and check it gets copied into Pictures
        await pg.mouse.click(683,384); await pg.wait_for_timeout(1800)
        await pg.click('#btnNew'); await pg.wait_for_timeout(800); 
        async with pg.expect_file_chooser() as fc: await pg.click('#pkOther')
        ch=await fc.value; await ch.set_files(''+str(pathlib.Path(__file__).resolve().parents[1]/'docs/screenshots/2_menu.jpg')+''); await pg.wait_for_timeout(1200)
        await pg.click('#cCount button:has-text("100")'); await pg.click('#cGo')
        await pg.wait_for_function('document.getElementById("busy").classList.contains("hidden") && window.__ps.P && window.__ps.P.atlas', timeout=60000)
        await pg.wait_for_timeout(800); await pg.evaluate('async ()=>{ await window.__ps.saveNow(); await window.__ps.FS.flush(); }')
        print('--- two puzzles:\n'+await pg.evaluate(TREE))
        # delete the finished puzzle's folder "by hand", reload: it should leave the game
        await pg.evaluate("async ()=>{ const FS=window.__ps.FS; for await (const [n] of FS.fin.entries()) await FS.fin.removeEntry(n,{recursive:true}); }")
        await pg.reload(); await pg.wait_for_timeout(2500)
        print('after deleting Finished folder by hand:', await pg.evaluate("async ()=>{ await window.__ps.FS.q; return (await DB.all()).filter(r=>!String(r.id).startsWith('__')).map(r=>r.name); }"))
        # delete in the game: folder should go too
        await pg.mouse.click(683,384); await pg.wait_for_timeout(1800); await pg.click('#btnPuzzles'); await pg.wait_for_timeout(600); await pg.screenshot(path='f3_mypuzzles.png')
        await pg.click('.saved .btn.danger'); await pg.wait_for_timeout(300); await pg.click('#mBtns button:has-text("Delete")'); await pg.wait_for_timeout(800)
        print('--- after deleting in game:\n'+await pg.evaluate(TREE))
        print('errors',errs); await b.close()
asyncio.run(main())
