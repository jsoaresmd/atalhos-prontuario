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
        await opt.goto(f'chrome-extension://{ext_id}/options.html'); await asyncio.sleep(0.5)
        await opt.evaluate("chrome.storage.sync.set({'snip:/velho':{title:'Velho',text:'x'}, 'snip:/oto':{title:'Oto antigo',text:'antigo'}})"); await asyncio.sleep(0.5)
        await opt.click('#more'); await opt.click('[data-act=reset]'); await asyncio.sleep(0.3)
        await opt.click('#dlg-ok'); await asyncio.sleep(1.5)
        all_ = await opt.evaluate("chrome.storage.sync.get(null)")
        keys=[k for k in all_ if k.startswith('snip:')]
        print('count', len(keys), '/velho' in str(keys), all_['snip:/oto']['text'][:40], 'snip:/renovapsi' in all_, 'snip:/rxamox' in all_)
        print('folders', sorted({v.get('folder') for k,v in all_.items() if k.startswith('snip:')}))
        print('errors', errs)
        await ctx.close()
asyncio.run(main())
