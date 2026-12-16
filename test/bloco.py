import asyncio, tempfile
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            viewport={'width':560,'height':760}, args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        b = await ctx.new_page(); errs=[]; b.on('pageerror', lambda e: errs.append(str(e)))
        await b.goto(f'chrome-extension://{ext_id}/bloco.html'); await asyncio.sleep(1.5)
        print('botões desativados vazio:', await b.is_disabled('#copyclear'))
        await b.click('#txt'); await b.keyboard.type('Mãe refere tosse há 3 dias.\n/ar'); await asyncio.sleep(0.5)
        await b.keyboard.type(' \n/sv'); await asyncio.sleep(0.8)
        await b.keyboard.type('120x80'); await b.keyboard.press('Control+Enter'); await asyncio.sleep(0.6)
        v = await b.eval_on_selector('#txt','e=>e.value'); print('texto:', repr(v))
        await asyncio.sleep(1)
        await b.reload(); await asyncio.sleep(1.2)
        print('recuperado após recarregar:', await b.eval_on_selector('#txt','e=>e.value') == v, '|', await b.inner_text('#status'))
        await b.evaluate("window.__clip=null; const o=navigator.clipboard.writeText.bind(navigator.clipboard); navigator.clipboard.writeText=async(t)=>{window.__clip=t; try{await o(t)}catch(e){window.__cliperr=String(e)}}")
        await b.click('#copyclear'); await asyncio.sleep(0.6)
        clip = await b.evaluate("window.__clip"); print('erro real do clipboard:', await b.evaluate("window.__cliperr||'nenhum'"))
        print('clipboard igual:', clip == v.rstrip(), '| bloco vazio:', await b.eval_on_selector('#txt','e=>e.value')=='', '|', await b.inner_text('#toast'))
        await asyncio.sleep(0.8)
        print('storage:', await b.evaluate("chrome.storage.local.get('bloco:texto')"))
        await b.click('#undo'); await asyncio.sleep(0.3)
        print('desfazer ok:', await b.eval_on_selector('#txt','e=>e.value') == v)
        await b.screenshot(path='/home/claude/test/bloco.png')
        print('errors', errs)
        await ctx.close()
asyncio.run(main())
