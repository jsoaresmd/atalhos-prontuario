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
        for sel in ['#ta','#ce']:
            await pg.click(sel)
            await pg.keyboard.type('/acv '); await pg.keyboard.type('/exame'); await asyncio.sleep(0.4)
            # liga 3 sistemas com teclado: Tab até checkbox + espaço
            await pg.evaluate("""()=>{const r=document.getElementById('atalhos-prontuario-modal').shadowRoot;
              for(const l of r.querySelectorAll('.tgh')){ if(['Geral','ACV','AR'].includes(l.textContent)) l.querySelector('input').click(); } }""")
            await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
            for sc in ['/eem','/ar','/sv']:
                await pg.keyboard.type(' '+sc); await asyncio.sleep(0.4)
            await pg.keyboard.type('1'); await pg.keyboard.press('Enter'); await asyncio.sleep(0.3)
            await pg.keyboard.type(' /alerg'); await asyncio.sleep(0.3)
            v = await pg.eval_on_selector(sel, 'e=>e.value!==undefined?e.value:e.innerText')
            print(sel, '|', v.replace('\n',' ⏎ '))
        await ctx.close()
asyncio.run(main())
