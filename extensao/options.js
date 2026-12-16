/* Atalhos de Prontuário — tela de gerenciamento */
const $ = (id) => document.getElementById(id);
const E = AtalhosEngine;

// ---------- pastas e figurinhas padrão ----------
const FOLDER_ORDER = ['Exame físico', 'Avaliação', 'Sinais de alarme', 'Condutas', 'Psiquiatria', 'Formulários', 'Registros', 'Atestados', 'Prontuário Modelo', 'Rx Dor e inflamação', 'Rx Infecções', 'Rx Respiratório e alergia', 'Rx Digestivo', 'Rx Cardiovascular', 'Rx Endócrino e diabetes', 'Rx Saúde mental', 'Rx Neurologia', 'Rx Mulher e urologia', 'Rx Pele', 'Rx Olhos e ouvidos', 'Rx Vitaminas e outros'];
const FOLDER_ICONS = { 'Exame físico': '🩺', 'Sinais de alarme': '🚨', 'Condutas': '📋', 'Psiquiatria': '🧠', 'Formulários': '🧾', 'Registros': '🗂️', 'Avaliação': '🧭', 'Atestados': '📄', 'Prontuário Modelo': '📝', 'Geral': '📁', 'Rx Dor e inflamação': '💊', 'Rx Infecções': '🦠', 'Rx Respiratório e alergia': '🫁', 'Rx Digestivo': '🍽️', 'Rx Cardiovascular': '❤️', 'Rx Endócrino e diabetes': '🩸', 'Rx Saúde mental': '🧠', 'Rx Neurologia': '⚡', 'Rx Mulher e urologia': '🌸', 'Rx Pele': '🧴', 'Rx Olhos e ouvidos': '👁️', 'Rx Vitaminas e outros': '🧪' };
const LIB = (self.ATALHOS_BIBLIOTECA || []);
const libNorm = (t) => String(t || '').replace(/(name=(?:Quantidade|Duração); default=)[^;}]*/g, '$1');
const LIBMAP = Object.fromEntries(LIB.map((s) => [s.shortcut, s]));
let hidden = new Set();
let bytesUsed = 0;
const META = {
  '/geral': ['Exame físico', '🧍'], '/crianca': ['Exame físico', '🧒'], '/oro': ['Exame físico', '👄'], '/oto': ['Exame físico', '👂'],
  '/pesc': ['Exame físico', '🧣'], '/acv': ['Exame físico', '❤️'], '/ar': ['Exame físico', '🫁'], '/abd': ['Exame físico', '🩻'],
  '/mmii': ['Exame físico', '🦵'], '/pele': ['Exame físico', '✋'], '/neuro': ['Exame físico', '⚡'], '/lomb': ['Exame físico', '🦴'],
  '/pediab': ['Exame físico', '🦶'], '/eem': ['Exame físico', '💭'], '/geca': ['Exame físico', '💧'], '/hidr': ['Exame físico', '💧'],
  '/alarmegeral': ['Sinais de alarme', '🚨'], '/alarmeabd': ['Sinais de alarme', '🤢'], '/alarmetorax': ['Sinais de alarme', '💔'],
  '/alarmetce': ['Sinais de alarme', '🤕'], '/alarmedengue': ['Sinais de alarme', '🦟'], '/alarmeresp': ['Sinais de alarme', '😮‍💨'], '/alarmecovid': ['Sinais de alarme', '🦠'],
  '/alarmepernas': ['Sinais de alarme', '🦵'], '/alarmeped': ['Sinais de alarme', '👶'], '/alarmes': ['Sinais de alarme', '🔔'],
  '/cdcron': ['Condutas', '💊'], '/cdpsi': ['Condutas', '🧠'], '/ret': ['Condutas', '📅'], '/mev': ['Condutas', '🥗'], '/alerg': ['Condutas', '🚫'],
  '/psi': ['Psiquiatria', '🧠'], '/renovapsi': ['Psiquiatria', '🧩'], '/pedpsi': ['Psiquiatria', '🧸'], '/pedeem': ['Psiquiatria', '💭'], '/pedcdpsi': ['Psiquiatria', '📋'], '/pedrenova': ['Psiquiatria', '🧸'],
  '/sv': ['Formulários', '🌡️'], '/exame': ['Formulários', '🩺'], '/teste': ['Formulários', '🧪'],
  '/semnet': ['Registros', '📴'], '/rotina': ['Formulários', '🩺'], '/alarmedm': ['Sinais de alarme', '🩸']
};
const EMOJIS = ('📝 🩺 ❤️ 🫀 🫁 🧠 👂 👄 👁️ 👃 🦷 🦴 🦵 🦶 ✋ 🧍 🧒 👶 🤰 🧓 💊 💉 🩸 🌡️ 🧪 🔬 🩻 🩹 ✂️ 🧴 💧 🤒 🤧 🤕 🤢 😮‍💨 🦟 🦠 '
  + '🚨 ⚠️ 🔔 🚫 ✅ ❌ 📋 📄 🧾 🗂️ 📅 ⏱️ 📍 💬 📞 🏠 🏥 🚑 🥗 🍎 🏃 🧘 😴 💭 🧩 ⚡ 💔 🧣 📴 ⭐ 💡 🔑 📦').split(' ');

// ---------- estado ----------
let items = [];          // {shortcut,title,text,folder,icon}
let folderIcons = {};
let folder = '*';
let selected = null;     // atalho original do item aberto; '' = novo
let dirty = false;
let previewForm = null;

const clean = (v) => (v || '').replace(/[;{}]/g, ',').trim();
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const fIcon = (name) => folderIcons[name] || FOLDER_ICONS[name] || '📁';

function toast(msg) {
  const t = $('toast');
  t.textContent = msg;
  t.hidden = false;
  clearTimeout(toast.t);
  toast.t = setTimeout(() => { t.hidden = true; }, 2200);
}

