# 03 · Sintaxe dos atalhos

Parecida com a do Text Blaze. Comandos entre chaves, argumentos separados por `;`.

## Comandos
| Comando | Exemplo | O que faz |
|---|---|---|
| Caixa de texto | `{formtext: name=Peso; default=; before= \| Peso ; after= kg}` | Campo de uma linha |
| Parágrafo | `{formparagraph: name=Medicações; before=Medicações em uso: }` | Campo de várias linhas |
| Menu | `{formmenu: name=Adesão; default=—; regular; irregular; before= Adesão ; after=.}` | Escolha única |
| Menu múltiplo | `{formmenu: name=Comorbidades; HAS; DM2; multiple=yes; before= de }` | Várias escolhas |
| Liga/desliga | `{formtoggle: name=Gestante; default=no}texto{endformtoggle}` | Trecho entra só se ligado |
| Data | `{time: DD/MM/YYYY}` | Data de hoje |
| Cursor | `{cursor}` | Onde o cursor fica depois de inserir |
| Nota | `{note}texto{endnote}` | Aparece só no formulário, não entra no texto |
| Negrito | `{b}texto{endb}` | Negrito em editores ricos (IPM, Google Docs, Bloco de consulta); em campo de texto simples entra sem negrito |

## Opções de menu
- `Rótulo => texto que entra`: o formulário mostra o rótulo, o prontuário recebe o texto.
- `___` dentro do texto: o formulário abre uma caixa de descrição para essa opção. Descrição vazia = valor vazio.
- `—` sozinho: opção vazia ("sem resposta"). Com `default=—`, o item some se ninguém escolher.

## Regra do campo vazio (pedido do Jairo: nada de "Peso:  kg")
- Campo vazio some **junto com** `before` e `after`.
- Linhas que ficam vazias, só com pontuação ou terminando em ":" são removidas.
- Separadores `|` sobrando são limpos.
- Todo atalho novo com campos deve usar before/after para os rótulos, nunca texto fixo fora do campo.

## Exemplos reais
`/sv`
```
{formtext: name=PA; before=PA ; after= mmHg}{formtext: name=FC; before= | FC ; after= bpm}{formtext: name=FR; before= | FR ; after= irpm}{formtext: name=Tax; before= | Tax ; after= °C}{formtext: name=SatO2; before= | SatO2 ; after=%}{formtext: name=Peso; before= | Peso ; after= kg}
```
Só PA e peso preenchidos → `PA 120x80 mmHg | Peso 70 kg`. Nada preenchido → nada.

`/oto`
```
Otoscopia:{formmenu: name=Orelha direita; default=Normal => CAE livre, MT íntegra, translúcida e com reflexo luminoso preservado; Cerume impactado => CAE com cerume impactado, impedindo a visualização da MT; Alterada => ___; —; before= à direita, ; after=.}{formmenu: name=Orelha esquerda; default=Normal => CAE livre, MT íntegra, translúcida e com reflexo luminoso preservado; Cerume impactado => CAE com cerume impactado, impedindo a visualização da MT; Alterada => ___; —; before= À esquerda, ; after=.}
```

Modelo de receita (gerado):
```
Amoxicilina{formtext: name=Nome comercial (opcional); before= (; after=)} {formmenu: name=Apresentação; default=500 mg, cápsula; ...}{formtext: name=Quantidade; default=21 cápsulas; before= ———— }
{formtext: name=Dose; default=Tomar 1 cápsula}, via oral, {formmenu: name=Frequência; default=de 8 em 8 horas; ...}, {formmenu: name=Duração; default=por 7 dias; ...}. [orientações]
```

## Teclas no formulário
Tab navega, Enter marca checkbox, Ctrl+Enter insere, Esc cancela.
