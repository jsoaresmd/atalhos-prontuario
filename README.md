# Atalhos de Prontuário

Extensão Chrome (Manifest V3) do Dr. Jairo Soares: digite um atalho (ex.: `/ar`) e ele vira texto pronto de prontuário; alguns atalhos abrem formulário. Inclui biblioteca embutida de receitas. Publicada na Chrome Web Store (privada, testadores).

## Estrutura
| Pasta | Conteúdo |
|---|---|
| `extensao/` | A extensão (é o que vai para a loja) |
| `receitas/` | `biblioteca_gen.py` gera `extensao/biblioteca.js` e as planilhas de conferência |
| `test/` | Testes Playwright + páginas de teste |
| `loja/` | Textos, política de privacidade e imagens da loja |
| `dados/` | Backups JSON e planilhas CSV de conferência |
| `docs/` | Documentação (estado atual, arquitetura, sintaxe, receitas, regras jurídicas, publicação, testes, histórico) |

## Uso rápido
```sh
sh setup-claude.sh     # liga o repo aos caminhos /home/claude/... usados pelos scripts
python3 receitas/biblioteca_gen.py   # regenera a biblioteca de receitas
sh empacotar.sh        # gera dist/atalhos-prontuario-loja-<versão>.zip
```
Instalar localmente para teste: chrome://extensions → Modo do desenvolvedor → Carregar sem compactação → pasta `extensao/`. (Não deixar junto com a versão da loja.)

Comece lendo `docs/01-estado-atual.md`.
