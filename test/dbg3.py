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
        for page in ['page.html','hostile.html']:
            pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/'+page); await asyncio.sleep(1)
            await pg.click('#ce'); await pg.keyboard.type('/exame'); await asyncio.sleep(0.4)
            st = "()=>{const r=document.getElementById('atalhos-prontuario-modal')?.shadowRoot; if(!r) return 'no modal'; return [r.activeElement?.type, [...r.querySelectorAll('.tgh input')].map(c=>c.checked?1:0).join('')].join(' ')}"
            print(page, 'before', await pg.evaluate(st))
            await pg.keyboard.press('Enter'); print(page, 'after Enter', await pg.evaluate(st))
            await pg.keyboard.press('Tab'); await pg.keyboard.press('Tab'); await pg.keyboard.press('Enter'); print(page, 'after Tab Tab Enter', await pg.evaluate(st))
            await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
            print(page, 'result', repr(await pg.eval_on_selector('#ce','e=>e.innerText'))[:120])
        await ctx.close()
asyncio.run(main())
