import asyncio, tempfile
from PIL import Image
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
OUT='/home/claude/loja/'
def rgb(path):
    Image.open(path).convert('RGB').save(path)
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            viewport={'width':1280,'height':800}, args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        pg = await ctx.new_page(); await pg.set_viewport_size({'width':1280,'height':800})
        await pg.goto('file:///home/claude/test/shots/hero.html'); await pg.screenshot(path=OUT+'1-atalhos.png'); rgb(OUT+'1-atalhos.png')
        await pg.set_viewport_size({'width':440,'height':280})
        await pg.goto('file:///home/claude/test/shots/promo.html'); await asyncio.sleep(0.3); await pg.screenshot(path=OUT+'bloco-promocional-440x280.png'); rgb(OUT+'bloco-promocional-440x280.png')
        opt = await ctx.new_page(); await opt.set_viewport_size({'width':1280,'height':800})
        await opt.goto(f'chrome-extension://{ext_id}/options.html'); await opt.click('#seed2'); await asyncio.sleep(1)
        await opt.click('text=Formulários >> nth=0'); await opt.click('.item:has-text("/teste")'); await asyncio.sleep(0.5)
        await opt.screenshot(path=OUT+'3-tela-de-criacao.png'); rgb(OUT+'3-tela-de-criacao.png')
        d = await ctx.new_page(); await d.set_viewport_size({'width':1280,'height':800})
        await d.goto('file:///home/claude/test/demo.html'); await asyncio.sleep(1)
        await d.click('#ed'); await d.keyboard.type('Dor de garganta há 2 dias.'); await d.keyboard.press('Enter')
        await d.keyboard.type('/exame'); await asyncio.sleep(0.5)
        await d.evaluate("""()=>{const r=document.getElementById('atalhos-prontuario-modal').shadowRoot;
          for(const l of r.querySelectorAll('.tgh')){ if(['Geral','Oroscopia','Pescoço','ACV','AR'].includes(l.textContent)) l.querySelector('input').click(); } }""")
        await asyncio.sleep(0.3)
        await d.screenshot(path=OUT+'2-formulario.png'); rgb(OUT+'2-formulario.png')
        await ctx.close()
asyncio.run(main())