// ---------- dados ----------
async function load() {
  const all = await chrome.storage.sync.get(null);
  folderIcons = all['cfg:folders'] || {};
  $('debug').checked = !!all['cfg:debug'];
  hidden = new Set(Object.keys(all).filter((k) => k.startsWith('hide:')).map((k) => k.slice(5)));
  const migrate = {};
  const freeUp = [];
  const stored = [];
  for (const [k, v] of Object.entries(all)) {
    if (!k.startsWith('snip:')) continue;
    const sc = k.slice(5);
    const lib = LIBMAP[sc];
    // cópia igual à da biblioteca: apaga da conta para liberar espaço
    if (lib && (v.text || '') && (lib.text.startsWith(v.text || '') || ((!v.folder || v.folder === 'Receitas') && libNorm(lib.text).startsWith(libNorm(v.text || '')))) && (v.title || '') === lib.title && (!v.folder || v.folder === lib.folder || v.folder === 'Receitas')) { freeUp.push(k); continue; }
    const it = { shortcut: sc, title: v.title || '', text: v.text || '', folder: v.folder || '', icon: v.icon || '', override: !!lib };
    if (!it.folder || !it.icon) {
      const m = META[sc];
      it.folder = it.folder || (m ? m[0] : 'Geral');
      it.icon = it.icon || (m ? m[1] : '📝');
      migrate[k] = { title: it.title, text: it.text, folder: it.folder, icon: it.icon };
    }
    stored.push(it);
  }
  if (Object.keys(migrate).length) chrome.storage.sync.set(migrate);
  if (freeUp.length) chrome.storage.sync.remove(freeUp);
  const have = new Set(stored.map((i) => i.shortcut));
  const libItems = LIB.filter((s) => !have.has(s.shortcut) && !hidden.has(s.shortcut))
    .map((s) => ({ shortcut: s.shortcut, title: s.title, text: s.text, folder: s.folder, icon: s.icon, lib: true }));
  items = stored.concat(libItems);
  try { bytesUsed = await chrome.storage.sync.getBytesInUse(null); } catch (_) { bytesUsed = 0; }
  renderAll();
}

function folderNames() {
  const set = new Set(items.map((i) => i.folder));
  Object.keys(folderIcons).forEach((f) => set.add(f));
  return [...set].sort((a, b) => {
    const ia = FOLDER_ORDER.indexOf(a), ib = FOLDER_ORDER.indexOf(b);
    if (a === 'Geral') return 1;
    if (b === 'Geral') return -1;
    if (ia >= 0 || ib >= 0) return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib);
    return a.localeCompare(b);
  });
}

// ---------- pastas ----------
function renderFolders() {
  const nav = $('folders');
  nav.textContent = '';
  const mk = (name, icon, count, key) => {
    const b = document.createElement('button');
    b.className = 'folder' + (folder === key ? ' on' : '');
    const fi = document.createElement('span'); fi.className = 'fi'; fi.textContent = icon;
    const nm = document.createElement('span'); nm.textContent = name;
    const n = document.createElement('span'); n.className = 'n'; n.textContent = count;
    b.append(fi, nm, n);
    b.onclick = () => { folder = key; renderFolders(); renderList(); };
    return b;
  };
  nav.appendChild(mk('Todos', '✨', items.length, '*'));
  const sec = document.createElement('div'); sec.className = 'sec'; sec.textContent = 'Pastas';
  nav.appendChild(sec);
  for (const f of folderNames()) nav.appendChild(mk(f, fIcon(f), items.filter((i) => i.folder === f).length, f));
  const add = document.createElement('button');
  add.className = 'folder';
  add.innerHTML = '<span class="fi">➕</span><span>Nova pasta</span>';
  add.onclick = () => newFolder().then((f) => { if (f) { folder = f; renderFolders(); renderList(); } });
  nav.appendChild(add);
}

// ---------- lista ----------
function renderList() {
  const q = $('q').value.trim().toLowerCase();
  const list = $('list');
  list.textContent = '';
  const shown = items
    .filter((i) => folder === '*' || i.folder === folder)
    .filter((i) => !q || (i.shortcut + ' ' + i.title + ' ' + i.text).toLowerCase().includes(q))
    .sort((a, b) => (a.title || a.shortcut).localeCompare(b.title || b.shortcut));
  $('list-title').textContent = folder === '*' ? '✨ Todos' : fIcon(folder) + ' ' + folder;
  $('list-count').textContent = shown.length + (shown.length === 1 ? ' atalho' : ' atalhos');
  $('empty').hidden = items.length > 0;
  const nLib = items.filter((i) => i.lib).length;
  const pct = Math.round(bytesUsed / 102400 * 100);
  $('count').textContent = items.length + ' atalhos (' + (items.length - nLib) + ' seus + ' + nLib + ' da biblioteca) · espaço na conta: ' + pct + '%';
  for (const it of shown) {
    const d = document.createElement('div');
    d.className = 'item' + (selected === it.shortcut ? ' on' : '');
    const ic = document.createElement('div'); ic.className = 'ic'; ic.textContent = it.icon || '📝';
    const body = document.createElement('div'); body.className = 'body';
    const t = document.createElement('div'); t.className = 't';
    const tt = document.createElement('span'); tt.textContent = it.title || it.shortcut;
    const ch = document.createElement('code'); ch.className = 'chip'; ch.textContent = it.shortcut;
    t.append(tt, ch);
    if (E.hasForm(it.text)) { const b = document.createElement('span'); b.className = 'badge'; b.textContent = '🧩'; b.title = 'Abre janelinha com campos'; t.appendChild(b); }
    if (it.lib) { const b = document.createElement('span'); b.className = 'badge lib'; b.textContent = '📚'; b.title = 'Da biblioteca da extensão (não ocupa espaço na conta)'; t.appendChild(b); }
    if (it.override) { const b = document.createElement('span'); b.className = 'badge lib'; b.textContent = '✏️'; b.title = 'Versão editada por você de um atalho da biblioteca'; t.appendChild(b); }
    const s = document.createElement('div'); s.className = 's';
    s.textContent = it.text.replace(/\{[^}]*\}/g, '…').replace(/\s+/g, ' ').slice(0, 120);
    body.append(t, s);
    d.append(ic, body);
    d.onclick = () => guard().then((ok) => ok && openItem(it));
    list.appendChild(d);
  }
}

function renderAll() {
  renderFolders();
  renderList();
  fillFolderSelect($('f-folder').value);
}

// ---------- editor ----------
function fillFolderSelect(value) {
  const sel = $('f-folder');
  sel.textContent = '';
  const names = folderNames();
  if (value && !names.includes(value)) names.push(value);
  if (!names.length) names.push('Geral');
  for (const f of names) {
    const o = document.createElement('option');
    o.value = f; o.textContent = fIcon(f) + '  ' + f;
    sel.appendChild(o);
  }
  const o = document.createElement('option');
  o.value = '__new'; o.textContent = '➕  Nova pasta…';
  sel.appendChild(o);
  sel.value = value && names.includes(value) ? value : names[0];
  sel.dataset.prev = sel.value;
}

