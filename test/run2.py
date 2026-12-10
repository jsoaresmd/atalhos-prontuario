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
        print('rows', await opt.locator('#list tr').count())
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        # plain still works
        await pg.click('#ta'); await pg.keyboard.type('A /acv B ')
        # form /sv
        await pg.keyboard.type('/sv'); await asyncio.sleep(0.5)
        for i,v in enumerate(['120x80','72','16','36.5','98','70']):
            await pg.keyboard.type(v)
            if i<5: await pg.keyboard.press('Tab')
        await pg.keyboard.press('Enter'); await asyncio.sleep(0.3)
        print('TA:', await pg.eval_on_selector('#ta','e=>e.value'))
        # /exame in iframe: modal should appear in top doc
        fr = pg.frame_locator('#fr'); await fr.locator('#ta2').click(); await pg.keyboard.type('/exame'); await asyncio.sleep(0.5)
        print('modal in top:', await pg.evaluate("!!document.getElementById('atalhos-prontuario-modal')"))
        # turn on ACV and Otoscopia
        await pg.evaluate("""()=>{const r=document.getElementById('atalhos-prontuario-modal').shadowRoot;
          for(const l of r.querySelectorAll('.tgh')){ if(['ACV','Otoscopia'].includes(l.textContent)) l.querySelector('input').click(); } }""")
        await pg.screenshot(path='/home/claude/test/modal.png')
        await pg.evaluate("document.getElementById('atalhos-prontuario-modal').shadowRoot.querySelector('.p').click()")
        await asyncio.sleep(0.3)
        print('IFRAME:', repr(await fr.locator('#ta2').input_value()))
        # contenteditable with /retpsi, cancel with Esc
        await pg.click('#ce'); await pg.keyboard.type('/retpsi'); await asyncio.sleep(0.4); await pg.keyboard.press('Escape')
        await asyncio.sleep(0.2); print('CE after esc:', await pg.eval_on_selector('#ce','e=>e.innerText'))
        await pg.keyboard.type(' /alarmes'); await asyncio.sleep(0.4)
        await pg.evaluate("""()=>{const r=document.getElementById('atalhos-prontuario-modal').shadowRoot;
          for(const l of r.querySelectorAll('.tgh')){ if(l.textContent==='Dengue') l.querySelector('input').click(); } r.querySelector('.p').click(); }""")
        await asyncio.sleep(0.3); print('CE:', await pg.eval_on_selector('#ce','e=>e.innerText'))
        await ctx.close()
asyncio.run(main())
