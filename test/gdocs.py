# Google Docs (imitação): atalho simples, atalho prefixo de outro, formulário e cancelamento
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
        pg = await ctx.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/test/gdocs.html'); await asyncio.sleep(1)
        fr = pg.frame_locator('#tet'); await fr.locator('#ed').click()
        model = lambda: pg.eval_on_selector('#model','e=>e.textContent')
        await pg.keyboard.type('A /acv B'); await asyncio.sleep(0.4)
        m1 = await model(); print('simples:', repr(m1))
        await pg.keyboard.type(' /ret '); await asyncio.sleep(0.4)
        await pg.keyboard.press('Escape'); await asyncio.sleep(0.3)
        print('apos /ret:', repr((await model())[-80:]))
        await pg.keyboard.type(' /sv'); await asyncio.sleep(0.5)
        print('modal:', await pg.evaluate("!!document.getElementById('atalhos-prontuario-modal')"))
        for i,v in enumerate(['120x80','72']):
            await pg.keyboard.type(v); await pg.keyboard.press('Tab')
        await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.5)
        m3 = await model(); print('form:', repr(m3[-120:]))
        await pg.keyboard.type('Z'); await asyncio.sleep(0.2)
        print('digita depois:', repr((await model())[-20:]))
        await pg.keyboard.type(' /exame'); await asyncio.sleep(0.5); await pg.keyboard.press('Escape'); await asyncio.sleep(0.3)
        print('cancelado:', repr((await model())[-12:]))
        print('erros:', errs)
        assert '/acv' not in m1 and 'B' in m1 and '/sv' not in m3 and '120x80' in m3, 'falhou'
        await ctx.close()
asyncio.run(main())
