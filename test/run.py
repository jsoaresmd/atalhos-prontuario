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
        opt = await ctx.new_page()
        await opt.goto(f'chrome-extension://{ext_id}/options.html')
        await opt.click('#seed2'); await asyncio.sleep(1)
        print('rows', await opt.locator('#list tr').count())
        pg = await ctx.new_page()
        await pg.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        await pg.click('#ta')
        await pg.keyboard.type('Exame: /oto /al x /alerg /semnet')
        print('TA:', await pg.eval_on_selector('#ta','e=>e.value'))
        await pg.click('#ce'); await pg.keyboard.type('/acv e /pes fim')
        print('CE:', await pg.eval_on_selector('#ce','e=>e.innerText'))
        fr = pg.frame_locator('#fr'); await fr.locator('#ta2').click(); await pg.keyboard.type('/geral')
        print('IFRAME:', await fr.locator('#ta2').input_value())
        await ctx.close()
asyncio.run(main())
