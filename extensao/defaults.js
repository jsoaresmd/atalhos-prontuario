const DEFAULT_SNIPPETS = [
  {
    "shortcut": "/geca",
    "title": "GECA",
    "text": "Avaliação de hidratação: olhos com profundidade normal, lágrimas presentes, boca e língua úmidas, bebe normalmente, prega desaparece rapidamente, pulso cheio, enchimento capilar < 2 s. Sem sinais de desidratação."
  },
  {
    "shortcut": "/geral",
    "title": "Geral Adulto",
    "text": "Ao exame: BEG, afebril, LOTE, corado, hidratado, acianótico, anictérico."
  },
  {
    "shortcut": "/crianca",
    "title": "Geral Criança",
    "text": "Ao exame: BEG, afebril, alerta, ativo e interativo, sem sinais de esforço respiratório."
  },
  {
    "shortcut": "/oro",
    "title": "Oroscopia",
    "text": "Oroscopia: mucosas íntegras e úmidas, sem lesões, hiperemia ou exsudatos."
  },
  {
    "shortcut": "/oto",
    "title": "Otoscopia",
    "text": "Otoscopia:{formmenu: name=Orelha direita; default=Normal => CAE livre, MT íntegra, translúcida e com reflexo luminoso preservado; Cerume impactado => CAE com cerume impactado, impedindo a visualização da MT; Alterada => ___; —; before= à direita, ; after=.}{formmenu: name=Orelha esquerda; default=Normal => CAE livre, MT íntegra, translúcida e com reflexo luminoso preservado; Cerume impactado => CAE com cerume impactado, impedindo a visualização da MT; Alterada => ___; —; before= À esquerda, ; after=.}",
    "folder": "Exame físico",
    "icon": "👂"
  },
  {
    "shortcut": "/pesc",
    "title": "Pescoço",
    "text": "Pescoço: sem linfonodomegalias palpáveis, tireoide não palpável, sem rigidez de nuca."
  },
  {
    "shortcut": "/acv",
    "title": "Cardiovascular",
    "text": "ACV: RCR 2T, BNF, sem sopros."
  },
  {
    "shortcut": "/ar",
    "title": "Aparelho Respiratório",
    "text": "AR: eupneico, expansibilidade preservada, MV+ bilateralmente, sem RA."
  },
  {
    "shortcut": "/abd",
    "title": "Abdome",
    "text": "Abdome: plano, RHA+, flácido, indolor à palpação, sem visceromegalias ou massas."
  },
  {
    "shortcut": "/mmii",
    "title": "Membros inferiores",
    "text": "MMII: aquecidos, sem edemas, pulsos periféricos presentes e simétricos, panturrilhas livres."
  },
  {
    "shortcut": "/psi",
    "title": "Controle de Tratamento Psiquiátrico",
    "text": "Paciente em acompanhamento regular neste serviço por transtorno mental em uso de psicofármacos. Refere estabilidade dos sintomas, com sono, apetite e rotina preservados. Relata boa adesão. Nega efeitos adversos e uso de álcool ou outras substâncias. Questionado ativamente, nega ideação suicida e auto/heteroagressividade."
  },
  {
    "shortcut": "/alarmegeral",
    "title": "Sinais de alarme Geral",
    "text": "Orientado a buscar atendimento imediato em caso de sinais de alarme, explicados ao paciente como: febre que não passa, boca muito seca, pouca sede ou pouco xixi, desmaio, vômitos que não param, diarreia forte, dor que não melhora com remédio ou falta de ar que vai piorando. Paciente expressou compreensão e concordância."
  },
  {
    "shortcut": "/alarmeabd",
    "title": "Sinais de Alarme Abdome",
    "text": "Orientado sobre sinais de alarme abdominal, explicados como: dor na barriga que não passa ou que se espalha, barriga dura, vômitos que não param, tontura, desmaio ou febre. Paciente compreendeu as instruções."
  },
  {
    "shortcut": "/alarmetorax",
    "title": "Sinais de Alarme Tórax",
    "text": "Enfatizada necessidade de procurar emergência se: dor ou aperto no peito, falta de ar com pouco esforço, febre por mais de 3 dias, desmaio ou mãos e pés frios e arroxeados. Paciente ciente da orientação."
  },
  {
    "shortcut": "/alarmetce",
    "title": "Sinais de Alarme TCE",
    "text": "Instruído sobre vigilância neurológica e sinais de alerta, explicados como: sonolência fora do normal ou confusão, vômitos fortes, dor de cabeça muito forte, convulsão, febre ou sinais de desidratação. Paciente ciente e de acordo."
  },
  {
    "shortcut": "/alarmedengue",
    "title": "Sinais de Alarme Dengue",
    "text": "Orientado sobre sinais de gravidade, explicados como: dor forte e contínua na barriga, vômitos que não param, tontura ao levantar, sangramento (pintinhas vermelhas na pele, sangue na gengiva ou no nariz), muito sono ou irritação. Reforçado beber bastante líquido. Paciente concorda."
  },
  {
    "shortcut": "/lomb",
    "title": "Coluna Lombar",
    "text": "Coluna lombar: sem deformidades, sem dor à palpação de processos espinhosos, Lasègue negativo bilateralmente, força e reflexos preservados em MMII."
  },
  {
    "shortcut": "/cdcron",
    "title": "Conduta Crônicos",
    "text": "CD: Reiteradas as mudanças de estilo de vida. Prescrição mantida, com orientação sobre os riscos de alterar doses por conta própria. Retorno conforme agendamento ou antes, se necessário. Paciente verbalizou compreensão."
  },
  {
    "shortcut": "/cdpsi",
    "title": "Conduta Psiquiátrico",
    "text": "CD: Decisão compartilhada de manter esquema atual após discussão de riscos e benefícios. Orientado a não alterar dose nem suspender por conta própria e a evitar álcool. Explicados os sinais de alarme (piora do humor, pensamentos de morte, agitação, tremores/rigidez, sonolência excessiva ou confusão). Se surgirem, procurar UPA/SAMU 192, CVV 188 ou CAPS. Retorno conforme agendamento ou antes, se necessário. Paciente compreende as orientações."
  },
  {
    "shortcut": "/alarmeresp",
    "title": "Sinais de Alarme Respiratório",
    "text": "Reforçados sinais de gravidade, explicados como: respiração muito rápida, costelas ou pescoço \"afundando\" ao respirar, lábios ou dedos roxos, dor no peito ao respirar ou cansaço extremo. Orientada busca imediata por serviço de urgência se houver piora. Paciente verbalizou entendimento."
  },
  {
    "shortcut": "/alarmecovid",
    "title": "Sinais de Alarme COVID-19",
    "text": "Orientado sobre sinais de gravidade, explicados como: falta de ar ou cansaço ao falar, saturação abaixo de 95% (se tiver oxímetro), dor ou pressão no peito que não passa, lábios ou dedos roxos, confusão ou muita sonolência, febre por mais de 3 dias ou piora depois de ter melhorado. Orientados isolamento, uso de máscara perto de outras pessoas e hidratação. Orientada busca imediata por serviço de urgência se houver qualquer sinal. Paciente verbalizou entendimento."
  },
  {
    "shortcut": "/alarmepernas",
    "title": "Sinais de Alarme Pernas",
    "text": "Instruído a buscar avaliação urgente se: dor forte na perna, uma perna mais inchada que a outra, perna quente, perda de força ou falta de ar de repente. Paciente ciente."
  },
  {
    "shortcut": "/alarmeped",
    "title": "Sinais de Alarme Criança",
    "text": "Sinais de alarme explicados ao responsável: febre em menor de 3 meses, dificuldade para respirar, recusa para mamar ou comer, vômitos repetidos, criança muito sonolenta ou muito irritada, convulsão, menos fraldas molhadas. Nesses casos, procurar atendimento imediato. Responsável verbalizou compreensão."
  },
  {
    "shortcut": "/pele",
    "title": "Pele",
    "text": "Pele: íntegra, sem exantemas, petéquias ou lesões."
  },
  {
    "shortcut": "/neuro",
    "title": "Neurológico",
    "text": "Neuro: Glasgow 15, pupilas isocóricas e fotorreagentes, força e sensibilidade preservadas e simétricas, marcha sem alterações, sem sinais meníngeos."
  },
  {
    "shortcut": "/pediab",
    "title": "Pé diabético",
    "text": "Pés: pele íntegra, sem lesões ou calosidades, pulsos pediosos presentes, sensibilidade protetora preservada ao monofilamento bilateralmente."
  },
  {
    "shortcut": "/eem",
    "title": "Estado mental",
    "text": "EEM: autocuidado preservado, colaborativo, vígil, orientado, humor eutímico, afeto congruente, pensamento lógico e coerente, sem alterações de sensopercepção, juízo crítico preservado."
  },
  {
    "shortcut": "/alerg",
    "title": "Alergias",
    "text": "Nega alergias medicamentosas."
  },
  {
    "shortcut": "/ret",
    "title": "Retorno",
    "text": "Retorno conforme agendamento ou antes, se sinais de alarme. Paciente verbalizou compreensão."
  },
  {
    "shortcut": "/mev",
    "title": "Estilo de vida",
    "text": "Estimulada mudança do estilo de vida, explicada como: comer menos açúcar, doces, massas e sal; comer mais frutas, verduras e grãos; beber bastante água; atividade física regular dentro do limite do paciente; sono adequado."
  },
  {
    "shortcut": "/semnet",
    "title": "Atendimento sem sistema",
    "text": "Atendimento registrado em prontuário externo em {time: DD/MM/YYYY} por indisponibilidade do sistema IPM. Sem acesso ao histórico eletrônico, agendamentos, encaminhamentos ou solicitação de exames. Paciente atendido com os recursos disponíveis e orientado a retornar quando o sistema for restabelecido, se necessário. Registro a ser transcrito para o prontuário eletrônico."
  },
  {
    "shortcut": "/sv",
    "title": "Sinais vitais (formulário)",
    "text": "{formtext: name=PA; before=PA ; after= mmHg}{formtext: name=FC; before= | FC ; after= bpm}{formtext: name=FR; before= | FR ; after= irpm}{formtext: name=Tax; before= | Tax ; after= °C}{formtext: name=SatO2; before= | SatO2 ; after=%}{formtext: name=Peso; before= | Peso ; after= kg}"
  },
  {
    "shortcut": "/exame",
    "title": "Exame físico por sistemas (formulário)",
    "text": "{formtoggle: name=Geral; default=no}{formtext: name=Geral; default=BEG, afebril, LOTE, corado, hidratado, acianótico, anictérico; before=Ao exame: ; after=.}\n{endformtoggle}{formtoggle: name=Oroscopia; default=no}{formtext: name=Oroscopia; default=mucosas íntegras e úmidas, sem lesões, hiperemia ou exsudatos; before=Oroscopia: ; after=.}\n{endformtoggle}{formtoggle: name=Otoscopia; default=no}{formtext: name=Otoscopia; default=CAE livres, MTs íntegras, translúcidas, com reflexo luminoso preservado bilateralmente; before=Otoscopia: ; after=.}\n{endformtoggle}{formtoggle: name=Pescoço; default=no}{formtext: name=Pescoço; default=sem linfonodomegalias palpáveis, tireoide não palpável, sem rigidez de nuca; before=Pescoço: ; after=.}\n{endformtoggle}{formtoggle: name=ACV; default=no}{formtext: name=ACV; default=RCR 2T, BNF, sem sopros; before=ACV: ; after=.}\n{endformtoggle}{formtoggle: name=AR; default=no}{formtext: name=AR; default=eupneico, expansibilidade preservada, MV+ bilateralmente, sem RA; before=AR: ; after=.}\n{endformtoggle}{formtoggle: name=Abdome; default=no}{formtext: name=Abdome; default=plano, RHA+, flácido, indolor à palpação, sem visceromegalias ou massas; before=Abdome: ; after=.}\n{endformtoggle}{formtoggle: name=MMII; default=no}{formtext: name=MMII; default=aquecidos, sem edemas, pulsos periféricos presentes e simétricos, panturrilhas livres; before=MMII: ; after=.}\n{endformtoggle}{formtoggle: name=Pele; default=no}{formtext: name=Pele; default=íntegra, sem exantemas, petéquias ou lesões; before=Pele: ; after=.}\n{endformtoggle}{formtoggle: name=Neuro; default=no}{formtext: name=Neuro; default=Glasgow 15, pupilas isocóricas e fotorreagentes, força e sensibilidade preservadas e simétricas, marcha sem alterações, sem sinais meníngeos; before=Neuro: ; after=.}\n{endformtoggle}"
  },
  {
    "shortcut": "/renovapsi",
    "title": "Retorno psiquiátrico (formulário)",
    "text": "Retorno para renovação de tratamento{formtext: name=Quadro; before= de }.{formparagraph: name=Fala do paciente (o que mudou); before= Desde a última consulta, relata: \"; after=\".}\n{formmenu: name=Sono; default=—; preservado; alterado; before=Sono ; after=. }{formmenu: name=Apetite; default=—; preservado; alterado; before=Apetite ; after=. }{formmenu: name=Rotina; default=—; preservada; prejudicada; before=Rotina/trabalho ; after=. }{formmenu: name=Adesão; default=—; regular; irregular; before=Adesão ; after=. }{formmenu: name=Efeitos adversos; default=—; nega; relata; before=Efeitos adversos: ; after=. }{formmenu: name=Álcool; default=—; nega; relata; before=Álcool/substâncias: ; after=. }{formmenu: name=Ideação; default=—; nega; relata; before=Questionado ativamente sobre ideação suicida e auto/heteroagressividade: ; after=.}\n{formparagraph: name=Detalhes do que foi relatado; before=Detalhes: }\n{formtext: name=PHQ-9; before=PHQ-9: }{formtext: name=GAD-7; before= | GAD-7: }\n{formtext: name=PA; before=PA ; after= mmHg}{formtext: name=FC; before= | FC ; after= bpm}{formtext: name=Peso; before= | Peso ; after= kg}\n{formparagraph: name=Medicações; before=Medicações em uso: }\n{formtext: name=EEM; default=vígil, orientado, humor eutímico, afeto congruente, pensamento lógico e coerente, sem alterações de sensopercepção, juízo crítico preservado; before=EEM: }\n{formtext: name=HD; before=HD: }\nCD: Em decisão compartilhada, {formmenu: name=Conduta; default=mantido esquema atual; ajustado esquema (ver medicações)}.{formtext: name=Orientação específica desta consulta; before= ; after=.} Orientado a não alterar dose por conta própria e evitar álcool. Sinais de alarme explicados (piora do humor, pensamentos de morte, agitação, sonolência excessiva); se surgirem, procurar UPA/SAMU 192, CVV 188 ou CAPS. Retorno {formtext: name=Retorno; default=conforme agendamento} ou antes, se necessário.",
    "folder": "Psiquiatria",
    "icon": "🧩"
  },
  {
    "shortcut": "/alarmes",
    "title": "Sinais de alarme – escolher (formulário)",
    "text": "{formtoggle: name=Geral; default=no}Orientado a buscar atendimento imediato em caso de sinais de alarme, explicados ao paciente como: febre que não passa, boca muito seca, pouca sede ou pouco xixi, desmaio, vômitos que não param, diarreia forte, dor que não melhora com remédio ou falta de ar que vai piorando. Paciente expressou compreensão e concordância.\n{endformtoggle}{formtoggle: name=Respiratório; default=no}Reforçados sinais de gravidade, explicados como: respiração muito rápida, costelas ou pescoço \"afundando\" ao respirar, lábios ou dedos roxos, dor no peito ao respirar ou cansaço extremo. Orientada busca imediata por serviço de urgência se houver piora. Paciente verbalizou entendimento.\n{endformtoggle}{formtoggle: name=Tórax; default=no}Enfatizada necessidade de procurar emergência se: dor ou aperto no peito, falta de ar com pouco esforço, febre por mais de 3 dias, desmaio ou mãos e pés frios e arroxeados. Paciente ciente da orientação.\n{endformtoggle}{formtoggle: name=Abdome; default=no}Orientado sobre sinais de alarme abdominal, explicados como: dor na barriga que não passa ou que se espalha, barriga dura, vômitos que não param, tontura, desmaio ou febre. Paciente compreendeu as instruções.\n{endformtoggle}{formtoggle: name=TCE; default=no}Instruído sobre vigilância neurológica e sinais de alerta, explicados como: sonolência fora do normal ou confusão, vômitos fortes, dor de cabeça muito forte, convulsão, febre ou sinais de desidratação. Paciente ciente e de acordo.\n{endformtoggle}{formtoggle: name=Pernas; default=no}Instruído a buscar avaliação urgente se: dor forte na perna, uma perna mais inchada que a outra, perna quente, perda de força ou falta de ar de repente. Paciente ciente.\n{endformtoggle}{formtoggle: name=Dengue; default=no}Orientado sobre sinais de gravidade, explicados como: dor forte e contínua na barriga, vômitos que não param, tontura ao levantar, sangramento (pintinhas vermelhas na pele, sangue na gengiva ou no nariz), muito sono ou irritação. Reforçado beber bastante líquido. Paciente concorda.\n{endformtoggle}{formtoggle: name=Criança; default=no}Sinais de alarme explicados ao responsável: febre em menor de 3 meses, dificuldade para respirar, recusa para mamar ou comer, vômitos repetidos, criança muito sonolenta ou muito irritada, convulsão, menos fraldas molhadas. Nesses casos, procurar atendimento imediato. Responsável verbalizou compreensão.\n{endformtoggle}"
  },
  {
    "shortcut": "/teste",
    "title": "Teste de todos os modos",
    "text": "{formtext: name=Paciente; before=Paciente: }\n{formparagraph: name=Queixa; before=Queixa: }\n{formmenu: name=Humor; default=—; eutímico; deprimido; ansioso; irritável; before=Humor: }\n{formmenu: name=Sintomas; febre; tosse; coriza; dor de garganta; multiple=yes; before=Sintomas: }\n{formtoggle: name=Incluir retorno; default=yes}{formtext: name=Dias; default=30; before=Retorno em ; after= dias.}\n{endformtoggle}Atendido em {time: DD/MM/YYYY}. Conduta: {cursor}",
    "folder": "Formulários",
    "icon": "🧪"
  },
  {
    "shortcut": "/rotina",
    "title": "Consulta de crônicos",
    "text": "Consulta de rotina para acompanhamento{formmenu: name=Comorbidades; HAS; DM2; dislipidemia; hipotireoidismo; obesidade; asma/DPOC; multiple=yes; before= de }{formtext: name=Outra comorbidade; before=, }.{formtext: name=Fala do paciente; before= Relata: \"; after=\".}{formmenu: name=Adesão; default=—; regular; irregular; before= Adesão ; after=.}{formmenu: name=Efeitos adversos; default=—; nega; relata; before= Efeitos adversos: ; after=.}\n{formparagraph: name=Medicações; before=Medicações em uso: }\n{formmenu: name=Alergias; default=—; nega alergias medicamentosas; relata; before=Alergias: }\nAo exame: BEG, LOTE.{formtext: name=PA; before= PA ; after= mmHg}{formtext: name=FC; before= | FC ; after= bpm}{formtext: name=Peso; before= | Peso ; after= kg}{formtext: name=HGT; before= | HGT ; after= mg/dL}\n{formtext: name=Exames revisados; before=Exames: }\nHD: {cursor}",
    "folder": "Formulários",
    "icon": "🩺"
  },
  {
    "shortcut": "/alarmedm",
    "title": "Orientações diabetes",
    "text": "{formtoggle: name=Hipoglicemia; default=yes}Orientado sobre hipoglicemia (tremor, suor frio, fome, tontura, confusão): tomar meio copo de suco ou refrigerante comum, medir de novo em 15 min e repetir se baixa. Se desmaiar, não dar nada pela boca e chamar SAMU 192.\n{endformtoggle}{formtoggle: name=Hiperglicemia; default=no}Orientado a procurar atendimento se muita sede, urinar muito, vômitos, falta de ar ou glicemia persistente acima de {formtext: name=Valor de alerta; default=300} mg/dL.\n{endformtoggle}{formtoggle: name=Alimentação; default=no}Orientada alimentação: não pular refeições, metade do prato com verduras, evitar açúcar, refrigerantes e sucos.\n{endformtoggle}{formtoggle: name=Exercício; default=no}Orientada caminhada 30 min, 5x por semana, nunca em jejum e levando uma bala ou suco.\n{endformtoggle}{formtoggle: name=Pés; default=no}Orientado olhar os pés diariamente, secar entre os dedos, não andar descalço; ferida ou bolha: procurar a UBS.\n{endformtoggle}{formtoggle: name=Insulina; default=no}Orientado guardar a insulina na geladeira (fora da porta e do congelador), fazer rodízio dos locais e não suspender por conta própria.\n{endformtoggle}{formtoggle: name=Dias de doença; default=no}Orientado que, se febre, vômitos ou diarreia, deve medir a glicemia mais vezes, hidratar-se e procurar a UBS.\n{endformtoggle}Paciente verbalizou compreensão.",
    "folder": "Sinais de alarme",
    "icon": "🩸"
  },
  {
    "shortcut": "/pedpsi",
    "title": "Anamnese retorno psiquiátrico – criança",
    "text": "Criança/adolescente em acompanhamento regular neste serviço por {formtext: name=Quadro; default=transtorno mental} em uso de psicofármacos, acompanhada por {formtext: name=Acompanhante (vínculo); default=responsável}. Segundo relato do responsável, mantém estabilidade dos sintomas, com sono, apetite e rotina preservados, sem prejuízo escolar novo. Boa adesão, com administração supervisionada pelo responsável. Nega efeitos adversos. Questionados ativamente, negam ideação suicida, autolesão e auto/heteroagressividade."
  },
  {
    "shortcut": "/pedeem",
    "title": "Estado mental – criança",
    "text": "EEM: criança em bom estado geral, colaborativa, interage com o examinador e com o acompanhante, contato visual adequado, humor eutímico, afeto congruente, linguagem adequada para a idade, pensamento organizado, sem alterações de sensopercepção, atividade motora adequada."
  },
  {
    "shortcut": "/pedcdpsi",
    "title": "Conduta psiquiátrica – criança",
    "text": "CD: Decisão compartilhada com o responsável e a criança de manter esquema atual. Orientado o responsável a administrar e supervisionar a medicação, não alterar dose nem suspender por conta própria e guardar os remédios fora do alcance de crianças. Explicados os sinais de alarme (pensamentos de morte, autolesão, agitação intensa, sonolência excessiva ou mudança brusca de comportamento); se surgirem, procurar UPA/SAMU 192, CAPSi ou CVV 188. Retorno conforme agendamento ou antes, se necessário. Responsável compreende as orientações."
  },
  {
    "shortcut": "/pedrenova",
    "title": "Retorno psiquiátrico – criança (formulário)",
    "text": "Retorno de criança/adolescente para renovação de tratamento{formtext: name=Quadro; before= de }{formtext: name=Idade; before=, ; after= anos}. Acompanhante: {formtext: name=Acompanhante (vínculo); default=mãe}.{formparagraph: name=Fala do responsável (o que mudou); before= Responsável relata: \"; after=\".}{formparagraph: name=Fala da criança; before= A criança relata: \"; after=\".}\n{formmenu: name=Escola; default=—; rendimento estável; melhora do rendimento; queda do rendimento; queixas de comportamento; before=Escola: ; after=. }{formmenu: name=Sono; default=—; preservado; alterado; before=Sono ; after=. }{formmenu: name=Apetite; default=—; preservado; reduzido; aumentado; before=Apetite ; after=. }{formmenu: name=Socialização; default=—; preservada; prejudicada; before=Socialização ; after=. }{formtext: name=Telas (horas/dia); before=Telas: ; after= h/dia. }\n{formmenu: name=Adesão; default=—; regular, supervisionada pelo responsável; irregular; before=Adesão ; after=. }{formmenu: name=Efeitos adversos; default=—; nega; relata; before=Efeitos adversos: ; after=. }{formparagraph: name=Quais efeitos adversos; before=Quais: ; after=. }\n{formmenu: name=Ideação/autolesão; default=—; nega; relata; before=Questionados ativamente sobre ideação suicida, autolesão e auto/heteroagressividade: ; after=. }{formmenu: name=Conversa a sós (adolescente); default=—; realizada; não realizada; before=Conversa a sós com o adolescente: ; after=. }{formmenu: name=Substâncias (adolescente); default=—; nega; relata; before=Álcool/substâncias: ; after=.}\n{formtext: name=Peso; before=Peso ; after= kg}{formtext: name=Estatura; before= | Estatura ; after= cm}{formtext: name=PA; before= | PA ; after= mmHg}{formtext: name=FC; before= | FC ; after= bpm}\n{formparagraph: name=Medicações; before=Medicações em uso: }\n{formtext: name=EEM; default=colaborativa, interage com o examinador, humor eutímico, afeto congruente, linguagem adequada para a idade, pensamento organizado, sem alterações de sensopercepção; before=EEM: }\n{formtext: name=HD; before=HD: }\nCD: Em decisão compartilhada com o responsável, {formmenu: name=Conduta; default=mantido esquema atual; ajustado esquema (ver medicações)}.{formtext: name=Orientação específica desta consulta; before= ; after=.} Orientado o responsável a supervisionar a medicação, não alterar dose por conta própria e guardar os remédios fora do alcance. Sinais de alarme explicados (pensamentos de morte, autolesão, agitação intensa, sonolência excessiva); se surgirem, procurar UPA/SAMU 192, CAPSi ou CVV 188. Retorno {formtext: name=Retorno; default=conforme agendamento} ou antes, se necessário. Responsável compreende as orientações."
  }
];