function openItem(it) {
  selected = it ? it.shortcut : '';
  $('restore').hidden = !(it && it.override);
  $('placeholder').hidden = true;
  $('form').hidden = false;
  $('f-icon').textContent = (it && it.icon) || '📝';
  $('f-title').value = it ? it.title : '';
  $('f-sc').value = it ? it.shortcut : '/';
  fillFolderSelect(it ? it.folder : (folder !== '*' ? folder : 'Geral'));
  $('f-text').value = it ? it.text : '';
  setDirty(false);
  refresh();
  if (!codeMode) renderRich();
  renderList();
  if (!it) $('f-title').focus();
}

function setDirty(v) { dirty = v; $('dirty').hidden = !v; }

function guard() {
  if (!dirty) return Promise.resolve(true);
  return confirmDialog('💾', 'Descartar alterações?', 'Você tem mudanças não salvas neste atalho.', 'Descartar');
}

function checkShortcut() {
  const sc = $('f-sc').value.trim();
  const box = $('sc-check');
  const others = items.filter((i) => i.shortcut !== selected);
  let cls = 'ok', msg = '✓ Atalho livre';
  if (!sc || sc === '/') { cls = 'err'; msg = 'Digite o atalho, por exemplo /oto'; }
  else if (/\s/.test(sc)) { cls = 'err'; msg = 'O atalho não pode ter espaços'; }
  else {
    const same = others.find((i) => i.shortcut === sc);
    const longer = others.find((i) => i.shortcut.startsWith(sc));
    const shorter = others.find((i) => sc.startsWith(i.shortcut));
    if (same) { cls = 'err'; msg = '✗ Já existe: ' + (same.title || same.shortcut); }
    else if (longer) { cls = 'warn'; msg = '⚠ É o começo de ' + longer.shortcut + ': este só vai expandir quando você apertar espaço depois dele'; }
    else if (shorter) { cls = 'warn'; msg = '⚠ ' + shorter.shortcut + ' é o começo deste: ' + shorter.shortcut + ' passará a expandir só com espaço'; }
  }
  box.className = 'check ' + cls;
  box.textContent = msg;
  return cls !== 'err';
}

// destaque colorido dos comandos
const CMD_RE = /\{(formtext|formparagraph|formmenu|formtoggle|endformtoggle|time|cursor|note|endnote)(?::[^}]*)?\}/g;
const CMD_CLASS = { formtext: 'c-text', formparagraph: 'c-para', formmenu: 'c-menu', formtoggle: 'c-tog', endformtoggle: 'c-tog', time: 'c-time', cursor: 'c-cur', note: 'c-note', endnote: 'c-note' };
function highlight() {
  const v = $('f-text').value;
  let out = '', last = 0, m;
  CMD_RE.lastIndex = 0;
  while ((m = CMD_RE.exec(v))) {
    out += esc(v.slice(last, m.index)) + '<span class="c ' + CMD_CLASS[m[1]] + '">' + esc(m[0]) + '</span>';
    last = CMD_RE.lastIndex;
  }
  out += esc(v.slice(last)) + '\n';
  $('hl').innerHTML = out;
  $('hl').scrollTop = $('f-text').scrollTop;
}

function renderPreviewText() {
  const raw = previewForm ? previewForm.render() : $('f-text').value;
  const r = E.finalize(raw);
  const out = $('pv-out');
  out.textContent = '';
  out.append(r.text.slice(0, r.cursor));
  if (r.cursor < r.text.length || /\{cursor\}/.test(raw)) {
    const c = document.createElement('span'); c.textContent = '📍'; c.title = 'Cursor para aqui';
    out.append(c);
  }
  out.append(r.text.slice(r.cursor));
}

function renderPreview() {
  const tpl = $('f-text').value;
  const pane = $('pv-form');
  pane.textContent = '';
  previewForm = null;
  if (E.hasForm(tpl)) {
    previewForm = E.buildFields(document, pane, tpl, renderPreviewText);
  } else {
    const p = document.createElement('div');
    p.className = 'none';
    p.textContent = '⚡ Atalho só de texto: ao digitar, o texto entra direto, sem janelinha. Veja na aba "Texto final".';
    pane.appendChild(p);
  }
  renderPreviewText();
}

function refresh() { highlight(); renderPreview(); checkShortcut(); }

async function save() {
  if ($('form').hidden) return;
  if (!checkShortcut()) { $('f-sc').focus(); toast('Corrija o atalho antes de salvar'); return; }
  const sc = $('f-sc').value.trim();
  const text = $('f-text').value;
  if (!text.trim()) { toast('Escreva o texto do atalho'); $('f-text').focus(); return; }
  const value = { title: $('f-title').value.trim() || sc, text, folder: $('f-folder').value, icon: $('f-icon').textContent };
  if (new Blob([JSON.stringify(value)]).size > 8000) { toast('Texto longo demais (limite ~8 mil caracteres)'); return; }
  await chrome.storage.sync.set({ ['snip:' + sc]: value });
  if (hidden.has(sc)) await chrome.storage.sync.remove('hide:' + sc);
  if (selected && selected !== sc) {
    if (LIBMAP[selected]) await chrome.storage.sync.set({ ['hide:' + selected]: true });
    await chrome.storage.sync.remove('snip:' + selected);
  }
  selected = sc;
  setDirty(false);
  $('restore').hidden = !LIBMAP[sc];
  toast('✓ Salvo — já funciona nas páginas');
}

// ---------- diálogos ----------
function openDialog({ icon, title, ok = 'Inserir', build, onOk, wide }) {
  const dlg = $('dlg');
  dlg.querySelector('.dialog').classList.toggle('wide', !!wide);
  $('dlg-icon').textContent = icon;
  $('dlg-title').textContent = title;
  $('dlg-ok').textContent = ok;
  const body = $('dlg-body');
  body.textContent = '';
  const api = build ? build(body) : {};
  dlg.hidden = false;
  const first = body.querySelector('input[type=text], textarea, select');
  setTimeout(() => (first || $('dlg-ok')).focus(), 0);
  return new Promise((resolve) => {
    const done = (v) => { dlg.hidden = true; $('dlg-ok').onclick = $('dlg-cancel').onclick = null; dlg.onkeydown = null; resolve(v); };
    $('dlg-cancel').onclick = () => done(null);
    $('dlg-ok').onclick = () => { const v = onOk ? onOk(api) : true; if (v !== false) done(v); };
    dlg.onmousedown = (e) => { if (e.target === dlg) done(null); };
    dlg.onkeydown = (e) => {
      if (e.key === 'Escape') { e.preventDefault(); done(null); }
      if (e.key === 'Enter' && e.target.tagName === 'INPUT' && e.target.type === 'text') { e.preventDefault(); $('dlg-ok').click(); }
    };
  });
}

