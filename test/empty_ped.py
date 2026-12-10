import asyncio, tempfile, json
from playwright.async_api import async_playwright
EXT='/home/claude/atalhos-prontuario'
FILL = """(spec)=>{const r=document.getElementById('atalhos-prontuario-modal').shadowRoot;
 for(const [name,val] of Object.entries(spec)){
  const tg=[...r.querySelectorAll('.tgh')].find(l=>l.textContent===name);
  if(tg && typeof val==='boolean'){ const c=tg.querySelector('input'); if(c.checked!==val) c.click(); continue; }
  const f=[...r.querySelectorAll('.f')].find(f=>f.querySelector(':scope>label')?.textContent===name) || (tg && tg.parentElement.querySelector('.f'));
  if(!f) throw new Error('campo '+name);
  const sel=f.querySelector('select'), inp=f.querySelector('input[type=text]:not(.desc), textarea');
  if(sel){ const i=[...sel.options].findIndex(o=>o.textContent===val); sel.value=String(i); sel.dispatchEvent(new Event('change')); }
  else if(f.querySelector('.ck')){ for(const l of f.querySelectorAll('.ck label')) if(val.includes(l.textContent)) l.querySelector('input').click(); }
  else { inp.value=val; inp.dispatchEvent(new Event('input')); }
 }}"""
CASES = [
 ('/pedrenova', {'Quadro':'TDAH','Idade':'9','Escola':'melhora do rendimento','Peso':'30','Estatura':'135'}),
 ('/pedrenova', {}),
 ('/pedpsi', {}),
 ('/sv', {'PA':'120x80','Peso':'70'}),
 ('/sv', {}),
 ('/rotina', {'Comorbidades':['HAS','DM2'],'PA':'130x80'}),
 ('/renovapsi', {'Quadro':'TAG','Sono':'preservado','Conduta':'mantido esquema atual'}),
 ('/oto', {'Orelha esquerda':'—'}),
 ('/oto', {'Orelha direita':'—','Orelha esquerda':'—'}),
 ('/exame', {'ACV':True,'AR':True}),
 ('/rxamox', {'Quantidade':''}),
 ('/rxamox', {'Nome comercial (opcional)':'Amoxil'}),
 ('/teste', {'Paciente':'Maria'}),
]
async def main():
    async with async_playwright() as p:
        ctx = await p.chromium.launch_persistent_context(tempfile.mkdtemp(), executable_path='/usr/bin/google-chrome', headless=True,
            args=[f'--disable-extensions-except={EXT}', f'--load-extension={EXT}', '--headless=new'])
        await asyncio.sleep(2)
        sw = ctx.service_workers[0] if ctx.service_workers else await ctx.wait_for_event('serviceworker')
        ext_id = sw.url.split('/')[2]
        opt = await ctx.new_page(); await opt.goto(f'chrome-extension://{ext_id}/options.html'); await opt.click('#seed2'); await asyncio.sleep(1)
        import json as _j
        PED=_j.load(open('/home/claude/atalhos-psiquiatria-crianca.json'))
        await opt.evaluate("(l)=>{const o={}; for(const s of l) o['snip:'+s.shortcut]={title:s.title,text:s.text,folder:s.folder,icon:s.icon}; return chrome.storage.sync.set(o)}", PED); await asyncio.sleep(0.5)
        for sc, spec in CASES:
            d = await ctx.new_page(); await d.goto('file:///home/claude/test/page.html'); await asyncio.sleep(0.8)
            await d.click('#ta'); await d.keyboard.type(sc); await asyncio.sleep(0.4)
            try:
                await d.evaluate(FILL, spec)
            except Exception as e:
                print('ERRO', sc, e); await d.close(); continue
            await d.keyboard.press('Control+Enter'); await asyncio.sleep(0.3)
            v = await d.eval_on_selector('#ta','e=>e.value')
            print('==', sc, spec); print(v if v else '(vazio)')
            await d.close()
        await ctx.close()
asyncio.run(main())
