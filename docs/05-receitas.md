# 05 · Biblioteca de receitas

## Visão geral
- 263 receitas (41 antigas + 222 novas), adultos. Pediatria por peso ficou de fora (precisa de calculadora validada).
- Ficam em `extensao/biblioteca.js`, gerado por `receitas/biblioteca_gen.py` (rodar `sh setup-claude.sh` antes, depois `python3 receitas/biblioteca_gen.py`). O gerador também valida duplicados e conflitos de prefixo e gera a planilha de conferência.
- Receitas antigas vêm de `receitas/atalhos-receitas.json` e são mapeadas para pastas por `OLD_CAT`.
- Pastas: Rx Dor e inflamação 💊, Rx Infecções 🦠, Rx Respiratório e alergia 🫁, Rx Digestivo 🍽️, Rx Cardiovascular ❤️, Rx Endócrino e diabetes 🩸, Rx Saúde mental 🧠, Rx Neurologia ⚡, Rx Mulher e urologia 🌸, Rx Pele 🧴, Rx Olhos e ouvidos 👁️, Rx Vitaminas e outros 🧪.

## Formato de cada receita
- 1ª linha envolvida em `{b}…{endb}` pelo gerador (negrito); 2ª linha (modo de usar) normal.
Função `rx(atalho, categoria, nome, apresentação, outras_apresentações, dose, frequência, duração, quantidade, orientação, via)`.
- Nome genérico; campo opcional "Nome comercial" entre parênteses (some se vazio).
- Menu de apresentação (cp, cáps, sol oral, gotas…) com as alternativas.
- Quantidade editável após "————" (some se apagada).
- Dose, frequência e duração editáveis; frequência e duração com menu.
- Sem nome de paciente nem data (pedido do Jairo).
- Preferência do Jairo: ao refazer receitas dele, manter o nome do medicamento como na original (inclusive comercial).

## Regras de quantidade (1.5.1)
- **Uso contínuo**: quantidade para 60 dias (comprimidos dobrados; 1 bisnaga/frasco/inalador/ampola → 2; insulinas "quantidade para 60 dias"; fitas 200 + 200 lancetas).
- **Psicotrópicos** (pasta Saúde mental, C1, B1): 60 dias; benzodiazepínicos e zolpidem "por 60 dias", 60 comprimidos.
- **Exceções**: Notificação A (metilfenidato, lisdexanfetamina) = 30 dias; anticoncepcionais orais (3 cartelas) e trimestral já cobrem 3 meses; tratamentos com prazo (lamotrigina em titulação, nicotina, betaistina, cinarizina) e "se necessário" (tramadol, codeína) inalterados.
- Lógica no gerador, bloco "quantidade para 2 meses" (função `dobra`, conjunto `SKIP60`).

## Portaria SVS/MS 344/1998 (conferido em 12/2026)
| Receituário | Listas | Quantidade máxima |
|---|---|---|
| Notificação A (amarela) | A1, A2, A3 | 30 dias (até 5 ampolas) |
| Notificação B (azul) | B1, B2 | 60 dias (até 5 ampolas) |
| Receita de controle especial (2 vias) | C1, C5 etc. | 60 dias (antiepilépticos/antiparkinsonianos podem ir até 6 meses) |
- Constantes no gerador: `C1`, `B1`, `A3` (texto da nota que entra na receita).
- Antes de afirmar enquadramento de um fármaco, conferir a lista vigente (RDCs de atualização do Anexo I).

## Pontos de atenção clínica
- Insulinas saem com "___ UI": dose sempre individual.
- Metotrexato: aviso de dose SEMANAL em destaque.
- Todas as doses são padrão de adulto para o Jairo validar; nunca apresentar como prescrição definitiva.

## Fluxo para mudar receitas
1. Editar `biblioteca_gen.py` (linha `A(...)` ou regra).
2. Rodar o gerador; conferir saída `dup [] conflitos []`.
3. Gerar CSV de conferência das alterações (`;` como separador, UTF-8 com BOM, abre no Excel).
4. Subir versão, testar, empacotar.
- Editar uma receita na tela de opções cria versão própria (✏️) só na conta do usuário; correções para todos vão pela biblioteca.