function confirmDialog(icon, title, text, ok) {
  return openDialog({
    icon, title, ok,
    build: (b) => { const p = document.createElement('p'); p.className = 'hint'; p.textContent = text; b.appendChild(p); }
  }).then((v) => !!v);
}

function inputRow(body, label, value = '', placeholder = '') {
  const l = document.createElement('label'); l.className = 'lb'; l.textContent = label;
  const i = document.createElement('input'); i.type = 'text'; i.value = value; i.placeholder = placeholder;
  body.append(l, i);
  return i;
}
function hint(body, text) { const p = document.createElement('p'); p.className = 'hint'; p.innerHTML = text; body.appendChild(p); }
function switchRow(body, label, checked) {
  const l = document.createElement('label'); l.className = 'switch-row';
  const s = document.createElement('span'); s.textContent = label;
  const i = document.createElement('input'); i.type = 'checkbox'; i.checked = checked;
  const sw = document.createElement('i'); sw.className = 'sw';
  l.append(s, i, sw);
  body.appendChild(l);
  return i;
}

// texto antes/depois do campo: só aparecem se o campo for preenchido
function wrapRows(body, pre) {
  const box = document.createElement('div'); box.className = 'wrap-rows';
  const t = document.createElement('div'); t.className = 'wrap-title'; t.textContent = 'Se ficar vazio, some do texto junto com:';
  const row = document.createElement('div'); row.className = 'wrap-grid';
  const mk = (label, val, ph) => {
    const w = document.createElement('label'); w.className = 'lb'; w.textContent = label;
    const i = document.createElement('input'); i.type = 'text'; i.value = (val || '').replace(/\n/g, '↵'); i.placeholder = ph;
    const c = document.createElement('div'); c.append(w, i); row.appendChild(c);
    return i;
  };
  const before = mk('Texto antes', pre.before, 'Ex.: Peso');
  const after = mk('Texto depois', pre.after, 'Ex.: kg');
  box.append(t, row);
  body.appendChild(box);
  return { before, after };
}
function wrapArgs(before, after) {
  let b = (before.value || '').replace(/[;{}]/g, ',').replace(/↵/g, '\n');
  let a = (after.value || '').replace(/[;{}]/g, ',').replace(/↵/g, '\n');
  if (b && /[\p{L}\p{N}:]$/u.test(b)) b += ' ';
  if (a && /^[\p{L}\p{N}]/u.test(a)) a = ' ' + a;
  return (b ? '; before=' + b : '') + (a ? '; after=' + a : '');
}

function newFolder() {
  let icon = '📁';
  return openDialog({
    icon: '🗂️', title: 'Nova pasta', ok: 'Criar',
    build: (b) => {
      const name = inputRow(b, 'Nome da pasta', '', 'Ex.: Puericultura');
      const l = document.createElement('label'); l.className = 'lb'; l.textContent = 'Figurinha';
      const grid = document.createElement('div'); grid.className = 'opts'; grid.style.cssText = 'flex-direction:row;flex-wrap:wrap;gap:2px';
      for (const e of EMOJIS.slice(0, 48)) {
        const bt = document.createElement('button'); bt.type = 'button'; bt.textContent = e;
        bt.style.cssText = 'border:0;background:none;font-size:20px;width:34px;height:34px;border-radius:8px';
        bt.onclick = () => { icon = e; [...grid.children].forEach((c) => (c.style.background = 'none')); bt.style.background = '#e6f2ee'; };
        grid.appendChild(bt);
      }
      b.append(l, grid);
      return { name };
    },
    onOk: ({ name }) => {
      const n = clean(name.value);
      if (!n) { name.focus(); return false; }
      return n;
    }
  }).then(async (n) => {
    if (!n) return null;
    folderIcons[n] = icon;
    await chrome.storage.sync.set({ 'cfg:folders': folderIcons });
    return n;
  });
}

