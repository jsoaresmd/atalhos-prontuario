import asyncio, tempfile, json
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
TESTE = json.load(open('/home/claude/atalhos-teste.json'))
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html')
        await opt.click('#seed2'); await asyncio.sleep(0.5)
        await opt.evaluate("(l)=>{const o={}; for(const s of l) o['snip:'+s.shortcut]={title:s.title,text:s.text}; return chrome.storage.sync.set(o)}", TESTE)
        await opt.evaluate("chrome.storage.sync.set({'cfg:debug':true})"); await asyncio.sleep(0.5); await opt.evaluate("chrome.storage.sync.set({'cfg:debug':false})"); await asyncio.sleep(0.5)
        pg = await ctx.new_page(); await pg.goto('file:///home/claude/test/ipmblur.html'); await asyncio.sleep(3)
        ed = pg.frame_locator('#fr').frame_locator('#ed').locator('body')
        await ed.click(); await pg.keyboard.press('End'); await pg.keyboard.type('/exame'); await asyncio.sleep(0.4)
        await pg.keyboard.press('Enter'); await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.4)
        await pg.keyboard.type(' fim /teste'); await asyncio.sleep(0.4)
        await pg.keyboard.type('Maria'); await pg.keyboard.press('Tab'); await pg.keyboard.type('tosse ha 3 dias'); await pg.keyboard.press('Tab')
        await pg.keyboard.press('ArrowDown')  # Humor -> deprimido
        await pg.keyboard.press('Tab'); await pg.keyboard.press('Space'); await pg.keyboard.press('Tab'); await pg.keyboard.press('Space')  # febre, tosse
        await pg.keyboard.press('Control+Enter'); await asyncio.sleep(0.4)
        await pg.keyboard.type('X')
        print('editor:', (await ed.inner_text()).replace('\n',' ⏎ '))
        print('badge:', await pg.evaluate("!!document.getElementById('atalhos-prontuario-diag')"))
        await ctx.close()
asyncio.run(main())
