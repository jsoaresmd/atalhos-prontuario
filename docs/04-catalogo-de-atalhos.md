# 04 · Catálogo de atalhos

## Filosofia (decidida com o Jairo)
- Atalhos **curtos, um por sistema** (ex.: /oto, /acv, /ar), não modelos gigantes com lacunas "___".
- Formulários só onde há escolha real (sinais vitais, exame por sistemas, retorno psiquiátrico, rotina de crônicos).
- Texto sucinto; orientações de alarme curtas.
- Campo vazio some.

## Padrão (defaults.js, 42)
| Atalho | Título |
|---|---|
| /geca | GECA |
| /geral | Geral Adulto |
| /crianca | Geral Criança |
| /oro | Oroscopia |
| /oto | Otoscopia (formulário: normal / cerume impactado / alterada / —, por orelha) |
| /pesc | Pescoço |
| /acv | Cardiovascular |
| /ar | Aparelho Respiratório |
| /abd | Abdome |
| /mmii | Membros inferiores |
| /lomb | Coluna Lombar |
| /pele | Pele |
| /neuro | Neurológico |
| /pediab | Pé diabético |
| /eem | Estado mental |
| /psi | Controle de Tratamento Psiquiátrico |
| /cdcron | Conduta Crônicos |
| /cdpsi | Conduta Psiquiátrico |
| /alerg | Alergias |
| /ret | Retorno |
| /mev | Estilo de vida |
| /semnet | Atendimento sem sistema |
| /alarmegeral, /alarmeabd, /alarmetorax, /alarmetce, /alarmedengue, /alarmeresp, /alarmepernas, /alarmeped | Sinais de alarme por tema |
| /alarmecovid | Sinais de alarme COVID-19 |
| /alarmedm | Orientações diabetes (hipoglicemia, alimentação, exercício; versão curta) |
| /alarmes | Sinais de alarme – escolher (formulário) |
| /sv | Sinais vitais (formulário) |
| /exame | Exame físico por sistemas (formulário com checkboxes) |
| /renovapsi | Retorno psiquiátrico (formulário) |
| /rotina | Consulta de crônicos (formulário) |
| /teste | Teste de todos os modos |

## Psiquiatria infantil (em defaults.js desde 1.5.2)
| Atalho | Título |
|---|---|
| /pedpsi | Anamnese retorno psiquiátrico – criança |
| /pedeem | Estado mental – criança |
| /pedcdpsi | Conduta psiquiátrica – criança |
| /pedrenova | Retorno psiquiátrico – criança (formulário) |

## Receitas
263 atalhos `/rx...` na biblioteca embutida (ver 05-receitas.md). `/rxlivre` = receita em texto livre.

## Convenções de nome
- Começam com `/`, minúsculas, sem acento.
- **Nenhum atalho pode ser prefixo de outro** (ex.: proibido /ret e /retpsi). O gerador e a tela de opções verificam conflito.
- Receitas: `/rx` + nome curto do fármaco. Quando colide, usar outro radical (ex.: /rxfloxlevo, /rxcetilevo, /rxdroxil).
- Pediatria: prefixo `/ped`. Alarmes: `/alarme...`. Condutas: `/cd...`.
- Pastas com emoji (ex.: Exame físico, Sinais de alarme, Condutas, Psiquiatria, Formulários, Rx …).
