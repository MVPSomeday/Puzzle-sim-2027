import asyncio, json
from playwright.async_api import async_playwright
import pathlib; URL=(pathlib.Path(__file__).resolve().parents[1]/'index.html').as_uri()
JS='''async (vol)=>{ settings.volume=vol; const res={}; const orig=window.audio;
 const tests=[['click',()=>sndClick()],['close',()=>sndClose()],['win',()=>sndWin()],['medal',()=>sndMedal()],['join',()=>sndJoin()],['lamp',()=>{ const s=settings.lampOn; toggleLamp(); settings.lampOn=s; }]];
 for(const [name,fn] of tests){ let mx=0; for(let r=0;r<4;r++){ const oc=new OfflineAudioContext(1,44100*3.5,44100); window.audio=()=>oc; fn(); const buf=await oc.startRendering(); const d=buf.getChannelData(0); for(let i=0;i<d.length;i++) mx=Math.max(mx,Math.abs(d[i])); } res[name]=+mx.toFixed(2); }
 window.audio=orig; settings.volume='normal'; return res; }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(); await pg.goto(URL); await pg.wait_for_timeout(1200)
        for v in ['soft','normal','loud']: print(v, await pg.evaluate(JS,v))
        await b.close()
asyncio.run(main())
