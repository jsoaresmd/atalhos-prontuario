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
        # páginas comuns: textarea sem marcação, editor rico com negrito
        d = await ctx.new_page(); await d.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        await d.click('#ta'); await d.keyboard.type('/rxsertra'); await asyncio.sleep(0.5); await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.4)
        print('textarea:', repr(await d.eval_on_selector('#ta','e=>e.value')))
        await d.click('#ce'); await d.keyboard.type(' /rxsertra'); await asyncio.sleep(0.5); await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.4)
        print('editor rico:', (await d.eval_on_selector('#ce','e=>e.innerHTML'))[-260:])
        b = await ctx.new_page(); errs=[]; b.on('pageerror', lambda e: errs.append(str(e)))
        await b.goto(f'chrome-extension://{ext_id}/bloco.html'); await asyncio.sleep(1.5)
        print('vazio desativado:', await b.is_disabled('#copyclear'))
        await b.click('#txt'); await b.keyboard.type('Mãe refere tosse há 3 dias.\n/ar'); await asyncio.sleep(0.5)
        await b.keyboard.type(' \n/rxamox'); await asyncio.sleep(0.6); await b.keyboard.press('Control+Enter'); await asyncio.sleep(0.6)
        h = await b.eval_on_selector('#txt','e=>e.innerHTML'); print('bloco html:', h)
        await asyncio.sleep(1); await b.reload(); await asyncio.sleep(1.2)
        print('recuperado:', await b.eval_on_selector('#txt','e=>e.innerHTML') == h)
        await b.evaluate("""window.__c={}; navigator.clipboard.write=async(items)=>{for(const it of items){for(const t of it.types){window.__c[t]=await (await it.getType(t)).text()}}}; 0""")
        await b.click('#copyclear'); await asyncio.sleep(0.6)
        c = await b.evaluate('window.__c'); print('copiado texto:', repr(c.get('text/plain'))); print('copiado html tem <b>:', '<b>' in (c.get('text/html') or ''))
        print('vazio após copiar:', await b.eval_on_selector('#txt','e=>e.innerHTML')=='')
        await b.click('#undo'); await asyncio.sleep(0.3); print('desfazer:', await b.eval_on_selector('#txt','e=>e.innerHTML')==h)
        await b.screenshot(path='/home/claude/test/bloco.png')
        print('errors', errs)
        await ctx.close()
asyncio.run(main())
