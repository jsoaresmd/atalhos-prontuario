chrome.runtime.onInstalled.addListener(({ reason }) => {
  if (reason === 'install') chrome.runtime.openOptionsPage();
});

// Clique no ícone (ou Ctrl+Shift+Y): abre o Bloco de consulta numa janela própria; se já estiver aberto, traz para a frente.
async function abrirBloco() {
  const url = chrome.runtime.getURL('bloco.html');
  const { blocoWin } = await chrome.storage.session.get('blocoWin');
  if (blocoWin) {
    try {
      await chrome.windows.update(blocoWin, { focused: true, drawAttention: true });
      return;
    } catch (_) { /* janela foi fechada */ }
  }
  const w = await chrome.windows.create({ url, type: 'popup', width: 560, height: 760, focused: true });
  await chrome.storage.session.set({ blocoWin: w.id });
}

chrome.action.onClicked.addListener(abrirBloco);
chrome.runtime.onMessage.addListener((m) => { if (m && m.abrirBloco) abrirBloco(); });
