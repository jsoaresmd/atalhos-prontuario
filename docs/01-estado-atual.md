# 01 · Estado atual

_Atualizado em 14/12/2026._

## Identificação
| Item | Valor |
|---|---|
| Nome | Atalhos de Prontuário |
| Versão atual do código | **1.9.0** |
| Última versão publicada na loja | 1.5.1 (1.5.2 pode ter sido enviada; 1.9.0 a enviar) |
| ID na Chrome Web Store | `olcakfhadkonifboppoibagfjfnepibl` |
| Conferir versão instalada | `chrome-extension://olcakfhadkonifboppoibagfjfnepibl/manifest.json` |
| Visibilidade | **Não listada** (não aparece na busca da loja; instala quem tiver o link) |
| Política de privacidade | https://drjairosoares.com.br/politica-de-privacidade-atalhos-de-prontuario/ |
| Contato do desenvolvedor | jairoandrems@gmail.com |
| Código-fonte | https://github.com/jsoaresmd/atalhos-prontuario |
| Onde é usada | IPM (prontuário web da UBSF, com iframes e editor rico), iClinic (prescrição em texto livre), Google Keep e qualquer site; Google Docs a partir da 1.5.2 |

## O que já funciona
- Receitas com a 1ª linha (nome, apresentação, quantidade) em **negrito** e o modo de usar normal (1.9.0). Negrito só onde o campo aceita formatação; o Bloco virou editor rico e copia com negrito (HTML + texto simples).
- **Bloco de consulta** (1.8.0): janela própria aberta pelo ícone da extensão, por Ctrl+Shift+Y ou pelo botão 📝 na tela de atalhos. Escreve a consulta com atalhos e "📋 Copiar e limpar" (Ctrl+Shift+Enter) copia tudo e apaga, para colar em prontuário que não é página web. Rascunho guardado só no computador (chrome.storage.local), apagado ao copiar e limpar; "Desfazer" por 8 s.
- Expansão de atalhos em textarea, input, contenteditable, iframes (inclusive reescritos com document.write) e editores em design mode (IPM).
- Google Docs (1.5.2): modo próprio para o editor em canvas. Testado em imitação; **falta confirmar no Docs real**.
- Formulários: caixa de texto, parágrafo, menu (simples e múltiplo, com rótulo → texto e "pede descrição"), liga/desliga, data, cursor, nota.
- Campo vazio some do texto, junto com o texto antes/depois.
- Tela de gerenciamento: 3 colunas, pastas com emoji, busca (Ctrl+K), editor em blocos (chips), modo código, prévia ("Como vai aparecer" / "Texto final"), diálogos visuais para cada tipo de campo, botão "❓ Como criar".
- Exportar/importar backup (.json), "Apagar tudo e recarregar padrão", modo diagnóstico (badge preto).
- Biblioteca embutida de **263 receitas** em 12 pastas "Rx …", com ✏️ editar, ↩️ restaurar original, esconder e mostrar escondidos.
- Quantidade para 2 meses em uso contínuo e psicotrópicos (1.5.1), exceto Notificação A (30 dias).
- Proteção contra duas cópias instaladas (sem texto duplicado).

## Atalhos
- Tudo na biblioteca embutida: 92 atalhos do Jairo + 263 receitas = 355. Fonte dos atalhos: `dados/atalhos-biblioteca.json` (gerado a partir do backup dele em 16/12/2026). `extensao/defaults.js` ficou vazio.
- Atalho novo criado em conversa: entra em `dados/atalhos-biblioteca.json`, rodar `python3 receitas/biblioteca_gen.py`, commit. Vários podem se acumular; o zip sai no /versao.
- Cópias na conta iguais às da biblioteca são liberadas sozinhas ao abrir a tela de opções. O que ele editou continua como ✏️.
- Atalhos do padrão antigo que ele tinha apagado e ficaram fora: /alarmegeral, /alarmeped, /ret, /teste.

## Pendências
1. Enviar o zip 1.9.0 à loja e testar no Google Docs real (atalho simples, atalho com formulário, cancelar com Esc).
2. Jairo conferir as planilhas de receitas (conferencia-receitas-novas.csv, 222 linhas; receitas-2-meses-alteracoes.csv) e mandar correções.
3. Conferir na Portaria 344 vigente as notas de receituário (C1, B1, A3) de cada controlado.

## Ideias oferecidas, ainda não feitas
- Calculadora de dose por peso para pediatria (precisa de fórmula no motor e de tabela validada pelo Jairo).
- Aviso de primeiro uso e renomear o botão de carregar padrão, pensando em colegas (mais importante agora que a extensão está não listada).
- Compartilhar com colegas: basta mandar o link da loja (não precisa mais cadastrar testadores). Eles recebem os atalhos padrão e a biblioteca, não os atalhos pessoais.
- Regras de modelos e "âncoras de renovação" no projeto Direito Médico (regras-blindagem.md).

## Onde está cada coisa (repositório GitHub)
- `extensao/`: código da extensão. `sh empacotar.sh` gera `dist/atalhos-prontuario-loja-<versão>.zip` para a loja.
- `receitas/biblioteca_gen.py`: gerador da biblioteca.
- `dados/atalhos-psiquiatria-crianca.json`: 4 atalhos pediátricos.
- `dados/conferencia-receitas-novas.csv`, `dados/receitas-2-meses-alteracoes.csv`: planilhas para conferir.
- `docs/`: estes documentos.