// diálogos de cada tipo de campo; "pre" vem preenchido quando é edição
function dialogFor(kind, pre = {}) {
  const editing = !!pre.editing;
  const ok = editing ? 'Atualizar' : 'Inserir';
  if (kind === 'text' || kind === 'para') {
    return openDialog({
      icon: kind === 'text' ? '🔤' : '📄', title: kind === 'text' ? 'Caixa de texto' : 'Parágrafo (várias linhas)', ok,
      build: (b) => {
        hint(b, kind === 'text' ? 'Uma caixa de uma linha para você digitar na hora (ex.: PA, peso, nome).' : 'Uma caixa grande, para textos com várias linhas (ex.: queixa, história).');
        const name = inputRow(b, 'Nome do campo', pre.name || '', 'Ex.: PA');
        const def = inputRow(b, 'Já vem preenchido com (opcional)', pre.def || '', 'Deixe em branco para vir vazio');
        return { name, def, ...wrapRows(b, pre) };
      },
      onOk: ({ name, def, before, after }) => {
        const n = clean(name.value);
        if (!n) { name.focus(); return false; }
        const d = clean(def.value);
        return '{' + (kind === 'text' ? 'formtext' : 'formparagraph') + ': name=' + n + (d ? '; default=' + d : '') + wrapArgs(before, after) + '}';
      }
    });
  }
  if (kind === 'menu' || kind === 'multi') {
    const isMulti = kind === 'multi' || !!pre.multiple;
    return openDialog({
      icon: isMulti ? '☑️' : '🔽', title: isMulti ? 'Várias escolhas' : 'Escolha (menu)', ok, wide: true,
      build: (b) => {
        hint(b, isMulti
          ? 'Cada opção vira um botão para marcar. Pode marcar várias.'
          : 'Cada linha é uma opção do menu. Em <b>Texto que entra</b>, escreva o que vai para o prontuário (se deixar vazio, entra o próprio nome da opção). Marque <b>pede descrição</b> para abrir uma caixa onde você escreve na hora, como em "Alterada".');
        const name = inputRow(b, 'Nome do campo', pre.name || '', 'Ex.: Orelha direita');
        const head = document.createElement('div'); head.className = 'opt opt-head';
        head.innerHTML = '<span title="Já vem escolhida">●</span><span>Opção (o que aparece)</span><span>Texto que entra no prontuário</span>' + (isMulti ? '' : '<span>pede<br>descrição</span>') + '<span></span>';
        const box = document.createElement('div'); box.className = 'opts';
        const group = 'def' + Date.now();
        const addOpt = (o = { label: '', value: '', ask: false }, isDef = false) => {
          const r = document.createElement('div'); r.className = 'opt';
          const rd = document.createElement('input'); rd.type = 'radio'; rd.name = group; rd.checked = isDef; rd.title = 'Vem escolhida';
          rd.onmousedown = () => { if (rd.checked) setTimeout(() => (rd.checked = false), 0); };
          const t = document.createElement('input'); t.type = 'text'; t.className = 'o-label'; t.value = o.label; t.placeholder = 'Ex.: Normal';
          const v = document.createElement('input'); v.type = 'text'; v.className = 'o-value';
          v.value = o.value === o.label ? '' : o.value.replace(/\s*___\s*/g, ' ').trim();
          v.placeholder = 'Igual à opção';
          const ask = document.createElement('input'); ask.type = 'checkbox'; ask.className = 'o-ask'; ask.checked = !!o.ask; ask.title = 'Abre uma caixa para descrever na hora';
          const rm = document.createElement('button'); rm.type = 'button'; rm.className = 'rm'; rm.textContent = '×'; rm.title = 'Remover';
          rm.onclick = () => r.remove();
          r.append(rd, t, v);
          if (!isMulti) r.appendChild(ask);
          r.appendChild(rm);
          box.appendChild(r);
          return t;
        };
        const opts = pre.options && pre.options.filter((o) => !/^[—–-]$/.test(o.trim())).length ? pre.options.filter((o) => !/^[—–-]$/.test(o.trim())).map((raw) => ({ raw, ...E.splitOption(raw) })) : [{ raw: '', label: '', value: '', ask: false }, { raw: '', label: '', value: '', ask: false }];
        opts.forEach((o, i) => addOpt(o, pre.options ? o.raw === pre.def : !isMulti && i === 0));
        const add = document.createElement('button'); add.type = 'button'; add.className = 'add-opt'; add.textContent = '+ Adicionar opção';
        add.onclick = () => addOpt().focus();
        b.append(head, box, add);
        const blank = isMulti ? null : switchRow(b, 'Pode ficar sem resposta (começa em branco e some do texto)', !!pre.blank);
        return { name, box, blank, ...wrapRows(b, pre) };
      },
      onOk: ({ name, box, blank, before, after }) => {
        const n = clean(name.value);
        if (!n) { name.focus(); return false; }
        const rows = [...box.querySelectorAll('.opt')].map((r) => {
          const label = clean(r.querySelector('.o-label').value).replace(/=>/g, '→');
          let value = clean(r.querySelector('.o-value').value).replace(/=>/g, '→');
          const askBox = r.querySelector('.o-ask');
          if (askBox && askBox.checked) value = value ? (value.includes('___') ? value : value + ' ___') : '___';
          const str = value && value !== label ? label + ' => ' + value : label;
          return { str, label, d: r.querySelector('input[type=radio]').checked };
        }).filter((r) => r.label);
        if (!rows.length) { toast('Adicione pelo menos uma opção'); return false; }
        let parts = rows.filter((r) => r.label !== '—').map((r) => (r.d ? 'default=' + r.str : r.str));
        if (blank && blank.checked) parts = ['default=—', ...parts.map((p) => p.replace(/^default=/, ''))];
        if (isMulti) parts.push('multiple=yes');
        return '{formmenu: name=' + n + '; ' + parts.join('; ') + wrapArgs(before, after) + '}';
      }
    });
  }
  if (kind === 'toggle') {
    return openDialog({
      icon: '🔀', title: 'Liga/desliga', ok,
      build: (b) => {
        hint(b, editing ? 'Altere o nome ou se começa ligado.' : 'O trecho selecionado só entra no texto quando estiver ligado. <b>Selecione o trecho antes</b> de clicar no botão.');
        return { name: inputRow(b, 'Nome', pre.name || '', 'Ex.: Otoscopia'), on: switchRow(b, 'Começa ligado', pre.on !== undefined ? pre.on : false) };
      },
      onOk: ({ name, on }) => {
        const n = clean(name.value);
        if (!n) { name.focus(); return false; }
        return '{formtoggle: name=' + n + '; default=' + (on.checked ? 'yes' : 'no') + '}';
      }
    });
  }
  if (kind === 'date') {
    return openDialog({
      icon: '📅', title: 'Data automática', ok,
      build: (b) => {
        hint(b, 'Entra sozinha com a data ou hora do momento em que você usa o atalho.');
        const l = document.createElement('label'); l.className = 'lb'; l.textContent = 'Formato';
        const s = document.createElement('select');
        for (const [v, t] of [['DD/MM/YYYY', '04/12/2026'], ['DD/MM/YYYY HH:mm', '04/12/2026 14:30'], ['HH:mm', '14:30'], ['DD/MM', '04/12']]) {
          const o = document.createElement('option'); o.value = v; o.textContent = t; s.appendChild(o);
        }
        if (pre.format) s.value = pre.format;
        b.append(l, s);
        return { s };
      },
      onOk: ({ s }) => '{time: ' + s.value + '}'
    });
  }
  if (kind === 'note') {
    return openDialog({
      icon: '🗒️', title: 'Nota (lembrete)', ok,
      build: (b) => {
        hint(b, 'Lembrete só para você: aparece aqui no editor, mas nunca entra no prontuário.');
        const l = document.createElement('label'); l.className = 'lb'; l.textContent = 'Lembrete';
        const t = document.createElement('textarea'); t.value = pre.text || '';
        b.append(l, t);
        return { t };
      },
      onOk: ({ t }) => (t.value.trim() ? '{note}' + t.value.replace(/[{}]/g, '') + '{endnote}' : false)
    });
  }
  return Promise.resolve(null);
}

// ---------- editor visual (blocos) ----------
let codeMode = false;
let savedRange = null;
const rich = $('rich');
const CHIP_RE = /\{note\}[\s\S]*?\{endnote\}|\{(formtext|formparagraph|formmenu|formtoggle|endformtoggle|time|cursor)(?::[^}]*)?\}/g;

