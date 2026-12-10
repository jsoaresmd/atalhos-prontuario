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
        await opt.click('#seed2'); await opt.evaluate("chrome.storage.sync.set({'cfg:debug':true})"); await asyncio.sleep(1)
        pg = await ctx.new_page(); pg.on('console', lambda m: print('CONSOLE', m.text))
        await pg.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        await pg.click('#ta'); await pg.keyboard.type('/acv '); await pg.keyboard.type('/exame'); await asyncio.sleep(0.5)
        print('modal:', await pg.evaluate("!!document.getElementById('atalhos-prontuario-modal')"))
        print('diag:', await pg.evaluate("document.getElementById('atalhos-prontuario-diag')?.textContent"))
        await ctx.close()
asyncio.run(main())
