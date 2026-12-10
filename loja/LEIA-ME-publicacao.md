# Publicar "Atalhos de Prontuário" na Chrome Web Store

## Arquivos deste pacote

| Arquivo | Para quê |
|---|---|
| `atalhos-prontuario-loja.zip` | O pacote que você envia à loja (o `manifest.json` já está na raiz do zip). Envie este zip, sem descompactar |
| `1-atalhos.png`, `2-formulario.png`, `3-tela-de-criacao.png` | Capturas de tela 1280×800 |
| `bloco-promocional-440x280.png` | Bloco promocional pequeno |
| `politica-de-privacidade.html` | Página para colocar no seu site |

---

## Passo 1 · Antes de tudo: backup dos atalhos

A versão da loja é tratada pelo Chrome como uma extensão diferente da que você instalou pela pasta, e **não enxerga os atalhos dela**.

1. Na extensão atual: menu ⋮ → **Exportar backup**. Guarde o `.json` no Drive.

## Passo 2 · Política de privacidade no seu site

1. Abra `politica-de-privacidade.html` e troque `SEU-EMAIL-AQUI` (aparece 2 vezes) pelo seu e-mail.
2. No WordPress do drjairosoares.com.br: **Páginas → Adicionar nova**, título "Política de Privacidade – Atalhos de Prontuário". Cole o conteúdo num bloco **HTML personalizado** e publique.
3. Anote o endereço, por exemplo `https://drjairosoares.com.br/atalhos-privacidade`.

## Passo 3 · Conta de desenvolvedor

1. Acesse https://chrome.google.com/webstore/devconsole com a conta Google que você usa no Chrome.
2. Aceite o contrato e pague a taxa única de US$ 5.
3. Em **Conta**, preencha o e-mail de contato e verifique o e-mail.
4. Ainda em **Conta**, na seção **Testadores de confiança** (Trusted testers), adicione o seu próprio Gmail. Se quiser, adicione também a conta que você usa no PC da UBSF.

## Passo 4 · Criar o item

1. **Novo item** → envie `atalhos-prontuario-loja.zip`.

### Aba "Detalhes da loja" (Store listing)

**Idioma:** Português (Brasil)
**Categoria:** Ferramentas (Produtividade)

**Descrição** (copie e cole):

```
Escreva o prontuário com atalhos.

Digite um atalho curto, como /ar, e ele vira na hora o texto que você cadastrou:
"AR: eupneico, expansibilidade preservada, MV+ bilateralmente, sem RA."

O QUE ELA FAZ
• Atalhos de texto: digitou, virou texto pronto.
• Formulários: alguns atalhos abrem uma janelinha com campos, menus, caixas de seleção e trechos que você liga e desliga. Você preenche, aperta Ctrl+Enter e o texto entra formatado.
• Data automática e posição do cursor depois de inserir.
• Pastas com figurinhas para organizar (Exame físico, Sinais de alarme, Condutas...).
• Tela de criação visual, com prévia ao vivo de como o atalho vai aparecer.
• Funciona em sistemas de prontuário eletrônico na web e em qualquer site com campo de texto.
• Backup: exporte e importe seus atalhos quando quiser.

PRIVACIDADE
Seus atalhos ficam só no seu Chrome e na sincronização da sua conta Google. A extensão não envia nada para servidores, não tem anúncios e não rastreia nada. O texto dos prontuários nunca é guardado nem enviado.
```

**Ícone:** já vai dentro do zip (`icons/icon128.png`). Se o formulário pedir à parte, use esse mesmo arquivo de dentro do zip.
**Capturas de tela:** `1-atalhos.png`, `2-formulario.png`, `3-tela-de-criacao.png`.
**Bloco promocional pequeno:** `bloco-promocional-440x280.png`.

### Aba "Privacidade" (Privacy practices)

**Finalidade única (Single purpose):**
```
Substituir atalhos de texto criados pelo próprio usuário (ex.: /ar) pelo texto cadastrado, nos campos de texto das páginas, para agilizar a escrita de prontuários e textos repetitivos.
```

**Justificativa da permissão "storage":**
```
Guardar os atalhos e as preferências criados pelo usuário, sincronizados apenas pela conta Google do próprio usuário (chrome.storage.sync).
```

**Justificativa das permissões de host (o script de conteúdo roda em todos os sites):**
```
Os atalhos são usados em sistemas de prontuário eletrônico e outros sites que mudam conforme o serviço de saúde onde o usuário trabalha, por isso não é possível listar os endereços com antecedência. O script só verifica o texto digitado logo antes do cursor para reconhecer o atalho e substituí-lo. Ele não lê nem guarda o conteúdo da página e não envia nada para fora do navegador.
```

**Código remoto (Remote code):** Não, não uso código remoto.

**Uso de dados (Data usage):** não marque nenhuma categoria de dados coletados. A extensão não coleta nada. Marque as três declarações:
- Não vendo nem transfiro dados de usuários a terceiros, exceto nos casos permitidos.
- Não uso nem transfiro dados de usuários para fins não relacionados à finalidade única do item.
- Não uso nem transfiro dados de usuários para determinar capacidade de crédito ou para empréstimos.

**URL da política de privacidade:** o endereço do Passo 2.

### Aba "Distribuição" (Distribution)

- **Pagamento:** Gratuito.
- **Visibilidade:** **Particular** (Private). Só os testadores de confiança do Passo 3 veem e instalam.
- **Regiões:** todas, ou só Brasil.

### Enviar

Clique em **Enviar para revisão**. Como a extensão roda em todos os sites, a revisão costuma levar alguns dias. O resultado chega por e-mail.

## Passo 5 · Depois de aprovada

1. Abra o link da extensão na loja (aparece no painel do desenvolvedor) e clique em **Usar no Chrome**.
2. Em `chrome://extensions`, **remova a versão antiga** (a carregada pela pasta). Se as duas ficarem ligadas, cada atalho expande duas vezes.
3. Na extensão nova: menu ⋮ → **Importar backup** → escolha o `.json` do Passo 1.
4. Pronto. Em outros computadores logados na mesma conta Google, com a sincronização de Extensões ligada, ela se instala sozinha e os atalhos vêm junto.

## Para publicar uma versão nova no futuro

1. Aumente o número em `"version"` no `manifest.json` (ex.: 1.2.0 → 1.2.1).
2. Gere o zip com o `manifest.json` na raiz.
3. No painel: item → **Pacote** → **Enviar novo pacote** → **Enviar para revisão**.
4. Depois da aprovação, o Chrome atualiza sozinho em todos os computadores.