function parseCode(code) {
  const km = code.match(/^\{(\w+)/);
  const kind = km ? km[1] : '';
  if (kind === 'note') return { kind, text: code.replace(/^\{note\}/, '').replace(/\{endnote\}$/, '') };
  const raw = code.replace(/^\{[^:}]*:?/, '').replace(/\}$/, '');
  const args = {}; const options = [];
  for (const part of raw.split(';')) {
    const ba = part.replace(/^ /, '').match(/^(before|after)=([\s\S]*)$/i);
    if (ba) { args[ba[1].toLowerCase()] = ba[2]; continue; }
    const p = part.trim();
    if (!p) continue;
    const kv = p.match(/^(name|default|multiple)\s*=\s*(.*)$/i);
    if (kv) { args[kv[1].toLowerCase()] = kv[2].trim(); if (kv[1].toLowerCase() === 'default' && kind === 'formmenu') options.push(kv[2].trim()); }
    else options.push(p);
  }
  return { kind, raw, args, options, multiple: /^(yes|sim|true)$/i.test(args.multiple || '') };
}

function chipInfo(code) {
  const c = parseCode(code);
  const nm = c.args && c.args.name ? c.args.name : '';
  switch (c.kind) {
    case 'formtext': return ['c-text', '🔤 ' + (nm || 'Caixa de texto')];
    case 'formparagraph': return ['c-para', '📄 ' + (nm || 'Parágrafo')];
    case 'formmenu': return ['c-menu', (c.multiple ? '☑️ ' : '🔽 ') + (nm || 'Escolha')];
    case 'formtoggle': return ['c-tog', '🔀 ' + (nm || 'Liga/desliga') + ' ▸'];
    case 'endformtoggle': return ['c-tog c-end', '◂ fim'];
    case 'time': return ['c-time', '📅 Data'];
    case 'cursor': return ['c-cur', '📍 Cursor'];
    case 'note': return ['c-note', '🗒️ ' + c.text.slice(0, 30)];
    default: return ['c-note', code];
  }
}

function makeChip(code) {
  const [cls, label] = chipInfo(code);
  const sp = document.createElement('span');
  sp.className = 'chipf ' + cls;
  sp.contentEditable = 'false';
  sp.dataset.code = code;
  sp.textContent = label;
  sp.title = code.startsWith('{endformtoggle') ? 'Fim do liga/desliga' : 'Clique para editar';
  return sp;
}

function renderRich() {
  const v = $('f-text').value;
  rich.textContent = '';
  let last = 0, m;
  CHIP_RE.lastIndex = 0;
  while ((m = CHIP_RE.exec(v))) {
    if (m.index > last) rich.appendChild(document.createTextNode(v.slice(last, m.index)));
    rich.appendChild(makeChip(m[0]));
    last = CHIP_RE.lastIndex;
  }
  if (last < v.length) rich.appendChild(document.createTextNode(v.slice(last)));
  if (v.endsWith('\n')) rich.appendChild(document.createElement('br'));
}

function serialize(node) {
  let out = '';
  for (const c of node.childNodes) {
    if (c.nodeType === 3) out += c.data.replace(/ /g, ' ').replace(/​/g, '');
    else if (c.dataset && c.dataset.code) out += c.dataset.code;
    else if (c.nodeName === 'BR') { if (c !== node.lastChild || node !== rich) out += '\n'; }
    else if (/^(DIV|P)$/.test(c.nodeName)) {
      if (out && !out.endsWith('\n')) out += '\n';
      const inner = serialize(c);
      out += inner;
      if (!inner.endsWith('\n') && c.nextSibling) out += '\n';
    } else out += serialize(c);
  }
  return out;
}

function syncFromRich() {
  $('f-text').value = serialize(rich);
  setDirty(true);
  refresh();
}

function placeCaretAfter(node) {
  const r = document.createRange();
  r.setStartAfter(node); r.collapse(true);
  const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r);
  savedRange = r.cloneRange();
}

function currentRange() {
  if (savedRange && rich.contains(savedRange.startContainer)) return savedRange.cloneRange();
  const r = document.createRange();
  r.selectNodeContents(rich); r.collapse(false);
  return r;
}

