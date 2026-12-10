import asyncio, tempfile
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            viewport={'width':1440,'height':900}, args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); errs=[]; opt.on('pageerror', lambda e: errs.append(str(e)))
        await opt.set_viewport_size({'width':1440,'height':900})
        await opt.goto(f'chrome-extension://{ext_id}/options.html'); await asyncio.sleep(0.5)
        await opt.click('#new'); await opt.fill('#f-title','Peso'); await opt.fill('#f-sc','/pesox')
        await opt.click('#rich'); await opt.keyboard.type('Sinais: ')
        await opt.click('[data-t=text]'); await asyncio.sleep(0.2)
        await opt.fill('#dlg-body input[type=text] >> nth=0','Peso')
        await opt.fill('.wrap-grid input >> nth=0','Peso'); await opt.fill('.wrap-grid input >> nth=1','kg')
        await opt.screenshot(path='/home/claude/test/wrap-dialog.png')
        await opt.click('#dlg-ok'); await asyncio.sleep(0.2)
        print('code:', await opt.input_value('#f-text'))
        await opt.click('.tab[data-tab=text]'); print('vazio:', repr(await opt.inner_text('#pv-out')))
        await opt.click('.tab[data-tab=form]'); await opt.fill('#pv-form input[type=text] >> nth=0','72')
        await opt.click('.tab[data-tab=text]'); print('cheio:', repr(await opt.inner_text('#pv-out')))
        # editar e conferir que mantém antes/depois
        await opt.click('#rich .chipf >> nth=0'); await asyncio.sleep(0.2)
        print('edit before/after:', await opt.input_value('.wrap-grid input >> nth=0'), '|', await opt.input_value('.wrap-grid input >> nth=1'))
        await opt.click('#dlg-ok'); print('code2:', await opt.input_value('#f-text'))
        print('errors', errs)
        await ctx.close()
asyncio.run(main())
