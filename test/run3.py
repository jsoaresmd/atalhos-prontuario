import asyncio, tempfile
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html')
        await opt.click('#seed2'); await asyncio.sleep(1)
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        await pg.click('#ta')
        for rnd in range(3):
            await pg.keyboard.type('/sv'); await asyncio.sleep(0.3)
            await pg.keyboard.type('12'); await pg.keyboard.press('Enter'); await asyncio.sleep(0.3)
            await pg.keyboard.type('/acv'); await asyncio.sleep(0.2)
            await pg.keyboard.type('/exame'); await asyncio.sleep(0.3); await pg.keyboard.press('Escape'); await asyncio.sleep(0.2)
            await pg.keyboard.type(' /oto'); await asyncio.sleep(0.2)
        print(await pg.eval_on_selector('#ta','e=>e.value'))
        await ctx.close()
asyncio.run(main())
