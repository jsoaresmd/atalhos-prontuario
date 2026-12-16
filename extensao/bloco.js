// Bloco de consulta: escrever com atalhos e copiar para prontuários fora do navegador.
// O rascunho fica só neste computador (chrome.storage.local) e é apagado ao "Copiar e limpar".
(() => {
  const $ = (id) => document.getElementById(id);
  const txt = $('txt');
  const KEY = 'bloco:texto';
  let saveTimer = null;
  let lastCleared = null;
  let toastTimer = null;

  function updateCount() {
    const n = txt.value.length;
    $('count').textContent = n === 1 ? '1 caractere' : n + ' caracteres';
    const empty = !txt.value.trim();
    $('copy').disabled = empty;
    $('copyclear').disabled = empty;
    $('clear').disabled = !txt.value;
  }

  function status(msg, ok) {
    $('status').textContent = msg;
    $('status').classList.toggle('ok', !!ok);
  }

  function save() {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => {
      chrome.storage.local.set({ [KEY]: txt.value }, () => status(txt.value ? 'Rascunho guardado neste computador' : 'Escreva e use seus atalhos aqui', !!txt.value));
    }, 400);
  }

  function toast(msg, withUndo) {
    $('toast-msg').textContent = msg;
    $('undo').hidden = !withUndo;
    $('toast').hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { $('toast').hidden = true; }, withUndo ? 8000 : 2500);
  }

  async function copyText(t) {
    try {
      await navigator.clipboard.writeText(t);
      return true;
    } catch (_) {
      const sel = [txt.selectionStart, txt.selectionEnd];
      txt.select();
      const ok = document.execCommand('copy');
      txt.setSelectionRange(sel[0], sel[1]);
      return ok;
    }
  }

  function setText(t) {
    txt.value = t;
    updateCount();
    save();
  }

  async function copy(andClear) {
    const t = txt.value.replace(/\s+$/, '');
    if (!t.trim()) return;
    const ok = await copyText(t);
    if (!ok) { toast('Não consegui copiar. Selecione o texto e use Ctrl+C.'); return; }
    if (andClear) {
      lastCleared = txt.value;
      setText('');
      toast('✅ Copiado e limpo. Cole no prontuário com Ctrl+V.', true);
    } else {
      toast('✅ Copiado. Cole no prontuário com Ctrl+V.');
    }
    txt.focus();
  }

  function clearAll() {
    if (!txt.value) return;
    lastCleared = txt.value;
    setText('');
    toast('🗑️ Bloco limpo.', true);
    txt.focus();
  }

  $('copyclear').onclick = () => copy(true);
  $('copy').onclick = () => copy(false);
  $('clear').onclick = clearAll;
  $('undo').onclick = () => {
    if (lastCleared == null) return;
    setText(lastCleared);
    lastCleared = null;
    $('toast').hidden = true;
    txt.focus();
  };
  $('opts').onclick = () => chrome.runtime.openOptionsPage();

  txt.addEventListener('input', () => { updateCount(); save(); });
  // atalhos com formulário inserem o texto por fora: confere mudanças a cada meio segundo
  let prev = '';
  setInterval(() => { if (txt.value !== prev) { prev = txt.value; updateCount(); save(); } }, 500);
  document.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.shiftKey && e.key === 'Enter') { e.preventDefault(); copy(true); }
  });

  chrome.storage.local.get(KEY, (r) => {
    if (r && r[KEY] && !txt.value) {
      txt.value = r[KEY];
      status('Rascunho anterior recuperado', true);
    }
    updateCount();
    txt.focus();
    txt.setSelectionRange(txt.value.length, txt.value.length);
  });
})();
