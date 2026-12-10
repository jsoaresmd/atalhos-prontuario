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
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/docwrite.html'); await asyncio.sleep(3.5)
        fr = pg.frame_locator('#fr')
        await fr.locator('#ta2').click(); await pg.keyboard.type('/acv /sv'); await asyncio.sleep(0.4)
        await pg.keyboard.type('1'); await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        print('docwrite ta:', (await fr.locator('#ta2').input_value())[:70])
        await fr.locator('#ce2').click(); await pg.keyboard.type('/ar'); await asyncio.sleep(0.3)
        print('docwrite ce:', (await fr.locator('#ce2').inner_text())[:40])
        pg2 = await ctx.new_page(); pg2.on('console', lambda m: print('CONSOLE', m.text))
        await pg2.goto('file:///home/claude/test/tt.html'); await asyncio.sleep(1)
        await pg2.click('#ce'); await pg2.keyboard.type('/acv /exame'); await asyncio.sleep(0.4)
        print('tt modal:', await pg2.evaluate("!!document.getElementById('atalhos-prontuario-modal')"))
        await pg2.keyboard.press('Enter'); await pg2.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        print('tt:', (await pg2.eval_on_selector('#ce','e=>e.innerText'))[:90].replace('\n',' ⏎ '))
        await ctx.close()
asyncio.run(main())
