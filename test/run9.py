import asyncio, tempfile, sys
from playwright.async_api import async_playwright
EXT=sys.argv[1]
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html')
        await opt.click('#seed2'); await opt.evaluate("chrome.storage.sync.set({'cfg:debug':true})"); await asyncio.sleep(1)
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/ipmlike.html'); await asyncio.sleep(3)
        ed = pg.frame_locator('#fr').frame_locator('#ed').locator('body')
        await ed.click(); await pg.keyboard.type('/acv '); await asyncio.sleep(0.3)
        await pg.keyboard.press('Control+A'); await pg.keyboard.press('Backspace'); await pg.keyboard.type('/oto /sv'); await asyncio.sleep(0.5)
        await pg.keyboard.type('130x80'); await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        await pg.keyboard.type(' /exame'); await asyncio.sleep(0.4); await pg.keyboard.press('Enter'); await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        print('editor:', (await ed.inner_text()).replace('\n',' ⏎ ')[:230])
        print('diag:', await pg.evaluate("document.getElementById('atalhos-prontuario-diag')?.textContent"))
        await ctx.close()
asyncio.run(main())
