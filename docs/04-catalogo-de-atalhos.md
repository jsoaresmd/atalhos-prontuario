# 04 · Catálogo de atalhos

## Filosofia (decidida com o Jairo)
- Atalhos **curtos, um por sistema** (ex.: /oto, /acv, /ar), não modelos gigantes com lacunas "___".
- Formulários só onde há escolha real (sinais vitais, exame por sistemas, retorno psiquiátrico, rotina de crônicos).
- Texto sucinto; orientações de alarme curtas.
- Campo vazio some.

## Biblioteca de atalhos (92, desde 1.7.0)
Fonte: `dados/atalhos-biblioteca.json`. Versões "alteradas" com prefixo `/+` (formulário de achados), avaliações `/av…`, alarmes `/alarme…`, atestados `/at…`/`/decl…`.

**Atestados**: `/ataptidao` Aptidão física; `/atescola` Atestado – escola; `/atmatpre` Licença-maternidade – antes do parto; `/atpiscina` Atestado – piscina; `/attrab` Atestado – afastamento do trabalho; `/declcomp` Declaração de comparecimento; `/declmatpos` Licença-maternidade – parto já ocorrido; `/relmed` Relatório médico – acompanhamento

**Avaliação**: `/avabd` Avaliação – dor abdominal; `/aval` Avaliação – genérica; `/avasma` Avaliação – asma/sibilância; `/avcef` Avaliação – cefaleia; `/avdiar` Avaliação – diarreia/desidratação; `/avdm` Avaliação – DM descompensado; `/avfebre` Avaliação – febre em criança; `/avgest` Avaliação – gestante com queixa; `/avhas` Avaliação – HAS descompensada; `/avitu` Avaliação – ITU; `/avivas` Avaliação – IVAS/otite; `/avlomb` Avaliação – lombalgia; `/avmental` Avaliação – saúde mental com risco; `/avtorax` Avaliação – dor torácica

**Condutas**: `/alerg` Alergias; `/cdcron` Conduta crônicos; `/cdpsi` Conduta psiquiátrica; `/fecha` Fechamento; `/mev` Estilo de vida; `/recusa` Recusa

**Exame físico**: `/+abd` Abdome – alterado; `/+acv` Cardiovascular – alterado; `/+ar` Respiratório – alterado; `/+crianca` Geral criança – alterado; `/+eem` Estado mental – alterado; `/+geca` Hidratação – alterado (tabela MS); `/+geral` Geral adulto – alterado; `/+lomb` Coluna lombar – alterada; `/+mmii` Membros inferiores – alterado; `/+neuro` Neurológico – alterado; `/+oro` Oroscopia – alterada; `/+oto` Otoscopia – alterada (por orelha); `/+pediab` Pé diabético – alterado; `/+pele` Pele – alterada; `/+pesc` Pescoço – alterado; `/abd` Abdome; `/acv` Cardiovascular; `/ar` Aparelho Respiratório; `/crianca` Geral Criança; `/eem` Estado mental; `/geca` GECA; `/geral` Geral Adulto; `/lomb` Coluna Lombar; `/mmii` Membros inferiores; `/neuro` Neurológico; `/oro` Oroscopia; `/oto` Otoscopia; `/pediab` Pé diabético; `/pele` Pele; `/pesc` Pescoço

**Formulários**: `/exame` Exame físico por sistemas (formulário); `/rotina` Consulta de crônicos; `/sv` Sinais vitais (formulário)

**Prontuário Modelo**: `/cronico` /cronico

**Psiquiatria**: `/pedcdpsi` Conduta psiquiátrica – criança; `/pedeem` Estado mental – criança; `/pedpsi` Anamnese retorno psiquiátrico – criança; `/pedrenova` Retorno psiquiátrico – criança (formulário); `/psi` Controle psiquiátrico (curto); `/renovapsi` Retorno psiquiátrico (formulário)

**Registros**: `/exapres` Exame apresentado; `/relato` Relato de terceiro; `/semnet` Atendimento sem sistema

**Sinais de alarme**: `/alarmeabd` Alarme – dor abdominal; `/alarmeasma` Alarme – asma/sibilância; `/alarmecef` Alarme – cefaleia; `/alarmecovid` Sinais de Alarme COVID-19; `/alarmedengue` Sinais de Alarme Dengue; `/alarmediar` Alarme – diarreia/desidratação; `/alarmedm` Orientações diabetes; `/alarmefebre` Alarme – febre em criança; `/alarmegest` Alarme – gestante; `/alarmeglicemia` Alarme – DM descompensado; `/alarmehas` Alarme – HAS; `/alarmeitu` Alarme – ITU; `/alarmeivas` Alarme – IVAS/otite; `/alarmelomb` Alarme – lombalgia; `/alarmemental` Alarme – saúde mental com risco; `/alarmepernas` Sinais de Alarme Pernas; `/alarmepueri` Alarme – puericultura; `/alarmeresp` Sinais de Alarme Respiratório; `/alarmes` Sinais de alarme – escolher (formulário); `/alarmetce` Sinais de Alarme TCE; `/alarmetorax` Alarme – dor torácica

## Receitas
263 atalhos `/rx...` na biblioteca embutida (ver 05-receitas.md). `/rxlivre` = receita em texto livre.

## Convenções de nome
- Começam com `/`, minúsculas, sem acento.
- **Nenhum atalho pode ser prefixo de outro** (ex.: proibido /ret e /retpsi). O gerador e a tela de opções verificam conflito.
- Receitas: `/rx` + nome curto do fármaco. Quando colide, usar outro radical (ex.: /rxfloxlevo, /rxcetilevo, /rxdroxil).
- Pediatria: prefixo `/ped`. Alarmes: `/alarme...`. Condutas: `/cd...`.
- Pastas com emoji (ex.: Exame físico, Sinais de alarme, Condutas, Psiquiatria, Formulários, Rx …).
