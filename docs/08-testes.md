# 08 · Testes

Testes automatizados com Playwright + Google Chrome headless (`--load-extension`), na pasta `test/` do repositório.

## Como rodar
```
sh setup-claude.sh          # os scripts usam /home/claude/atalhos-prontuario, /home/claude/test etc.
pip install playwright --break-system-packages
python3 test/run2.py        # um por vez
```
Se /home/claude/atalhos-prontuario já existir como pasta comum, apagar ou renomear antes do setup.

## O que cada teste cobre
| Teste | Cobre |
|---|---|
| run2.py | Expansão em textarea, iframe e contenteditable |
| run4.py | /ar em textarea e contenteditable |
| run7.py | Página hostil; Enter marca checkbox |
| run8.py | Iframe reescrito com document.write; página com Trusted Types |
| run9.py | Editor aninhado tipo IPM (rodar com o caminho: `python3 test/run9.py /home/claude/atalhos-prontuario`) |
| gdocs.py | Imitação do Google Docs (gdocs.html): atalho simples, atalho com espaço, formulário, cancelar, digitar depois |
| run10.py, ui.py, wrapui.py | Tela de opções e diálogos |
| oto.py | Formulário /oto |
| empty.py, empty_ped.py | Campos vazios somem (/sv, /oto, /rotina, /renovapsi, /rxamox, pediátricos) |
| dup.py | Duas cópias instaladas → expansão única |
| reset.py | Apagar tudo e recarregar padrão |
| bloco.py | Bloco de consulta: atalho simples e com formulário, rascunho recuperado após recarregar, copiar e limpar, desfazer |
| gdocs.py | Google Docs (canvas) |
| lib.py | Biblioteca: libera cópias antigas, contador, editar → ✏️, restaurar, esconder/mostrar, expansão de receita na página |

## Páginas de teste
page.html, page2.html, hostile.html, docwrite.html, tt.html, ipmlike.html, ipmblur.html, demo.html.

## Checagem mínima antes de entregar versão
run2, run7, run8, run9, empty, dup, lib, gdocs — todos sem erro de página.

## Não testável aqui
O IPM real e o Google Docs real (só o Jairo). Pedir confirmação dele após cada versão.

## Observação
No run2, a linha "CE after esc" mostra `/ret` expandindo dentro de `/retpsi`: comportamento já existente na 1.5.1 (teste antigo, anterior à troca de nomes). Não é regressão.
