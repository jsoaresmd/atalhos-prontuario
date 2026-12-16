// Bloco de consulta: escrever com atalhos e copiar para prontuários fora do navegador.
// O rascunho fica só neste computador (chrome.storage.local) e é apagado ao "Copiar e limpar".
// Editor rico: o negrito das receitas é mantido ao colar em programas que aceitam formatação.
(() => {
  const $ = (id) => document.getElementById(id);
  const ed = $('txt');
  const KEY = 'bloco:html';
  let saveTimer = null;
  let lastCleared = null;
  let toastTimer = null;

  const plain = () => ed.innerText.replace(/ /g, ' ').replace(/\n{3,}/g, '\n\n').replace(/\s+$/, '');
  const isEmpty = () => !ed.textContent.trim();

  function updateCount() {
    const n = ed.textContent.length;
    $('count').textContent = n === 1 ? '1 caractere' : n + ' caracteres';
    $('copy').disabled = isEmpty();
    $('copyclear').disabled = isEmpty();
    $('clear').disabled = !ed.innerHTML;
    // mantém o :empty do placeholder quando sobra só um <br>
    if (!ed.textContent && ed.innerHTML && !ed.querySelector('img')) ed.innerHTML = '';
  }

  function status(msg, ok) {
    $('status').textContent = msg;
    $('status').classList.toggle('ok', !!ok);
  }

  function save() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => {
      const html = isEmpty() ? '' : ed.innerHTML;
      chrome.storage.local.set({ [KEY]: html }, () => status(html ? 'Rascunho guardado neste computador' : 'Escreva e use seus atalhos aqui', !!html));
    }, 400);
  }

  function toast(msg, withUndo) {
    $('toast-msg').textContent = msg;
    $('undo').hidden = !withUndo;
    $('toast').hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { $('toast').hidden = true; }, withUndo ? 8000 : 2500);
  }

  function htmlForCopy() {
    const c = ed.cloneNode(true);
    c.querySelectorAll('strong').forEach((s) => { const b = document.createElement('b'); b.innerHTML = s.innerHTML; s.replaceWith(b); });
    return '<div style="font-family:Arial,sans-serif;font-size:11pt;white-space:pre-wrap">' + c.innerHTML + '</div>';
  }

  async function copyRich() {
    const text = plain();
    try {
      await navigator.clipboard.write([new ClipboardItem({
        'text/plain': new Blob([text], { type: 'text/plain' }),
        'text/html': new Blob([htmlForCopy()], { type: 'text/html' })
      })]);
      return true;
    } catch (_) {
      try { await navigator.clipboard.writeText(text); return true; } catch (__) {}
      const r = document.createRange(); r.selectNodeContents(ed);
      const s = getSelection(); s.removeAllRanges(); s.addRange(r);
      const ok = document.execCommand('copy');
      s.removeAllRanges();
      return ok;
    }
  }

  function caretToEnd() {
    ed.focus();
    const r = document.createRange(); r.selectNodeContents(ed); r.collapse(false);
    const s = getSelection(); s.removeAllRanges(); s.addRange(r);
  }

  function setHTML(h) {
    ed.innerHTML = h;
    updateCount();
    save();
  }

  async function copy(andClear) {
    if (isEmpty()) return;
    const ok = await copyRich();
    if (!ok) { toast('Não consegui copiar. Selecione o texto e use Ctrl+C.'); return; }
    if (andClear) {
      lastCleared = ed.innerHTML;
      setHTML('');
      toast('✅ Copiado e limpo. Cole no prontuário com Ctrl+V.', true);
    } else {
      toast('✅ Copiado. Cole no prontuário com Ctrl+V.');
    }
    caretToEnd();
  }

  function clearAll() {
    if (!ed.innerHTML) return;
    lastCleared = ed.innerHTML;
    setHTML('');
    toast('🗑️ Bloco limpo.', true);
    caretToEnd();
  }

  $('copyclear').onclick = () => copy(true);
  $('copy').onclick = () => copy(false);
  $('clear').onclick = clearAll;
  $('undo').onclick = () => {
    if (lastCleared == null) return;
    setHTML(lastCleared);
    lastCleared = null;
    $('toast').hidden = true;
    caretToEnd();
  };
  $('opts').onclick = () => chrome.runtime.openOptionsPage();

  // colar de fora entra como texto simples (sem fontes e cores de outros sites)
  ed.addEventListener('paste', (e) => {
    const t = e.clipboardData && e.clipboardData.getData('text/plain');
    if (t == null) return;
    e.preventDefault();
    document.execCommand('insertText', false, t);
  });
  ed.addEventListener('input', () => { updateCount(); save(); });
  let prev = '';
  setInterval(() => { if (ed.innerHTML !== prev) { prev = ed.innerHTML; updateCount(); save(); } }, 500);
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.shiftKey && e.key === 'Enter') { e.preventDefault(); copy(true); }
  });

  chrome.storage.local.get([KEY, 'bloco:texto'], (r) => {
    const h = (r && r[KEY]) || '';
    const old = r && r['bloco:texto'];
    if (h && isEmpty()) { ed.innerHTML = h; status('Rascunho anterior recuperado', true); }
    else if (old && isEmpty()) { ed.innerText = old; status('Rascunho anterior recuperado', true); }
    if (old !== undefined) chrome.storage.local.remove('bloco:texto');
    updateCount();
    caretToEnd();
  });
})();
