# 09 · Histórico

## Origem
- Jairo usava modelos de prontuário por tipo de atendimento (gestante, criança, psicotrópico…). Começou no Text Blaze (grátis: 20 atalhos, formulários limitados a 5 usos/dia).
- Não gostou de lacunas "___" nem de textos longos: preferiu atalhos curtos por sistema.
- Decidiu criar extensão própria, sem limites, com os mesmos recursos.

## Versões
| Versão | Principal mudança |
|---|---|
| 1.0 | Atalhos de texto simples, importação de JSON |
| 1.1.x | Formulários; correções: parar após apagar (1.1.2/1.1.3), ouvintes no window (1.1.5, quebrou IPM), re-anexar com setInterval + Trusted Types no Keep (1.1.6), editor aninhado do IPM (1.1.7), texto entrando no começo (1.1.8), Enter em checkbox |
| 1.2 | Tela de gerenciamento bonita (pastas, emojis, prévia, editor visual) |
| 1.3.x | Editor em blocos, menus com rótulo, caixas de descrição; 1.3.2 corrigiu duplicação com duas cópias |
| 1.4.0 | Campo vazio some; botão reset; 78 atalhos (37 + 41 receitas). Primeira publicada e aprovada na loja |
| 1.5.0 | Biblioteca embutida de 263 receitas fora do limite da conta |
| 1.5.1 | Quantidade para 2 meses em uso contínuo e psicotrópicos (exceto Notificação A). Código passa a viver no GitHub (jsoaresmd/atalhos-prontuario). Publicada na loja como **não listada** |
| 1.5.2 | Suporte ao Google Docs (editor em canvas): apaga o atalho com Backspace simulado e insere como colagem |
| 1.5.2 (main) | /alarmecovid e 4 atalhos de psiquiatria infantil |
| 1.7.0 | Todos os atalhos do Jairo (92) entram na biblioteca embutida (fonte: dados/atalhos-biblioteca.json); defaults.js vazio; Google Docs incluído. Número acima de 1.6.0 porque o Jairo relatou estar com "1.60" |
| 1.8.0 | Bloco de consulta (escrever com atalhos e copiar para prontuário fora do navegador); ícone da extensão abre o Bloco |

## Pedidos de conteúdo já atendidos
- /oto com escolha por orelha (normal, cerume impactado, alterada com descrição, sem resposta).
- /alarmedm curto (hipoglicemia, alimentação, exercício).
- /rotina: início de consulta de crônicos.
- Versões pediátricas de psiquiatria (/pedpsi, /pedeem, /pedcdpsi, /pedrenova).
- Receitas com dose e apresentação editáveis, nome comercial opcional.
- Todos os atalhos com campos: vazio não aparece.

## Lições
- Testar sempre no cenário do IPM (iframes reescritos, editor rico).
- Ao instalar a versão da loja, desinstalar a cópia local (dados separados e risco de duplicação).
- Usuário confirma versão instalada pelo manifest.json no endereço chrome-extension://…
- Explicações para o Jairo: passos curtos, onde clicar.
| 1.9.0 | Receitas com 1ª linha em negrito ({b}…{endb}); Bloco de consulta vira editor rico e copia com negrito |
