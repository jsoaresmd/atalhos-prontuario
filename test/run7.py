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
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/hostile.html'); await asyncio.sleep(1)
        await pg.click('#ce'); await pg.keyboard.type('/acv'); await asyncio.sleep(0.3)
        await pg.keyboard.press('Control+A'); await pg.keyboard.press('Backspace'); await pg.keyboard.type('/ar'); await asyncio.sleep(0.3)
        print('hostile:', await pg.eval_on_selector('#ce','e=>e.innerText'))
        # Enter no checkbox
        await pg.keyboard.type(' /exame'); await asyncio.sleep(0.4)
        await pg.keyboard.press('Enter')  # foco no 1º checkbox (Geral) -> marca
        await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        print('enter-checkbox:', (await pg.eval_on_selector('#ce','e=>e.innerText'))[-90:])
        await ctx.close()
asyncio.run(main())
