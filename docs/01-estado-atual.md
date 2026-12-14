# 01 · Estado atual

_Atualizado em 14/12/2026._

## Identificação
| Item | Valor |
|---|---|
| Nome | Atalhos de Prontuário |
| Versão atual do código | **1.5.2** |
| Última versão aprovada na loja | 1.4.0 (1.5.0/1.5.1 enviadas ou a enviar) |
| ID na Chrome Web Store | `olcakfhadkonifboppoibagfjfnepibl` |
| Conferir versão instalada | `chrome-extension://olcakfhadkonifboppoibagfjfnepibl/manifest.json` |
| Visibilidade | Privada, testadores de confiança (contas do Jairo) |
| Política de privacidade | https://drjairosoares.com.br/politica-de-privacidade-atalhos-de-prontuario/ |
| Contato do desenvolvedor | jairoandrems@gmail.com |
| Código-fonte | https://github.com/jsoaresmd/atalhos-prontuario |
| Onde é usada | IPM (prontuário web da UBSF, com iframes e editor rico) e qualquer site; testada também no Google Keep |

## O que já funciona
- Expansão de atalhos em textarea, input, contenteditable, iframes (inclusive reescritos com document.write) e editores em design mode (IPM).
- Formulários: caixa de texto, parágrafo, menu (simples e múltiplo, com rótulo → texto e "pede descrição"), liga/desliga, data, cursor, nota.
- Campo vazio some do texto, junto com o texto antes/depois.
- Tela de gerenciamento: 3 colunas, pastas com emoji, busca (Ctrl+K), editor em blocos (chips), modo código, prévia ("Como vai aparecer" / "Texto final"), diálogos visuais para cada tipo de campo, botão "❓ Como criar".
- Exportar/importar backup (.json), "Apagar tudo e recarregar padrão", modo diagnóstico (badge preto).
- Biblioteca embutida de **263 receitas** em 12 pastas "Rx …", com ✏️ editar, ↩️ restaurar original, esconder e mostrar escondidos.
- Quantidade para 2 meses em uso contínuo e psicotrópicos (1.5.1), exceto Notificação A (30 dias).
- Proteção contra duas cópias instaladas (sem texto duplicado).

## Atalhos na conta do Jairo
- 42 padrão em defaults.js (inclui os 4 de psiquiatria infantil e /alarmecovid, desde 1.5.2).
- Regra: todo atalho novo criado em conversa entra em defaults.js na mesma entrega (versão nova), para não se perder no "Apagar tudo e recarregar padrão".

## Pendências
1. Enviar o zip 1.5.2 à loja (se houver versão anterior em análise, cancelar e enviar a 1.5.2).
2. Jairo conferir as planilhas de receitas (conferencia-receitas-novas.csv, 222 linhas; receitas-2-meses-alteracoes.csv) e mandar correções.
3. Conferir na Portaria 344 vigente as notas de receituário (C1, B1, A3) de cada controlado.

## Ideias oferecidas, ainda não feitas
- Calculadora de dose por peso para pediatria (precisa de fórmula no motor e de tabela validada pelo Jairo).
- Aviso de primeiro uso e renomear o botão de carregar padrão, pensando em colegas.
- Compartilhar com colegas (hoje: adicionar o e-mail deles como testadores; eles veem o botão de carregar padrão e recebem os atalhos padrão e a biblioteca, não os atalhos pessoais).
- Regras de modelos e "âncoras de renovação" no projeto Direito Médico (regras-blindagem.md).

## Onde está cada coisa (repositório GitHub)
- `extensao/`: código da extensão. `sh empacotar.sh` gera `dist/atalhos-prontuario-loja-<versão>.zip` para a loja.
- `receitas/biblioteca_gen.py`: gerador da biblioteca.
- `dados/atalhos-psiquiatria-crianca.json`: 4 atalhos pediátricos.
- `dados/conferencia-receitas-novas.csv`, `dados/receitas-2-meses-alteracoes.csv`: planilhas para conferir.
- `docs/`: estes documentos.
