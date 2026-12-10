import asyncio, tempfile, io
from PIL import Image
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
frames=[]; durs=[]
async def snap(pg, d=90):
    b = await pg.screenshot(); frames.append(Image.open(io.BytesIO(b)).convert('RGB').resize((900,560))); durs.append(d)
async def typ(pg, s, d=70):
    for ch in s:
        await pg.keyboard.type(ch); await asyncio.sleep(0.05); await snap(pg, d)
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            viewport={'width':1100,'height':685}, args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html'); await opt.click('#seed2'); await asyncio.sleep(1)
        pg = await ctx.new_page(); await pg.set_viewport_size({'width':1100,'height':685})
        await pg.goto('file:///home/claude/test/demo.html'); await asyncio.sleep(1)
        await pg.click('#ed'); await snap(pg, 800)
        await typ(pg, 'Tosse seca há 3 dias, sem febre. ', 45)
        await pg.keyboard.press('Enter')
        await typ(pg, '/geral'); await asyncio.sleep(0.3); await snap(pg, 900)
        await pg.keyboard.press('Enter'); await typ(pg, '/ar'); await asyncio.sleep(0.3); await snap(pg, 900)
        await pg.keyboard.press('Enter'); await typ(pg, '/sv'); await asyncio.sleep(0.5); await snap(pg, 900)
        for v in ['118x76','82','18','36,4','97','71']:
            await typ(pg, v, 60); await pg.keyboard.press('Tab'); await snap(pg, 120)
        await snap(pg, 900)
        await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.4); await snap(pg, 900)
        await pg.keyboard.press('Enter'); await typ(pg, '/alarmeresp'); await asyncio.sleep(0.3); await snap(pg, 3000)
        await ctx.close()
asyncio.run(main())
frames[0].save('/home/claude/demonstracao-atalhos.gif', save_all=True, append_images=frames[1:], duration=durs, loop=0, optimize=True)
print(len(frames))
