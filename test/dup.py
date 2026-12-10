import asyncio, tempfile
from playwright.async_api import async_playwright
A='/home/claude/atalhos-prontuario'; B='/tmp/ap2'
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            args=[f'--disable-extensions-except={A},{B}', f'--load-extension={A},{B}', '--headless=new'])
        await asyncio.sleep(3)
        for sw in ctx.service_workers:
            ext_id = sw.url.split('/')[2]
            opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html'); await asyncio.sleep(0.5)
            await opt.click('#seed2'); await asyncio.sleep(0.8); await opt.close()
        print('extensões:', len(ctx.service_workers))
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        await pg.click('#ta'); await pg.keyboard.type('/crianca x'); await asyncio.sleep(0.3)
        print('TA:', await pg.eval_on_selector('#ta','e=>e.value'))
        await pg.click('#ce'); await pg.keyboard.type('/crianca x'); await asyncio.sleep(0.3)
        print('CE:', await pg.eval_on_selector('#ce','e=>e.innerText'))
        pg2 = await ctx.new_page(); await pg2.goto('file:///home/claude/test/ipmlike.html'); await asyncio.sleep(3)
        ed = pg2.frame_locator('#fr').frame_locator('#ed').locator('body')
        await ed.click(); await pg2.keyboard.type('/crianca x'); await asyncio.sleep(0.4)
        print('IPM:', await ed.inner_text())
        await ctx.close()
asyncio.run(main())
