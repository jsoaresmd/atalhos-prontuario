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
        await opt.screenshot(path='test/ui0.png')
        await opt.click('#seed2'); await asyncio.sleep(1)
        await opt.click('text=Exame físico >> nth=0'); await asyncio.sleep(0.3)
        await opt.click(".item:has-text(\"/acv\")"); await asyncio.sleep(0.5)
        await opt.screenshot(path='test/ui1.png')
        await opt.click('text=Formulários >> nth=0'); await asyncio.sleep(0.3)
        await opt.click('.item:has-text("/teste")'); await asyncio.sleep(0.5)
        await opt.screenshot(path='test/ui2.png')
        # novo atalho com menu
        await opt.click('#new'); await opt.fill('#f-title','Humor'); await opt.fill('#f-sc','/humor')
        await opt.click('#f-text'); await opt.keyboard.type('Humor ')
        await opt.click('[data-t=menu]'); await asyncio.sleep(0.2)
        await opt.fill('#dlg-body input[type=text] >> nth=0', 'Humor')
        await opt.fill('#dlg-body .opt input[type=text] >> nth=0', 'eutímico')
        await opt.fill('#dlg-body .opt input[type=text] >> nth=1', 'deprimido')
        await opt.click('.add-opt'); await opt.fill('#dlg-body .opt input[type=text] >> nth=2', 'ansioso')
        await opt.screenshot(path='test/ui3.png')
        await opt.click('#dlg-ok'); await asyncio.sleep(0.3)
        await opt.keyboard.type('. ')
        await opt.click('#f-icon'); await asyncio.sleep(0.2); await opt.click('#emoji-pop button >> nth=7')
        await opt.keyboard.press('Control+s'); await asyncio.sleep(0.6)
        await opt.screenshot(path='test/ui4.png')
        print('text:', await opt.input_value('#f-text'))
        n = await opt.evaluate("chrome.storage.sync.get('snip:/humor')"); print('saved:', n)
        # editar via duplo clique
        # duplo clique no menu para editar
        box = await opt.evaluate("(()=>{const t=document.getElementById('f-text'); return t.value.indexOf('formmenu')})()")
        await opt.evaluate("(i)=>{const t=document.getElementById('f-text'); t.focus(); t.setSelectionRange(i+3,i+3);}", box)
        await opt.dispatch_event('#f-text','dblclick'); await asyncio.sleep(0.3)
        print('dialog open:', await opt.is_visible('#dlg'), await opt.input_value('#dlg-body input[type=text] >> nth=0'))
        await opt.click('.add-opt'); await opt.fill('#dlg-body .opt input[type=text] >> nth=3', 'irritável'); await opt.click('#dlg-ok'); await asyncio.sleep(0.2)
        print('edited:', await opt.input_value('#f-text'))
        print('errors:', errs)
        # modal na página
        pg = await ctx.new_page(); await pg.set_viewport_size({'width':1440,'height':900})
        await pg.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        await pg.click('#ce'); await pg.keyboard.type('/teste'); await asyncio.sleep(0.5)
        await pg.screenshot(path='test/ui5.png')
        await ctx.close()
asyncio.run(main())
