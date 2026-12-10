import asyncio, tempfile
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
async def clear_and_type(pg, frame_sel=None):
    for how in ['ctrlA_back','ctrlA_del','hold_back','ctrlA_type']:
        if how=='hold_back':
            for _ in range(400): await pg.keyboard.press('Backspace')
        elif how=='ctrlA_type':
            await pg.keyboard.press('Control+A')
        else:
            await pg.keyboard.press('Control+A'); await pg.keyboard.press('Backspace' if how=='ctrlA_back' else 'Delete')
        await pg.keyboard.type('/acv'); await asyncio.sleep(0.3)
        await pg.keyboard.type(' /oto'); await asyncio.sleep(0.3)
        yield how
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html')
        await opt.click('#seed2'); await asyncio.sleep(1)
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/page2.html'); await asyncio.sleep(1)
        targets = [('ta', pg.locator('#ta'), lambda: pg.eval_on_selector('#ta','e=>e.value')),
                   ('ce', pg.locator('#ce'), lambda: pg.eval_on_selector('#ce','e=>e.innerText')),
                   ('iframe-body', pg.frame_locator('#fr').locator('body'), lambda: pg.frame_locator('#fr').locator('body').inner_text())]
        for name, loc, get in targets:
            await loc.click()
            await pg.keyboard.type('/geral /abd'); await asyncio.sleep(0.3)
            async for how in clear_and_type(pg):
                v = await get()
                print(name, how, 'OK' if v.startswith('ACV:') and 'Otoscopia' in v else 'FAIL '+repr(v[:60]))
        await ctx.close()
asyncio.run(main())
