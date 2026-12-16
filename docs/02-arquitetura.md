# 02 · Arquitetura técnica

## Arquivos (pasta `extensao/` do repositório)
| Arquivo | Função |
|---|---|
| `manifest.json` | MV3. Permissão só `storage`. content_scripts em `<all_urls>` com `all_frames: true`, `match_about_blank: true`, `run_at: document_start`. Ordem: `engine.js`, `biblioteca.js`, `content.js`. Service worker `background.js`. `options_page: options.html`. Ícones 16/32/48/128. |
| `engine.js` | Global `AtalhosEngine`: `parseTemplate`, `hasForm`, `buildFields`, `finalize`, `splitOption`, `FORM_CSS`, `FORM_RE`. Interpreta a sintaxe e monta o texto final. Usado pelo content script e pela tela de opções. |
| `biblioteca.js` | `var ATALHOS_BIBLIOTECA = [...]` com os 92 atalhos do Jairo (de `dados/atalhos-biblioteca.json`) + 263 receitas. **Gerado** por `receitas/biblioteca_gen.py`; não editar à mão. |
| `content.js` | Escuta digitação, detecta atalho, expande, abre formulário, insere. |
| `defaults.js` | `DEFAULT_SNIPPETS`: vazio desde 1.7.0 (tudo está na biblioteca). |
| `options.html/.css/.js` | Tela de gerenciamento. |
| `background.js` | Abre a tela de opções na instalação. Clique no ícone / Ctrl+Shift+Y (`commands._execute_action`) / mensagem `{abrirBloco:true}` abrem o Bloco de consulta em janela popup única (id em `storage.session`). |
| `bloco.html/.css/.js` | Bloco de consulta: textarea com engine.js + biblioteca.js + content.js carregados como scripts normais (content scripts não rodam em páginas da extensão). Rascunho em `chrome.storage.local` (`bloco:texto`). Sem permissão de clipboard: usa `navigator.clipboard.writeText` no clique. |

## Armazenamento (chrome.storage.sync)
- Limites: ~100 KB no total (QUOTA_BYTES 102400), ~8 KB por item, 512 itens. Por isso as receitas ficam no código (biblioteca), não na conta.
- Chaves:
  - `snip:<atalho>` = `{title, text, folder, icon}`
  - `hide:<atalho>` = receita da biblioteca escondida
  - `cfg:debug`, `cfg:folders`
- Dados são por ID de extensão: a cópia da loja e uma cópia "sem compactação" não compartilham atalhos.

## Biblioteca embutida (desde 1.5.0)
- content.js: junta os itens da biblioteca, a menos que exista `snip:` próprio (versão editada) ou `hide:`.
- Cópia antiga na conta igual à da biblioteca é liberada (options.js) e ignorada (content.js). Igualdade = mesmo título e texto da biblioteca começando pelo texto salvo; cópias legadas (pasta "Receitas" ou sem pasta) também casam ignorando os valores padrão de Quantidade e Duração (1.5.1).
- options.js: selos 📚 (biblioteca) e ✏️ (editada), botão ↩️ Restaurar original, excluir = esconder, menu ⋮ "Mostrar atalhos escondidos da biblioteca". Exportar inclui só os itens do usuário. Contador: "N atalhos (X seus + Y da biblioteca) · espaço na conta: Z%".
- "Apagar tudo e recarregar padrão" remove `snip:` e `hide:` e recarrega DEFAULT_SNIPPETS.

## Decisões de robustez no content.js (não desfazer)
| Problema que já aconteceu | Solução atual |
|---|---|
| Parava de funcionar depois de apagar texto | Buffer de teclas só como reserva; o texto é lido do próprio campo |
| IPM reescreve iframes com document.write e perdia os ouvintes | Ouvintes no `window` em captura + `setInterval(attach, 1000)` re-anexando |
| Editor do IPM em iframe aninhado / design mode | Anexa também nos iframes do mesmo domínio (profundidade até 4); suporte a design mode |
| Keep bloqueava `innerHTML` (Trusted Types/CSP) | Janela do formulário montada com DOM em shadow DOM + `adoptedStyleSheets` |
| Texto do formulário entrava no começo e "/exame" ficava | `relocate()` acha de novo a posição do atalho; foco volta à janela do frame antes de inserir |
| Enter em checkbox fechava o formulário | Alvo via `composedPath()[0]`; Enter marca, Ctrl+Enter insere, Esc cancela |
| Texto duplicado/truncado com duas cópias instaladas | Dono por página (`data-atalhos-owner` = runtime.id) e evento tratado uma vez só (`data-atalhos-ev`) |
| `/ret` era prefixo de `/retpsi` | Atalho que é prefixo de outro só expande após espaço; nomes sem prefixo comum |
| Formulário preso aberto | Checagem `isConnected` no estado do modal |
| Google Docs desenha o texto em canvas; teclas vão para iframe escondido `.docs-texteventtarget-iframe` (1.5.2) | `isDocsDoc` detecta esse iframe; atalho lido só do buffer de teclas; apaga com `keydown` Backspace simulado (keyCode 8), insere com evento `paste` (DataTransfer text/plain), posiciona o cursor com ArrowLeft (keyCode 37). Foco devolvido ao elemento que recebeu a tecla. `onKeyDown` ignora eventos não confiáveis (`!e.isTrusted`) |
- O formulário abre em `window.top`.
- Badge de diagnóstico: id `atalhos-prontuario-diag`, some quando o diagnóstico é desligado. Não usar com pacientes reais.

## Motor (engine.js) – pontos-chave
- `parseArgs` guarda before/after crus (só tira o espaço logo depois de `;`).
- Campo vazio vira o marcador `\u0001`; `tidy()` remove o marcador com before/after, linhas vazias, linhas só com pontuação ou terminadas em ":", e limpa separadores `|` sobrando (regex `/([.:,;])\s*\|\s*/g → '$1 '`).
- `splitOption`: `—` ou `-` = valor vazio; `Rótulo => texto`; `___` no texto = pede descrição (caixa aparece no formulário).

## Tela de opções – pontos-chave
- Editor em blocos: `#rich` contenteditable com chips; clicar no chip edita; colar código vira chips; modo código com textarea + realce.
- Diálogos: Escolha (linhas Opção / Texto que entra / pede descrição, ● padrão, "Pode ficar sem resposta"), Caixa de texto, Parágrafo, Várias escolhas, Liga/desliga, Data, Cursor, Nota.
- Área "Se ficar vazio, some do texto junto com: Texto antes / Texto depois" (`wrapArgs` põe espaço automático).
- `META`, `FOLDER_ORDER`, `FOLDER_ICONS` definem pastas e ícones.
