(() => {
  let snippets = {};
  let titles = {};
  let shortcuts = [];
  let busy = false;
  let modalOpen = false;
  let modalHost = null;
  let modalKey = null;
  let typed = '';
  let debug = false;
  let badge = null;
  function diag(info) {
    if (!debug) return;
    try {
      let doc = document;
      try { if (window.top.document && window.top.document.body) doc = window.top.document; } catch (_) {}
      badge = doc.getElementById('atalhos-prontuario-diag');
      if (!badge) {
        badge = doc.createElement('div');
        badge.id = 'atalhos-prontuario-diag';
        badge.style.cssText = 'position:fixed;right:8px;bottom:8px;z-index:2147483646;background:#111827;color:#fff;font:12px/1.4 monospace;padding:6px 8px;border-radius:6px;max-width:420px;white-space:pre-wrap;pointer-events:none;opacity:.9';
        doc.body.appendChild(badge);
      }
      badge.textContent = new Date().toLocaleTimeString() + (window === window.top ? ' [página]' : ' [quadro interno]') + '\n' + info;
    } catch (_) {}
  }
  const tail = (t) => JSON.stringify((t || '').slice(-12));
  const onKeyDown = (e) => {
    if (!e.isTrusted) return; // teclas simuladas pela própria extensão (Google Docs)
    busy = false;
    if (modalKey && modalHost && e.composedPath && e.composedPath().includes(modalHost)) { modalKey(e); return; }
    if (e.ctrlKey || e.metaKey || e.altKey) { typed = ''; return; }
    if (e.key === 'Backspace') typed = typed.slice(0, -1);
    else if (e.key && e.key.length === 1) typed = (typed + e.key).slice(-40);
    else if (e.key !== 'Shift' && e.key !== 'CapsLock' && e.key !== 'Dead') typed = '';
  };
  const onMouseDown = () => { typed = ''; };
  const HOST_ID = 'atalhos-prontuario-modal';

  function load() {
    try { if (!chrome.runtime || !chrome.runtime.id) return; } catch (_) { return; }
    chrome.storage.sync.get(null, (all) => {
      if (chrome.runtime.lastError || !all) return;
      const next = {};
      const tnext = {};
      for (const [k, v] of Object.entries(all || {})) {
        if (k.startsWith('snip:') && v && typeof v.text === 'string') {
          next[k.slice(5)] = v.text;
          tnext[k.slice(5)] = { title: v.title || '', icon: v.icon || '' };
        }
      }
      // biblioteca embutida: vale quando não há versão editada nem foi escondida
      const hiddenSet = new Set(Object.keys(all || {}).filter((k) => k.startsWith('hide:')).map((k) => k.slice(5)));
      for (const lib of (self.ATALHOS_BIBLIOTECA || [])) {
        if (hiddenSet.has(lib.shortcut)) continue;
        if (lib.shortcut in next) {
          const nq = (t) => String(t || '').replace(/(name=(?:Quantidade|Duração); default=)[^;}]*/g, '$1');
          const st = all && all['snip:' + lib.shortcut];
          const legacy = st && (!st.folder || st.folder === 'Receitas');
          const same = st && st.text && (st.title || '') === lib.title && (lib.text.startsWith(st.text) || (legacy && nq(lib.text).startsWith(nq(st.text))));
          if (!same) continue;
        }
        next[lib.shortcut] = lib.text;
        tnext[lib.shortcut] = { title: lib.title || '', icon: lib.icon || '' };
      }
      snippets = next;
      titles = tnext;
      debug = !!(all && all['cfg:debug']);
      if (!debug) {
        try {
          let d = document;
          try { if (window.top.document) d = window.top.document; } catch (_) {}
          const b = d.getElementById('atalhos-prontuario-diag');
          if (b) b.remove();
        } catch (_) {}
      }
      shortcuts = Object.keys(next).sort((a, b) => b.length - a.length);
    });
  }
  load();
  chrome.storage.onChanged.addListener((_, area) => { if (area === 'sync') load(); });

  // ---------- detecção do atalho ----------
  const isPrefixOfOther = (sc) => shortcuts.some((o) => o !== sc && o.startsWith(sc));
  const boundary = () => true;

  function findMatch(before) {
    for (const sc of shortcuts) {
      if (isPrefixOfOther(sc)) {
        for (const sp of [' ', ' ']) {
          if (before.endsWith(sc + sp) && boundary(before, before.length - sc.length - 1)) {
            return { sc, remove: sc.length + 1, suffix: sp };
          }
        }
      } else if (before.endsWith(sc) && boundary(before, before.length - sc.length)) {
        return { sc, remove: sc.length, suffix: '' };
      }
    }
    return null;
  }

  const { finalize, hasForm, buildFields, FORM_CSS } = AtalhosEngine;

  // ---------- janela do formulário ----------
  function openForm(sc, tpl, onDone) {
    let doc = document;
    try { if (window.top.document && window.top.document.body) doc = window.top.document; } catch (_) {}
    const old = doc.getElementById(HOST_ID);
    if (old) old.remove();

    const host = doc.createElement('div');
    host.id = HOST_ID;
    host.style.cssText = 'position:fixed;inset:0;z-index:2147483647;';
    const root = host.attachShadow({ mode: 'open' });
    const CSS = FORM_CSS + `
      .ov{position:fixed;inset:0;background:rgba(15,23,42,.38);display:flex;align-items:flex-start;justify-content:center;padding-top:7vh;font:14px/1.45 system-ui,-apple-system,'Segoe UI',sans-serif;color:#1f2933;animation:fade .12s ease-out}
      @keyframes fade{from{opacity:0}to{opacity:1}}
      @keyframes pop{from{transform:translateY(8px) scale(.98);opacity:0}to{transform:none;opacity:1}}
      .pn{background:#fff;border-radius:14px;box-shadow:0 24px 60px rgba(15,23,42,.28);width:min(580px,94vw);max-height:84vh;display:flex;flex-direction:column;overflow:hidden;animation:pop .16s ease-out}
      .hd{display:flex;align-items:center;gap:10px;padding:14px 18px;background:linear-gradient(135deg,#1f6f5c,#2b8a74);color:#fff}
      .ic{font-size:22px;line-height:1;width:36px;height:36px;display:grid;place-items:center;background:rgba(255,255,255,.16);border-radius:10px}
      .tt{font-weight:650;font-size:15px}
      .sc{font:12px ui-monospace,monospace;background:rgba(255,255,255,.18);padding:2px 8px;border-radius:999px;margin-left:auto}
      .bd{padding:16px 18px;overflow:auto}
      .pvl{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#7b8794;margin:6px 0 6px}
      .pv{white-space:pre-wrap;background:#f6f8fa;border:1px dashed #d3dae1;border-radius:10px;padding:10px 12px;font-size:13px;color:#3e4c59;max-height:150px;overflow:auto}
      .ft{padding:12px 18px;border-top:1px solid #eef1f4;display:flex;justify-content:space-between;align-items:center;gap:8px;background:#fbfcfd}
      .ft small{color:#7b8794;font-size:12px}
      .ft small b{font-weight:600;color:#52606d;background:#eef1f4;border-radius:4px;padding:0 4px}
      button{font:inherit;padding:8px 16px;border-radius:8px;border:1px solid #d3dae1;background:#fff;cursor:pointer;font-weight:600;color:#3e4c59}
      button:hover{background:#f3f5f7}
      button.p{background:#1f6f5c;border-color:#1f6f5c;color:#fff}
      button.p:hover{background:#185a4a}`;
    try {
      const sheet = new CSSStyleSheet();
      sheet.replaceSync(CSS);
      root.adoptedStyleSheets = [sheet];
    } catch (_) {
      const st = doc.createElement('style');
      st.textContent = CSS;
      root.appendChild(st);
    }
    const el = (tag, cls, txt) => { const x = doc.createElement(tag); if (cls) x.className = cls; if (txt) x.textContent = txt; return x; };
    const meta = titles[sc] || {};
    const ov = el('div', 'ov'), pn = el('div', 'pn'), hd = el('div', 'hd'), bd = el('div', 'bd');
    hd.append(el('div', 'ic', meta.icon || '📝'), el('div', 'tt', meta.title || sc), el('div', 'sc', sc));
    const fieldsBox = el('div', 'fields');
    const pv = el('div', 'pv');
    bd.append(fieldsBox, el('div', 'pvl', 'Prévia'), pv);
    const ft = el('div', 'ft'), btns = el('span');
    const bCancel = el('button', 'c', 'Cancelar'), bOk = el('button', 'p', 'Inserir');
    btns.append(bCancel, doc.createTextNode(' '), bOk);
    const hint = el('small');
    for (const [k, t] of [['Tab', ' próximo  '], ['Ctrl+Enter', ' inserir  '], ['Esc', ' cancelar']]) hint.append(el('b', '', k), doc.createTextNode(t));
    ft.append(hint, btns);
    pn.append(hd, bd, ft);
    ov.appendChild(pn);
    root.appendChild(ov);

    let form;
    const update = () => { if (form) pv.textContent = finalize(form.render()).text; };
    form = buildFields(doc, fieldsBox, tpl, update);
    update();
    const result = () => form.render().replace(/\n+$/, '');

    let finished = false;
    function close(res) {
      if (finished) return;
      finished = true;
      host.remove();
      modalOpen = false;
      modalKey = null;
      onDone(res);
    }

    bCancel.onclick = () => close(null);
    bOk.onclick = () => close(result());
    ov.addEventListener('mousedown', (e) => { if (e.target === ov) close(null); });
    const onKey = (e) => {
      if (e._atalhosDone) return;
      e._atalhosDone = true;
      e.stopPropagation();
      const t = (e.composedPath && e.composedPath()[0]) || e.target;
      if (e.key === 'Escape') { e.preventDefault(); close(null); return; }
      if (e.key !== 'Enter') return;
      if (e.ctrlKey || e.metaKey) { e.preventDefault(); close(result()); return; }
      if (t.tagName === 'INPUT' && t.type === 'checkbox') { e.preventDefault(); t.click(); return; }
      if (t.tagName === 'TEXTAREA' || t.tagName === 'BUTTON') return;
      e.preventDefault();
      close(result());
    };
    root.addEventListener('keydown', onKey);

    modalOpen = true;
    modalHost = host;
    modalKey = onKey;
    doc.body.appendChild(host);
    const first = fieldsBox.querySelector('input, select, textarea') || bOk;
    setTimeout(() => first.focus(), 0);
  }

  // ---------- inserção ----------
  function insertInField(el, start, end, raw, suffix) {
    const r = finalize(raw);
    const text = r.text + suffix;
    const cursor = r.cursor === r.text.length ? text.length : r.cursor;
    el.focus();
    el.setSelectionRange(start, end);
    let ok = false;
    try { ok = el.ownerDocument.execCommand('insertText', false, text); } catch (_) {}
    if (!ok) {
      el.setRangeText(text, start, end, 'end');
      el.dispatchEvent(new Event('input', { bubbles: true }));
    }
    el.setSelectionRange(start + cursor, start + cursor);
  }

  function insertInEditable(el, range, raw, suffix) {
    const doc = el.ownerDocument;
    const r = finalize(raw);
    const text = r.text + suffix;
    const cursor = r.cursor === r.text.length ? text.length : r.cursor;
    try { doc.defaultView.focus(); } catch (_) {}
    try { el.focus({ preventScroll: true }); } catch (_) {}
    const sel = doc.getSelection();
    sel.removeAllRanges();
    sel.addRange(range);
    let ok = false;
    if (r.html) {
      const sx = suffix.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/\n/g, '<br>').replace(/ /g, '&nbsp;');
      try { ok = doc.execCommand('insertHTML', false, r.html + sx); } catch (_) {}
    }
    if (!ok) { try { ok = doc.execCommand('insertText', false, text); } catch (_) {} }
    if (!ok) {
      range.deleteContents();
      const node = doc.createTextNode(text);
      range.insertNode(node);
      sel.collapse(node, node.length);
    }
    for (let i = 0; i < text.length - cursor; i++) sel.modify('move', 'backward', 'character');
  }

  function withTemplate(sc, insert, restore) {
    const tpl = snippets[sc];
    if (hasForm(tpl)) {
      openForm(sc, tpl, (res) => {
        busy = true;
        try { if (res !== null) insert(res); else restore(); } finally { busy = false; }
      });
    } else {
      insert(tpl);
    }
  }

  function handleField(el) {
    if (el.selectionStart !== el.selectionEnd) return;
    const end = el.selectionStart;
    const m = findMatch(el.value.slice(0, end));
    diag('campo <' + el.tagName.toLowerCase() + '>\nantes=' + tail(el.value.slice(0, end)) + ' teclas=' + tail(typed) + '\natalho=' + (m ? m.sc : 'nenhum') + ' (' + shortcuts.length + ' carregados)');
    if (!m) return;
    typed = '';
    withTemplate(m.sc, (raw) => insertInField(el, end - m.remove, end, raw, m.suffix), () => { el.focus(); el.setSelectionRange(end, end); });
  }

  // depois que a janelinha fecha, o editor pode ter refeito o texto: procura o atalho de novo
  function relocate(doc, el, range, needle, hint) {
    try {
      if (range.startContainer.isConnected && range.toString() === needle) return range;
    } catch (_) {}
    const mk = (node, i) => { const r = doc.createRange(); r.setStart(node, i); r.setEnd(node, i + needle.length); return r; };
    if (hint && hint.isConnected) {
      const i = hint.data.lastIndexOf(needle);
      if (i >= 0) return mk(hint, i);
    }
    const root = el && el.isConnected ? el : doc.body;
    const w = doc.createTreeWalker(root, 4);
    let last = null, idx = -1, n;
    while ((n = w.nextNode())) { const i = n.data.lastIndexOf(needle); if (i >= 0) { last = n; idx = i; } }
    return last ? mk(last, idx) : null;
  }

  function handleEditable(el) {
    const doc = el.ownerDocument || document;
    const sel = doc.getSelection();
    if (!sel || !sel.isCollapsed || !sel.anchorNode) return;
    let before = '';
    let node = sel.anchorNode;
    if (node.nodeType === Node.TEXT_NODE) before = node.data.slice(0, sel.anchorOffset);
    else {
      let prev = node.childNodes[sel.anchorOffset - 1];
      while (prev && prev.nodeType !== Node.TEXT_NODE && prev.lastChild) prev = prev.lastChild;
      if (prev && prev.nodeType === Node.TEXT_NODE) before = prev.data;
    }
    const m = before ? findMatch(before) : findMatch(typed);
    diag('editável <' + el.tagName.toLowerCase() + '> nó=' + node.nodeName + '\nantes=' + tail(before) + ' teclas=' + tail(typed) + '\natalho=' + (m ? m.sc : 'nenhum') + ' (' + shortcuts.length + ' carregados)');
    if (!m) return;
    typed = '';
    for (let i = 0; i < m.remove; i++) sel.modify('extend', 'backward', 'character');
    if (sel.rangeCount === 0) return;
    const range = sel.getRangeAt(0).cloneRange();
    const tpl = snippets[m.sc];
    if (!hasForm(tpl)) { insertInEditable(el, range, tpl, m.suffix); return; }
    sel.collapseToEnd();
    const needle = m.sc + m.suffix;
    const hint = range.startContainer.nodeType === 3 ? range.startContainer : null;
    withTemplate(m.sc, (raw) => {
      const r2 = relocate(doc, el, range, needle, hint);
      if (r2) insertInEditable(el, r2, raw, m.suffix);
    }, () => {
      try { doc.defaultView.focus(); } catch (_) {}
      try { el.focus({ preventScroll: true }); } catch (_) {}
      const r2 = relocate(doc, el, range, needle, hint);
      if (!r2) return;
      r2.collapse(false);
      const s2 = doc.getSelection();
      s2.removeAllRanges();
      s2.addRange(r2);
    });
  }

  // ---------- Google Docs ----------
  // O Docs desenha o texto num canvas e recebe as teclas numa caixa escondida
  // (iframe .docs-texteventtarget-iframe). Não dá para ler o texto: o atalho vem
  // do buffer de teclas; apaga com Backspace simulado e insere como colagem.
  const isDocsDoc = (doc) => {
    try {
      const fe = doc && doc.defaultView && doc.defaultView.frameElement;
      return !!fe && !!fe.classList && fe.classList.contains('docs-texteventtarget-iframe');
    } catch (_) { return false; }
  };
  function docsKey(t, key, keyCode) {
    const ev = new KeyboardEvent('keydown', { key, code: key, keyCode, which: keyCode, bubbles: true, cancelable: true, composed: true });
    if (ev.keyCode !== keyCode) {
      try { Object.defineProperty(ev, 'keyCode', { get: () => keyCode }); Object.defineProperty(ev, 'which', { get: () => keyCode }); } catch (_) {}
    }
    t.dispatchEvent(ev);
  }
  function docsFocus(el) {
    const doc = el.ownerDocument;
    try { doc.defaultView.focus(); } catch (_) {}
    const t = el.isConnected ? el : (doc.activeElement && doc.activeElement !== doc.documentElement ? doc.activeElement : doc.body);
    try { t.focus({ preventScroll: true }); } catch (_) {}
    return t;
  }
  function docsInsert(el, remove, raw, suffix) {
    const r = finalize(raw);
    const text = r.text + suffix;
    const cursor = r.cursor === r.text.length ? text.length : r.cursor;
    const t = docsFocus(el);
    for (let i = 0; i < remove; i++) docsKey(t, 'Backspace', 8);
    const dt = new DataTransfer();
    dt.setData('text/plain', text);
    if (r.html) dt.setData('text/html', r.html + suffix.replace(/&/g, '&amp;').replace(/</g, '&lt;'));
    t.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true, composed: true }));
    for (let i = 0; i < text.length - cursor; i++) docsKey(t, 'ArrowLeft', 37);
  }
  function handleDocs(el) {
    const m = findMatch(typed);
    diag('Google Docs teclas=' + tail(typed) + '\natalho=' + (m ? m.sc : 'nenhum') + ' (' + shortcuts.length + ' carregados)');
    if (!m) return;
    typed = '';
    const tpl = snippets[m.sc];
    if (!hasForm(tpl)) { docsInsert(el, m.remove, tpl, m.suffix); return; }
    openForm(m.sc, tpl, (res) => {
      // a janelinha some antes: devolve o foco ao Docs e só então insere
      setTimeout(() => {
        busy = true;
        try { if (res !== null) docsInsert(el, m.remove, res, m.suffix); else docsFocus(el); } catch (_) {} finally { busy = false; }
      }, 0);
    });
  }

  // checagem por nome da tag: funciona também para campos de quadros internos
  const isTextField = (el) => !!el && !!el.tagName && (
    el.tagName === 'TEXTAREA' ||
    (el.tagName === 'INPUT' && /^(text|search|url|email|tel|)$/i.test(el.type || '')));
  const isEditable = (el) => !!el && (el.isContentEditable ||
    (el.ownerDocument && el.ownerDocument.designMode === 'on'));

  function onEvent(e) {
    if (!owner) return;
    if (e._atalhosSeen) return;
    e._atalhosSeen = true;
    if (modalOpen && (!modalHost || !modalHost.isConnected)) modalOpen = false;
    if (busy || modalOpen || !shortcuts.length) {
      if (!busy) diag('evento=' + e.type + ' ignorado: janela aberta=' + modalOpen + ' atalhos=' + shortcuts.length);
      return;
    }
    const path = e.composedPath ? e.composedPath() : [e.target];
    if (path.some((n) => n && n.id === HOST_ID)) return;
    const el = path[0] || e.target;
    if (el && el.tagName === 'SELECT') return;
    // o mesmo evento pode chegar por mais de um caminho: trata só uma vez
    try {
      const root = (el.ownerDocument || document).documentElement;
      const key = e.type + ':' + e.timeStamp;
      if (root.getAttribute('data-atalhos-ev') === key) return;
      root.setAttribute('data-atalhos-ev', key);
    } catch (_) {}
    busy = true;
    try {
      if (isDocsDoc(el.ownerDocument)) handleDocs(el);
      else if (isTextField(el)) handleField(el);
      else if (isEditable(el)) handleEditable(el.nodeType === 9 ? el.body : el);
      else diag('alvo não reconhecido: <' + (el && el.tagName ? el.tagName.toLowerCase() : '?') + '> evento=' + e.type + ' teclas=' + tail(typed));
    } finally {
      busy = false;
    }
  }


  // reserva: alguns editores não disparam 'input' a cada tecla
  const onKeyUp = (e) => {
    if (e.key && (e.key.length === 1 || e.key === 'Spacebar')) onEvent(e);
  };
  function attachTo(win, depth) {
    try {
      // repetir é inofensivo: o navegador ignora o mesmo ouvinte registrado duas vezes
      win.addEventListener('keydown', onKeyDown, true);
      win.addEventListener('mousedown', onMouseDown, true);
      win.addEventListener('input', onEvent, true);
      win.addEventListener('keyup', onKeyUp, true);
      win.document.addEventListener('input', onEvent, true);
      win.document.addEventListener('keyup', onKeyUp, true);
      // quadros internos do mesmo site (editores de texto do prontuário costumam ficar neles)
      if (depth < 4) {
        for (const f of win.document.querySelectorAll('iframe, frame')) {
          try { if (f.contentWindow && f.contentDocument) attachTo(f.contentWindow, depth + 1); } catch (_) {}
        }
      }
    } catch (_) {}
  }
  let owner = true;
  function claim() {
    try {
      const root = document.documentElement;
      if (!root) return true;
      const cur = root.getAttribute('data-atalhos-owner');
      if (!cur) { root.setAttribute('data-atalhos-owner', chrome.runtime.id); return true; }
      return cur === chrome.runtime.id;
    } catch (_) { return true; }
  }
  function attach() {
    owner = claim();
    if (owner) attachTo(window, 0);
  }
  attach();
  setInterval(attach, 1000);
})();
