import asyncio, tempfile, json
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
OLD=json.load(open('/home/claude/atalhos-completos.json'))  # 1.4.0 com /rx na conta
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            viewport={'width':1440,'height':900}, args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); errs=[]; opt.on('pageerror', lambda e: errs.append(str(e)))
        await opt.goto(f'chrome-extension://{ext_id}/options.html'); await asyncio.sleep(0.5)
        await opt.evaluate("(l)=>{const o={}; for(const s of l) o['snip:'+s.shortcut]={title:s.title,text:s.text,folder:s.folder,icon:s.icon}; return chrome.storage.sync.set(o)}", OLD)
        b0 = await opt.evaluate("chrome.storage.sync.getBytesInUse(null)")
        await opt.reload(); await asyncio.sleep(1.5)
        b1 = await opt.evaluate("chrome.storage.sync.getBytesInUse(null)")
        print('bytes antes/depois', b0, b1)
        print('topo:', await opt.inner_text('#count'))
        # editar /rxamox (override) e esconder /rxnapro
        await opt.fill('#q','rxamox'); await asyncio.sleep(0.3); await opt.click('.item:has-text("/rxamox")'); await asyncio.sleep(0.3)
        await opt.fill('#f-title','Receita – Amoxicilina (minha)'); await opt.keyboard.press('Control+s'); await asyncio.sleep(0.8)
        print('restore visível:', await opt.is_visible('#restore'))
        await opt.fill('#q','rxnapro'); await asyncio.sleep(0.3); await opt.click('.item:has-text("/rxnapro")'); await asyncio.sleep(0.3)
        await opt.click('#del'); await opt.click('#dlg-ok'); await asyncio.sleep(0.8)
        await opt.fill('#q',''); await asyncio.sleep(0.3)
        print('topo2:', await opt.inner_text('#count'))
        await opt.screenshot(path='/home/claude/test/lib-list.png')
        # na página
        d = await ctx.new_page(); await d.goto('file:///home/claude/test/page.html'); await asyncio.sleep(1)
        await d.click('#ta'); await d.keyboard.type('/rxdulox'); await asyncio.sleep(0.4); await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        await d.keyboard.type(' /rxnapro ok'); await asyncio.sleep(0.3)
        print('page:', (await d.eval_on_selector('#ta','e=>e.value')).replace('\n',' / '))
        # mostrar escondidos
        await opt.bring_to_front(); await opt.click('#more'); await opt.click('[data-act=unhide]'); await asyncio.sleep(0.8)
        print('topo3:', await opt.inner_text('#count'))
        print('errors', errs)
        await ctx.close()
asyncio.run(main())