document.addEventListener('selectionchange', () => {
  const sel = getSelection();
  if (sel.rangeCount && rich.contains(sel.getRangeAt(0).startContainer)) savedRange = sel.getRangeAt(0).cloneRange();
});
rich.addEventListener('input', syncFromRich);
rich.addEventListener('paste', (e) => {
  e.preventDefault();
  const text = (e.clipboardData || window.clipboardData).getData('text/plain');
  const r = currentRange();
  r.deleteContents();
  const tn = document.createTextNode(text);
  r.insertNode(tn);
  placeCaretAfter(tn);
  syncFromRich();
  if (/\{form|\{time|\{cursor|\{note/.test(text)) { renderRich(); rich.focus(); const r2 = document.createRange(); r2.selectNodeContents(rich); r2.collapse(false); getSelection().removeAllRanges(); getSelection().addRange(r2); }
});
rich.addEventListener('click', async (e) => {
  const chip = e.target.closest('.chipf');
  if (!chip) return;
  const code = chip.dataset.code;
  if (code.startsWith('{endformtoggle')) { toast('Este é o fim do liga/desliga: o texto entre ▸ e ◂ só entra quando ligado'); return; }
  const res = await editCode(code);
  if (res) {
    const nc = makeChip(res);
    chip.replaceWith(nc);
    syncFromRich();
  }
});

async function editCode(code) {
  const c = parseCode(code);
  const w = { before: c.args && c.args.before, after: c.args && c.args.after };
  if (c.kind === 'formtext') return dialogFor('text', { editing: true, name: c.args.name, def: c.args.default, ...w });
  if (c.kind === 'formparagraph') return dialogFor('para', { editing: true, name: c.args.name, def: c.args.default, ...w });
  if (c.kind === 'formmenu') return dialogFor(c.multiple ? 'multi' : 'menu', { editing: true, name: c.args.name, options: c.options, def: c.args.default, multiple: c.multiple, blank: /^[—–-]$/.test((c.args.default || '').trim()), ...w });
  if (c.kind === 'formtoggle') return dialogFor('toggle', { editing: true, name: c.args.name, on: /^(yes|sim|true)$/i.test(c.args.default || '') });
  if (c.kind === 'time') return dialogFor('date', { editing: true, format: c.raw.trim() });
  if (c.kind === 'note') return dialogFor('note', { editing: true, text: c.text });
  return null;
}

function setMode(code) {
  codeMode = code;
  $('code-box').classList.toggle('codemode', code);
  $('mode').textContent = code ? '🧩 Ver em blocos' : '</> Ver código';
  if (code) { highlight(); $('f-text').focus(); } else { renderRich(); }
  $('tip').innerHTML = code
    ? '💡 Modo código: os campos aparecem como comandos. Dois cliques num comando colorido para editar.'
    : '💡 Escreva o texto normalmente e use os botões acima para pôr campos. <b>Clique num bloco colorido para editar.</b> Para o <b>Liga/desliga</b>, selecione antes o trecho que ele controla.';
}
$('mode').onclick = () => setMode(!codeMode);

// modo código: editar texto puro
function insertText(before, after = '') {
  const ta = $('f-text');
  const a = ta.selectionStart, b = ta.selectionEnd;
  ta.setRangeText(before + ta.value.slice(a, b) + after, a, b, 'end');
  ta.focus();
  setDirty(true);
  refresh();
}

$('toolbar').onclick = async (e) => {
  const btn = e.target.closest('button[data-t]');
  if (!btn) return;
  const kind = btn.dataset.t;
  if (!codeMode) {
    const r = currentRange();
    const res = kind === 'cursor' ? '{cursor}' : await dialogFor(kind);
    if (!res) { rich.focus(); return; }
    if (kind === 'toggle') {
      const end = makeChip('{endformtoggle}');
      const start = makeChip(res);
      if (r.collapsed) {
        const tn = document.createTextNode('texto que entra quando ligado');
        r.insertNode(end); r.insertNode(tn); r.insertNode(start);
      } else {
        const rEnd = r.cloneRange(); rEnd.collapse(false); rEnd.insertNode(end);
        const rStart = r.cloneRange(); rStart.collapse(true); rStart.insertNode(start);
      }
      rich.focus(); placeCaretAfter(end);
    } else {
      r.collapse(false);
      const chip = makeChip(res);
      r.insertNode(chip);
      rich.focus(); placeCaretAfter(chip);
    }
    syncFromRich();
    return;
  }
  if (kind === 'cursor') return insertText('{cursor}');
  const ta = $('f-text');
  const sel = [ta.selectionStart, ta.selectionEnd];
  const res = await dialogFor(kind);
  if (!res) { ta.focus(); return; }
  ta.setSelectionRange(sel[0], sel[1]);
  if (kind === 'toggle') {
    const inner = ta.value.slice(sel[0], sel[1]) || 'texto que entra quando ligado';
    ta.setRangeText(res + inner + '{endformtoggle}', sel[0], sel[1], 'end');
    ta.focus(); setDirty(true); refresh();
  } else insertText(res);
};

// modo código: dois cliques num comando colorido para editar
$('f-text').addEventListener('dblclick', async () => {
  const ta = $('f-text');
  const pos = ta.selectionStart;
  CMD_RE.lastIndex = 0;
  let m;
  while ((m = CMD_RE.exec(ta.value))) {
    const a = m.index, b = CMD_RE.lastIndex;
    if (pos < a || pos > b) continue;
    const res = await editCode(m[0]);
    if (res) { ta.setRangeText(res, a, b, 'end'); setDirty(true); refresh(); }
    ta.focus();
    return;
  }
});

// ajuda
$('help').onclick = () => openDialog({
  icon: '🧭', title: 'Como criar um atalho', ok: 'Entendi', wide: true,
  build: (b) => {
    b.innerHTML = `
      <ol class="guide">
        <li><b>Novo atalho</b>: dê um nome, escolha a figurinha, o atalho (ex.: <code>/oto</code>) e a pasta.</li>
        <li><b>Escreva o texto</b> como escreveria no prontuário.</li>
        <li>Onde o texto <b>muda de paciente para paciente</b>, clique num botão:
          <ul>
            <li>🔽 <b>Escolha</b>: lista de opções. Cada opção pode pôr um texto diferente e pode <b>pedir descrição</b> (ex.: Normal / Cerume impactado / Alterada → escreve na hora).</li>
            <li>🔤 <b>Caixa de texto</b>: você digita na hora (PA, peso, achado).</li>
            <li>☑️ <b>Várias escolhas</b>: marca mais de uma (ex.: sintomas).</li>
            <li>🔀 <b>Liga/desliga</b>: selecione um trecho antes; ele só entra se ligado.</li>
          </ul></li>
        <li>Confira em <b>Como vai aparecer</b>, embaixo, e clique em <b>Salvar</b>.</li>
      </ol>
      <p class="hint">Exemplo: <i>Otoscopia: à direita,</i> 🔽 Orelha direita <i>. À esquerda,</i> 🔽 Orelha esquerda <i>.</i></p>
      <p class="hint">Para mudar um bloco colorido, clique nele.</p>`;
  }
});

// ---------- figurinhas ----------
$('f-icon').onclick = (e) => {
  e.stopPropagation();
  const pop = $('emoji-pop');
  if (!pop.hidden) { pop.hidden = true; return; }
  pop.textContent = '';
  for (const em of EMOJIS) {
    const b = document.createElement('button'); b.textContent = em;
    b.onclick = () => { $('f-icon').textContent = em; pop.hidden = true; setDirty(true); };
    pop.appendChild(b);
  }
  const r = $('f-icon').getBoundingClientRect();
  pop.style.left = r.left + 'px';
  pop.style.top = r.bottom + 8 + 'px';
  pop.hidden = false;
};
document.addEventListener('click', (e) => {
  if (!$('emoji-pop').contains(e.target)) $('emoji-pop').hidden = true;
  if (!$('menu').contains(e.target) && e.target.closest('#more') === null) $('menu').hidden = true;
});

// ---------- eventos do formulário ----------
$('f-text').addEventListener('input', () => { setDirty(true); refresh(); });
$('f-text').addEventListener('scroll', () => { $('hl').scrollTop = $('f-text').scrollTop; });
new ResizeObserver(() => { $('hl').style.height = $('f-text').offsetHeight + 'px'; highlight(); }).observe($('f-text'));
$('f-title').addEventListener('input', () => setDirty(true));
$('f-sc').addEventListener('input', () => { setDirty(true); checkShortcut(); });
$('f-folder').addEventListener('change', async (e) => {
  const sel = e.target;
  if (sel.value === '__new') {
    const f = await newFolder();
    fillFolderSelect(f || sel.dataset.prev);
    renderFolders();
  }
  sel.dataset.prev = sel.value;
  setDirty(true);
});
document.querySelectorAll('.tab').forEach((t) => {
  t.onclick = () => {
    document.querySelectorAll('.tab').forEach((x) => x.classList.toggle('on', x === t));
    $('pv-form').hidden = t.dataset.tab !== 'form';
    $('pv-text').hidden = t.dataset.tab !== 'text';
  };
});

$('save').onclick = save;
$('new').onclick = () => guard().then((ok) => ok && openItem(null));
$('dup').onclick = () => {
  const cur = { shortcut: $('f-sc').value.trim() + '2', title: $('f-title').value + ' (cópia)', text: $('f-text').value, folder: $('f-folder').value, icon: $('f-icon').textContent };
  openItem(null);
  $('f-sc').value = cur.shortcut; $('f-title').value = cur.title; $('f-text').value = cur.text; $('f-icon').textContent = cur.icon;
  fillFolderSelect(cur.folder);
  setDirty(true); refresh();
  if (!codeMode) renderRich();
};
$('del').onclick = async () => {
  if (!selected) { $('form').hidden = true; $('placeholder').hidden = false; setDirty(false); return; }
  const isLib = !!LIBMAP[selected];
  const ok = await confirmDialog('🗑️', 'Excluir ' + selected + '?', isLib ? 'Este atalho é da biblioteca: ele fica escondido em todos os seus computadores. Dá para trazer de volta em "Mostrar atalhos escondidos", no menu ⋮.' : 'O atalho some de todos os seus computadores. Se quiser guardar, exporte um backup antes.', 'Excluir');
  if (!ok) return;
  await chrome.storage.sync.remove('snip:' + selected);
  if (isLib) await chrome.storage.sync.set({ ['hide:' + selected]: true });
  selected = null;
  setDirty(false);
  $('form').hidden = true;
  $('placeholder').hidden = false;
  toast('Atalho excluído');
};

$('restore').onclick = async () => {
  if (!selected || !LIBMAP[selected]) return;
  const ok = await confirmDialog('↩️', 'Restaurar o original?', 'Sua versão editada de ' + selected + ' será apagada e volta a valer a da biblioteca.', 'Restaurar');
  if (!ok) return;
  await chrome.storage.sync.remove('snip:' + selected);
  setDirty(false);
  const lib = LIBMAP[selected];
  setTimeout(() => openItem({ ...lib, lib: true }), 300);
  toast('↩️ Original restaurado');
};

// ---------- busca, menu, backup ----------
$('q').addEventListener('input', renderList);
$('more').onclick = (e) => { e.stopPropagation(); $('menu').hidden = !$('menu').hidden; };
$('menu').onclick = async (e) => {
  const act = e.target.closest('button') && e.target.closest('button').dataset.act;
  if (!act) return;
  $('menu').hidden = true;
  if (act === 'export') exportBackup();
  if (act === 'import') $('file').click();
  if (act === 'seed') seed();
  if (act === 'reset') resetAll();
  if (act === 'unhide') {
    const keys = [...hidden].map((sc) => 'hide:' + sc);
    if (keys.length) await chrome.storage.sync.remove(keys);
    toast(keys.length ? '👁️ ' + keys.length + ' atalhos da biblioteca voltaram' : 'Nenhum atalho escondido');
  }
};
$('debug').onchange = () => { chrome.storage.sync.set({ 'cfg:debug': $('debug').checked }); toast($('debug').checked ? '🩻 Diagnóstico ligado' : 'Diagnóstico desligado'); };
$('seed2').onclick = seed;

async function resetAll() {
  const ok = await confirmDialog('🔄', 'Apagar tudo e recarregar?', 'Seus atalhos próprios e suas edições serão apagados. Fica só a biblioteca da extensão (' + LIB.length + ' atalhos e receitas), na versão original. Exporte um backup antes, se quiser guardar algo.', 'Apagar e recarregar');
  if (!ok) return;
  const all = await chrome.storage.sync.get(null);
  const keys = Object.keys(all).filter((k) => k.startsWith('snip:') || k.startsWith('hide:'));
  if (keys.length) await chrome.storage.sync.remove(keys);
  items = [];
  selected = null;
  setDirty(false);
  $('form').hidden = true;
  $('placeholder').hidden = false;
  await seed();
}

async function seed() {
  const obj = {};
  let added = 0;
  for (const s of DEFAULT_SNIPPETS) {
    if (items.some((i) => i.shortcut === s.shortcut)) continue;
    const m = META[s.shortcut] || ['Geral', '📝'];
    obj['snip:' + s.shortcut] = { title: s.title, text: s.text, folder: s.folder || m[0], icon: s.icon || m[1] };
    added++;
  }
  if (added) await chrome.storage.sync.set(obj);
  if (added) toast('📦 ' + added + ' atalhos adicionados');
}

function exportBackup() {
  const data = items.filter((i) => !i.lib).map(({ shortcut, title, text, folder, icon }) => ({ shortcut, title, text, folder, icon }));
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = 'atalhos-prontuario-backup.json';
  a.click();
  URL.revokeObjectURL(a.href);
  toast('⬇️ Backup baixado');
}

$('file').onchange = async (e) => {
  const f = e.target.files[0];
  if (!f) return;
  try {
    const list = JSON.parse(await f.text());
    if (!Array.isArray(list) || list.some((s) => !s.shortcut || typeof s.text !== 'string')) throw new Error('Arquivo inválido');
    const obj = {};
    for (const s of list) {
      const m = META[s.shortcut] || ['Geral', '📝'];
      obj['snip:' + s.shortcut] = { title: s.title || s.shortcut, text: s.text, folder: s.folder || m[0], icon: s.icon || m[1] };
    }
    await chrome.storage.sync.set(obj);
    toast('⬆️ ' + list.length + ' atalhos importados');
  } catch (err) {
    toast('Não consegui importar: ' + err.message);
  }
  e.target.value = '';
};

// ---------- teclado ----------
document.addEventListener('keydown', (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') { e.preventDefault(); save(); }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); $('q').focus(); }
  if (e.key === 'Escape') { $('emoji-pop').hidden = true; $('menu').hidden = true; }
});
window.addEventListener('beforeunload', (e) => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });

// estilos dos campos da prévia (os mesmos da janelinha nas páginas)
const st = document.createElement('style');
st.textContent = E.FORM_CSS.replace(/(^|\n)([^@\n{][^{\n]*)\{/g, (m0, nl, sel) => nl + sel.split(',').map((x) => '#pv-form ' + x.trim()).join(',') + '{');
document.head.appendChild(st);

chrome.storage.onChanged.addListener((_, area) => { if (area === 'sync') load(); });
setMode(false);
load();

$('bloco').onclick = () => chrome.runtime.sendMessage({ abrirBloco: true });
