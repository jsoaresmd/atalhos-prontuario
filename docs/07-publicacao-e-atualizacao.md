# 07 · Publicação e atualização na Chrome Web Store

## Dados do item (já cadastrado)
- Painel: https://chrome.google.com/webstore/devconsole (conta do Jairo, taxa de US$ 5 paga).
- Visibilidade: **Não listada** desde a 1.5.1 (não aparece na busca; instala quem tiver o link). Antes era Privada, com testadores de confiança.
- Categoria: Produtividade → Ferramentas. Idioma: Português (Brasil).
- Política de privacidade: https://drjairosoares.com.br/politica-de-privacidade-atalhos-de-prontuario/
- Uso de dados declarado: "Atividade do usuário" e "Conteúdo do site" marcados; sem venda/transferência; não houve pergunta de código remoto.
- Descrição curta do manifest: "Digite um atalho (ex.: /ar) e ele vira o texto pronto. Formulários com campos e menus. Feito para prontuário médico."
- Aviso "Navegação segura aprimorada" aparece para desenvolvedor novo: normal, some com o tempo.
- Aviso de permissão ampla (ler e alterar dados em todos os sites) é inevitável, porque a extensão precisa funcionar em qualquer campo de texto.

## Publicar versão nova
1. Subir `version` no `manifest.json`.
2. Rodar `sh empacotar.sh` (gera `dist/atalhos-prontuario-loja-<versão>.zip` com o **manifest.json na raiz**). Erro "Nenhum manifesto encontrado" = zip errado.
3. Painel → item → **Pacote** → **Enviar novo pacote** → **Enviar para análise**.
4. Se houver versão ainda em análise, cancelar o envio dela antes.
5. Após aprovação, conferir em `chrome-extension://olcakfhadkonifboppoibagfjfnepibl/manifest.json`. O Chrome atualiza sozinho em algumas horas; para forçar: chrome://extensions → Modo do desenvolvedor → **Atualizar**.
6. Reabrir a tela da extensão. Normalmente não precisa "Apagar tudo".

## Antes de mudanças grandes
- Exportar backup (menu ⋮ → Exportar backup) e guardar no Drive.
- Lembrar: cópia instalada pela pasta e cópia da loja não compartilham atalhos. Não deixar as duas ativas.

## Arquivos da loja
- Capturas 1280×800: 1-atalhos.png, 2-formulario.png, 3-tela-de-criacao.png.
- Bloco promocional 440×280.
- politica-de-privacidade.html (já publicada no WordPress).
