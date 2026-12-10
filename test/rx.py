import asyncio, tempfile, json
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
RX=json.load(open('/home/claude/receitas/atalhos-receitas.json'))
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            viewport={'width':1280,'height':800}, args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html'); await asyncio.sleep(0.5)
        await opt.evaluate("(l)=>{const o={}; for(const s of l) o['snip:'+s.shortcut]={title:s.title,text:s.text,folder:s.folder,icon:s.icon}; return chrome.storage.sync.set(o)}", RX)
        await asyncio.sleep(0.5)
        d = await ctx.new_page(); await d.goto('file:///home/claude/test/demo.html'); await asyncio.sleep(1)
        await d.click('#ed')
        await d.keyboard.type('/rxamox'); await asyncio.sleep(0.4); await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        await d.keyboard.press('Enter'); await d.keyboard.type('/rxdipi'); await asyncio.sleep(0.4)
        await d.keyboard.press('Enter')  # liga nome comercial (1º campo = checkbox)
        await d.keyboard.press('Tab'); await d.keyboard.type('Novalgina'); await asyncio.sleep(0.2)
        await d.screenshot(path='/home/claude/receitas/exemplo-janela.png')
        await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        await d.keyboard.press('Enter'); await d.keyboard.type('/rxivermec'); await asyncio.sleep(0.4); await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
        print(await d.eval_on_selector('#ed','e=>e.innerText'))
        await ctx.close()
asyncio.run(main())
