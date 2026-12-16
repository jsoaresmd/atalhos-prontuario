// Motor de modelos: usado pela página (content.js) e pela tela de edição (options.js)
var AtalhosEngine = self.AtalhosEngine || (() => {
  const FORM_RE = /\{(formtext|formparagraph|formmenu|formtoggle|endformtoggle)(?::([^}]*))?\}/g;

  function finalize(str) {
    const now = new Date();
    const pad = (n) => String(n).padStart(2, '0');
    const map = {
      YYYY: String(now.getFullYear()), DD: pad(now.getDate()), MM: pad(now.getMonth() + 1),
      HH: pad(now.getHours()), mm: pad(now.getMinutes())
    };
    let out = str.replace(/\{time:\s*([^}]*)\}/g, (_, f) => f.trim().replace(/YYYY|DD|MM|HH|mm/g, (t) => map[t]));
    out = out.replace(/\{note\}[\s\S]*?\{endnote\}/g, '');
    // negrito: {b}...{endb}. Campos de texto simples recebem sem marcação; editores ricos recebem em negrito.
    const BOLD = /\{\/?(?:b|endb)\}/g;
    const hasBold = /\{b\}/.test(out);
    const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    const html = hasBold ? esc(out.replace(/\{cursor\}/g, '')).replace(/\{b\}/g, '<b>').replace(/\{endb\}/g, '</b>').replace(/\n/g, '<br>') : null;
    out = out.replace(BOLD, '');
    const ci = out.indexOf('{cursor}');
    out = out.replace(/\{cursor\}/g, '');
    return { text: out, cursor: ci < 0 ? out.length : ci, html };
  }

  function parseArgs(raw) {
    const out = { name: '', def: null, multiple: false, options: [], before: '', after: '' };
    for (const part of (raw || '').split(';')) {
      const p = part.trim();
      let m;
      // texto antes/depois: mantém os espaços (só tira o espaço que segue o ";")
      const rawPart = part.replace(/^ /, '');
      if ((m = rawPart.match(/^(before|after)=([\s\S]*)$/i))) { out[m[1].toLowerCase()] = m[2]; continue; }
      if ((m = p.match(/^name\s*=\s*(.*)$/i))) out.name = m[1].trim();
      else if ((m = p.match(/^default\s*=\s*(.*)$/i))) { out.def = m[1].trim(); out.options.push(out.def); }
      else if ((m = p.match(/^multiple\s*=\s*(.*)$/i))) out.multiple = /^(yes|sim|true)$/i.test(m[1].trim());
      else if (p !== '') out.options.push(p);
    }
    return out;
  }

  function parseTemplate(tpl) {
    const root = { type: 'root', children: [] };
    const stack = [root];
    let last = 0;
    let m;
    FORM_RE.lastIndex = 0;
    while ((m = FORM_RE.exec(tpl))) {
      const cur = stack[stack.length - 1];
      if (m.index > last) cur.children.push({ type: 'text', value: tpl.slice(last, m.index) });
      last = FORM_RE.lastIndex;
      const kind = m[1];
      if (kind === 'endformtoggle') { if (stack.length > 1) stack.pop(); continue; }
      const a = parseArgs(m[2]);
      if (kind === 'formtoggle') {
        const node = { type: 'toggle', name: a.name || 'Opção', on: a.def === null ? true : /^(yes|sim|true)$/i.test(a.def), children: [] };
        cur.children.push(node);
        stack.push(node);
      } else if (kind === 'formmenu') {
        cur.children.push({ type: 'menu', name: a.name, options: a.options, def: a.def, multiple: a.multiple, before: a.before, after: a.after });
      } else {
        cur.children.push({ type: kind === 'formtext' ? 'text-field' : 'paragraph', name: a.name, def: a.def || '', before: a.before, after: a.after });
      }
    }
    if (last < tpl.length) stack[stack.length - 1].children.push({ type: 'text', value: tpl.slice(last) });
    return root;
  }

  // opção de menu: "Rótulo => texto que entra"; "___" no texto pede uma descrição
  function splitOption(raw) {
    const i = raw.indexOf('=>');
    const label = (i >= 0 ? raw.slice(0, i) : raw).trim();
    let value = i >= 0 ? raw.slice(i + 2).trim() : label;
    if (i >= 0 && value === '') value = label;
    if (i < 0 && /^[—–-]$/.test(label)) value = '';
    return { label, value, ask: value.includes('___') };
  }

  // marca de campo vazio: arruma a linha onde ele estava
  const EMPTY = '\u0001';
  function tidy(text) {
    const out = [];
    for (const line of text.split('\n')) {
      if (!line.includes(EMPTY)) { out.push(line); continue; }
      let l = line.split(EMPTY).join('');
      l = l.replace(/(\s*\|\s*){2,}/g, ' | ').replace(/^(\s*)\|\s*/, '$1').replace(/\s*\|\s*$/, '').replace(/([.:,;])\s*\|\s*/g, '$1 ');
      l = l.replace(/[ \t]{2,}/g, ' ').replace(/\s+([.,;])/g, '$1');
      if (!l.trim() || /^[^\p{L}\p{N}]*$/u.test(l) || /:\s*$/.test(l)) continue;
      out.push(l.replace(/\s+$/, ''));
    }
    return out.join('\n');
  }

  const hasForm = (tpl) => { FORM_RE.lastIndex = 0; return FORM_RE.test(tpl || ''); };

  const FORM_CSS = [
    '.f{margin:0 0 12px}',
    '.f>label{display:block;font-size:12px;font-weight:600;color:#52606d;margin-bottom:4px;letter-spacing:.01em}',
    'input[type=text],select,textarea{width:100%;box-sizing:border-box;padding:8px 10px;border:1px solid #d3dae1;border-radius:8px;font:inherit;background:#fff;color:#1f2933;transition:border-color .15s, box-shadow .15s}',
    'input[type=text]:focus,select:focus,textarea:focus{outline:none;border-color:#1f6f5c;box-shadow:0 0 0 3px rgba(31,111,92,.15)}',
    'textarea{min-height:64px;resize:vertical}',
    '.tg{border:1px solid #e4e9ee;border-left:4px solid #1f6f5c;border-radius:8px;padding:8px 10px;margin:0 0 10px;background:#fbfdfc}',
    '.tg.off{border-left-color:#cbd2d9;background:#fff}',
    '.tg.off .tgc{display:none}',
    '.tgh{display:flex;gap:8px;align-items:center;font-weight:600;cursor:pointer;user-select:none}',
    '.tgc{margin-top:8px}',
    '.ck{display:flex;flex-wrap:wrap;gap:6px}',
    '.ck label{font-weight:500;font-size:13px;color:#1f2933;display:flex;gap:6px;align-items:center;border:1px solid #d3dae1;border-radius:999px;padding:4px 10px;cursor:pointer;background:#fff}',
    '.ck label:has(input:checked){background:#e6f2ee;border-color:#1f6f5c;color:#164f42}',
    'input[type=checkbox]{accent-color:#1f6f5c;width:16px;height:16px;margin:0}',
    'input.desc{margin-top:6px;border-style:dashed}'
  ].join('\n');

  // Monta os campos do formulário dentro de "container". Devolve render() com o texto final.
  function buildFields(doc, container, tpl, onUpdate) {
    const tree = parseTemplate(tpl);
    const named = {};
    const getters = new Map();
    const update = () => { if (onUpdate) onUpdate(); };

    function build(node, box, parentName) {
      for (const n of node.children) {
        if (n.type === 'text') continue;
        if (n.type === 'toggle') {
          const wrap = doc.createElement('div');
          wrap.className = 'tg' + (n.on ? '' : ' off');
          const h = doc.createElement('label');
          h.className = 'tgh';
          const cb = doc.createElement('input');
          cb.type = 'checkbox';
          cb.checked = n.on;
          h.append(cb, doc.createTextNode(n.name));
          const inner = doc.createElement('div');
          inner.className = 'tgc';
          wrap.append(h, inner);
          box.appendChild(wrap);
          getters.set(n, () => cb.checked);
          cb.addEventListener('change', () => { wrap.className = 'tg' + (cb.checked ? '' : ' off'); update(); });
          build(n, inner, n.name);
          continue;
        }
        if (n.name && named[n.name]) { getters.set(n, named[n.name]); continue; }
        const f = doc.createElement('div');
        f.className = 'f';
        if (!n.name || n.name !== parentName) {
          const lb = doc.createElement('label');
          lb.textContent = n.name || (n.type === 'menu' ? 'Escolha' : 'Texto');
          f.appendChild(lb);
        }
        let get;
        if (n.type === 'menu' && n.multiple) {
          const wrap = doc.createElement('div');
          wrap.className = 'ck';
          const boxes = n.options.map((raw) => {
            const o = splitOption(raw);
            const l = doc.createElement('label');
            const c = doc.createElement('input');
            c.type = 'checkbox';
            c.checked = n.def !== null && raw === n.def;
            c.addEventListener('change', update);
            l.append(c, doc.createTextNode(o.label));
            wrap.appendChild(l);
            return [c, o];
          });
          f.appendChild(wrap);
          get = () => boxes.filter(([c]) => c.checked).map(([, o]) => o.value).join(', ');
        } else if (n.type === 'menu') {
          const opts = n.options.map(splitOption);
          const s = doc.createElement('select');
          opts.forEach((o, i) => { const op = doc.createElement('option'); op.textContent = o.label; op.value = String(i); s.appendChild(op); });
          const di = n.def !== null ? n.options.indexOf(n.def) : 0;
          s.value = String(di < 0 ? 0 : di);
          // opção que pede descrição: mostra uma caixa logo abaixo
          const extra = doc.createElement('input');
          extra.type = 'text';
          extra.className = 'desc';
          extra.placeholder = 'Descreva…';
          const sync = () => { extra.style.display = opts[+s.value].ask ? '' : 'none'; };
          s.addEventListener('change', () => { sync(); update(); if (opts[+s.value].ask) extra.focus(); });
          extra.addEventListener('input', update);
          sync();
          f.append(s, extra);
          get = () => {
            const o = opts[+s.value];
            return o.ask ? (extra.value.trim() ? o.value.replace('___', extra.value.trim()) : '') : o.value;
          };
        } else {
          const i = doc.createElement(n.type === 'paragraph' ? 'textarea' : 'input');
          if (i.tagName === 'INPUT') i.type = 'text';
          i.value = n.def || '';
          i.addEventListener('input', update);
          f.appendChild(i);
          get = () => i.value;
        }
        box.appendChild(f);
        getters.set(n, get);
        if (n.name) named[n.name] = get;
      }
    }

    function renderNode(node) {
      let s = '';
      for (const n of node.children) {
        if (n.type === 'text') s += n.value;
        else if (n.type === 'toggle') { if (getters.get(n)()) s += renderNode(n); }
        else {
          const v = getters.get(n)();
          s += v.trim() ? (n.before || '') + v + (n.after || '') : EMPTY;
        }
      }
      return s;
    }

    build(tree, container, '');
    return { render: () => tidy(renderNode(tree)) };
  }

  return { finalize, parseTemplate, hasForm, buildFields, splitOption, FORM_CSS, FORM_RE };
})();
self.AtalhosEngine = AtalhosEngine;
