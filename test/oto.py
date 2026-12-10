import asyncio, tempfile, json
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
OTO=json.load(open('/home/claude/atalho-oto.json'))
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            viewport={'width':1440,'height':900}, args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); errs=[]; opt.on('pageerror', lambda e: errs.append(str(e)))
        await opt.set_viewport_size({'width':1440,'height':900})
        await opt.goto(f'chrome-extension://{ext_id}/options.html'); await opt.click('#seed2'); await asyncio.sleep(1)
        await opt.evaluate("(l)=>{const o={}; for(const s of l) o['snip:'+s.shortcut]={title:s.title,text:s.text,folder:s.folder,icon:s.icon}; return chrome.storage.sync.set(o)}", OTO)
        await asyncio.sleep(0.5)
        await opt.click('.item:has-text("/oto")'); await asyncio.sleep(0.5)
        await opt.screenshot(path='/home/claude/test/oto-editor.png')
        # editar o bloco Orelha direita pelo clique
        await opt.click('#rich .chipf.c-menu >> nth=0'); await asyncio.sleep(0.3)
        await opt.screenshot(path='/home/claude/test/oto-dialog.png')
        await opt.click('#dlg-cancel')
        # criar do zero pelos botões, como o usuário faria
        await opt.click('#new'); await opt.fill('#f-title','Teste UI'); await opt.fill('#f-sc','/testeui')
        await opt.click('#rich'); await opt.keyboard.type('Otoscopia: à direita, ')
        await opt.click('[data-t=menu]'); await asyncio.sleep(0.2)
        await opt.fill('#dlg-body input[type=text] >> nth=0', 'Orelha direita')
        await opt.fill('#dlg-body .o-label >> nth=0', 'Normal'); await opt.fill('#dlg-body .o-value >> nth=0', 'CAE livre, MT íntegra')
        await opt.fill('#dlg-body .o-label >> nth=1', 'Cerume impactado'); await opt.fill('#dlg-body .o-value >> nth=1', 'cerume impactado')
        await opt.click('.add-opt'); await opt.fill('#dlg-body .o-label >> nth=2', 'Alterada'); await opt.check('#dlg-body .o-ask >> nth=2')
        await opt.click('#dlg-ok'); await asyncio.sleep(0.2)
        await opt.keyboard.type('. Fim')
        print('code:', await opt.input_value('#f-text'))
        await opt.click('.tab[data-tab=text]'); print('preview:', await opt.inner_text('#pv-out'))
        await opt.click('.tab[data-tab=form]')
        await opt.select_option('#pv-form select >> nth=0', index=2); await opt.fill('#pv-form input.desc >> nth=0', 'MT hiperemiada')
        await opt.click('.tab[data-tab=text]'); print('preview alt:', await opt.inner_text('#pv-out'))
        await opt.keyboard.press('Control+s'); await asyncio.sleep(0.5)
        await opt.screenshot(path='/home/claude/test/oto-new.png')
        print('errors:', errs)
        d = await ctx.new_page(); await d.goto('file:///home/claude/test/demo.html'); await asyncio.sleep(1)
        await d.click('#ed'); await d.keyboard.type('/oto'); await asyncio.sleep(0.5)
        await d.keyboard.press('Tab')  # vai para Orelha esquerda? primeiro foco = select direita
        await d.screenshot(path='/home/claude/test/oto-page.png')
        await d.evaluate("""()=>{const r=document.getElementById('atalhos-prontuario-modal').shadowRoot; const s=r.querySelectorAll('select'); s[1].value='1'; s[1].dispatchEvent(new Event('change'));}""")
        await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        print('page:', await d.eval_on_selector('#ed','e=>e.innerText'))
        await ctx.close()
asyncio.run(main())
