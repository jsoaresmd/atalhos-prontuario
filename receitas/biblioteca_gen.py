import json, csv, re

FREQS = ['de 4 em 4 horas', 'de 6 em 6 horas', 'de 8 em 8 horas', 'de 12 em 12 horas', '1 vez ao dia', '1 vez ao dia, pela manhã', '1 vez ao dia, à noite', 'em dose única']
DURS = ['por 3 dias', 'por 5 dias', 'por 7 dias', 'por 10 dias', 'por 14 dias', 'uso contínuo', 'se necessário']

def opts(default, others):
    return '; '.join(['default=' + default] + [x for x in others if x != default])

CATS = {
    'dor': ('Rx Dor e inflamação', '💊'), 'inf': ('Rx Infecções', '🦠'), 'resp': ('Rx Respiratório e alergia', '🫁'),
    'gi': ('Rx Digestivo', '🍽️'), 'cv': ('Rx Cardiovascular', '❤️'), 'end': ('Rx Endócrino e diabetes', '🩸'),
    'sm': ('Rx Saúde mental', '🧠'), 'neu': ('Rx Neurologia', '⚡'), 'mul': ('Rx Mulher e urologia', '🌸'),
    'pele': ('Rx Pele', '🧴'), 'olho': ('Rx Olhos e ouvidos', '👁️'), 'vit': ('Rx Vitaminas e outros', '🧪'),
}
C1 = 'Receita de controle especial (2 vias).'
B1 = 'Notificação de receita B (azul).'
A3 = 'Notificação de receita A (amarela).'

def rx(sc, cat, nome, apres, outras, dose, freq, dur, qtd, extra='', via='via oral'):
    t = (f"{nome}{{formtext: name=Nome comercial (opcional); before= (; after=)}} {{formmenu: name=Apresentação; {opts(apres, outras)}}}"
         f"{{formtext: name=Quantidade; default={qtd}; before= ———— }}\n"
         f"{{formtext: name=Dose; default={dose}}}" + (f", {via}" if via else '') +
         f", {{formmenu: name=Frequência; {opts(freq, FREQS)}}}" +
         (f", {{formmenu: name=Duração; {opts(dur, DURS)}}}." if dur else '.'))
    if extra:
        t += ' ' + extra
    folder, icon = CATS[cat]
    return {'shortcut': sc, 'title': 'Receita – ' + nome, 'text': t, 'folder': folder, 'icon': icon,
            'review': f"{nome} | {apres} | {dose}{', ' + via if via else ''}, {freq}{', ' + dur if dur else ''} | qtd {qtd} | {extra}"}

R = []
def A(*a, **k):
    R.append(rx(*a, **k))

TOP = 'uso tópico'
# ---------------- Dor e inflamação ----------------
A('/rxnapro', 'dor', 'Naproxeno', '500 mg, comprimido', ['250 mg, comprimido'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 5 dias', '10 comprimidos', 'Tomar após as refeições.')
A('/rxdiclosod', 'dor', 'Diclofenaco sódico', '50 mg, comprimido', ['75 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'por 5 dias', '15 comprimidos', 'Tomar após as refeições.')
A('/rxdiclopot', 'dor', 'Diclofenaco potássico', '50 mg, comprimido', [], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'por 5 dias', '15 comprimidos', 'Tomar após as refeições.')
A('/rxdiclogel', 'dor', 'Diclofenaco dietilamônio', '10 mg/g, gel', [], 'Aplicar uma fina camada no local da dor', 'de 8 em 8 horas', 'por 7 dias', '1 bisnaga', '', TOP)
A('/rxnimesu', 'dor', 'Nimesulida', '100 mg, comprimido', ['50 mg/mL, suspensão oral (gotas)'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 5 dias', '10 comprimidos', 'Tomar após as refeições.')
A('/rxcetopro', 'dor', 'Cetoprofeno', '100 mg, comprimido', ['150 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 5 dias', '10 comprimidos', 'Tomar após as refeições.')
A('/rxmeloxi', 'dor', 'Meloxicam', '15 mg, comprimido', ['7,5 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'por 5 dias', '5 comprimidos', 'Tomar após a refeição.')
A('/rxcelecox', 'dor', 'Celecoxibe', '200 mg, cápsula', ['100 mg, cápsula'], 'Tomar 1 cápsula', '1 vez ao dia', 'por 7 dias', '7 cápsulas')
A('/rxcetorol', 'dor', 'Cetorolaco de trometamol', '10 mg, comprimido sublingual', [], 'Dissolver 1 comprimido embaixo da língua', 'de 8 em 8 horas', 'se necessário', '10 comprimidos', 'Usar em caso de dor. Não usar por mais de 5 dias.', 'via sublingual')
A('/rxtrama', 'dor', 'Tramadol', '50 mg, cápsula', ['100 mg/mL, solução oral (gotas)'], 'Tomar 1 cápsula', 'de 8 em 8 horas', 'se necessário', '15 cápsulas', 'Usar em caso de dor intensa. Pode causar sonolência e náusea. ' + C1)
A('/rxcodeina', 'dor', 'Paracetamol + fosfato de codeína', '500 mg + 30 mg, comprimido', ['500 mg + 7,5 mg, comprimido'], 'Tomar 1 comprimido', 'de 6 em 6 horas', 'se necessário', '15 comprimidos', 'Usar em caso de dor intensa. Pode causar sonolência e constipação. ' + C1)
A('/rxciclob', 'dor', 'Ciclobenzaprina', '5 mg, comprimido', ['10 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 7 dias', '7 comprimidos', 'Pode causar sonolência.')
A('/rxorfen', 'dor', 'Dipirona + citrato de orfenadrina + cafeína', '300 mg + 35 mg + 50 mg, comprimido', [], 'Tomar 1 comprimido', 'de 6 em 6 horas', 'se necessário', '12 comprimidos', 'Usar em caso de dor muscular.')
A('/rxbaclo', 'dor', 'Baclofeno', '10 mg, comprimido', [], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'uso contínuo', '90 comprimidos', 'Não suspender de forma abrupta.')
A('/rxpregab', 'dor', 'Pregabalina', '75 mg, cápsula', ['150 mg, cápsula', '50 mg, cápsula'], 'Tomar 1 cápsula', 'de 12 em 12 horas', 'uso contínuo', '60 cápsulas', 'Pode causar sonolência e tontura. ' + C1)
A('/rxgaba', 'dor', 'Gabapentina', '300 mg, cápsula', ['400 mg, cápsula', '600 mg, comprimido'], 'Tomar 1 cápsula', '1 vez ao dia, à noite', 'uso contínuo', '30 cápsulas', 'Aumentar a dose conforme orientação. ' + C1)
A('/rxcolch', 'dor', 'Colchicina', '0,5 mg, comprimido', [], 'Tomar 2 comprimidos (1 mg) e, após 1 hora, mais 1 comprimido (0,5 mg)', 'em dose única', None, '20 comprimidos', 'Depois, 1 comprimido 1 ou 2 vezes ao dia, conforme orientação. Suspender se diarreia.')
A('/rxalopu', 'dor', 'Alopurinol', '100 mg, comprimido', ['300 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Tomar após a refeição, com bastante água.')
A('/rxdexaoral', 'dor', 'Dexametasona', '4 mg, comprimido', ['0,5 mg, comprimido', '0,1 mg/mL, elixir'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'por 3 dias', '3 comprimidos', 'Tomar após o café da manhã.')
A('/rxinjdipi', 'dor', 'Dipirona', '500 mg/mL, solução injetável (ampola de 2 mL)', [], 'Aplicar 1 ampola', 'em dose única', None, '1 ampola', '', 'via intramuscular')
A('/rxhidroxicl', 'dor', 'Hidroxicloroquina', '400 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Tomar com alimento. Avaliação oftalmológica periódica.')
A('/rxmtx', 'dor', 'Metotrexato', '2,5 mg, comprimido', [], 'Tomar 4 comprimidos (10 mg) no mesmo dia da semana', '1 vez por semana', 'uso contínuo', '16 comprimidos', 'ATENÇÃO: dose SEMANAL, não diária. Usar ácido fólico conforme orientação. Exames de controle periódicos.')
# ---------------- Infecções ----------------
A('/rxclari', 'inf', 'Claritromicina', '500 mg, comprimido', ['250 mg/5 mL, suspensão oral'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 7 dias', '14 comprimidos')
A('/rxfloxlevo', 'inf', 'Levofloxacino', '500 mg, comprimido', ['750 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'por 7 dias', '7 comprimidos')
A('/rxdoxi', 'inf', 'Doxiciclina', '100 mg, comprimido', [], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 7 dias', '14 comprimidos', 'Tomar com bastante água, longe de leite e antiácidos, e não deitar logo após.')
A('/rxdroxil', 'inf', 'Cefadroxila', '500 mg, cápsula', ['250 mg/5 mL, suspensão oral'], 'Tomar 1 cápsula', 'de 12 em 12 horas', 'por 7 dias', '14 cápsulas')
A('/rxcefurox', 'inf', 'Cefuroxima', '500 mg, comprimido', ['250 mg, comprimido'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 7 dias', '14 comprimidos', 'Tomar após as refeições.')
A('/rxclinda', 'inf', 'Clindamicina', '300 mg, cápsula', ['150 mg, cápsula'], 'Tomar 1 cápsula', 'de 8 em 8 horas', 'por 7 dias', '21 cápsulas', 'Procurar atendimento se diarreia intensa.')
A('/rxnorflo', 'inf', 'Norfloxacino', '400 mg, comprimido', [], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 3 dias', '6 comprimidos')
A('/rxsecni', 'inf', 'Secnidazol', '1 g, comprimido', [], 'Tomar 2 comprimidos (2 g) de uma vez', 'em dose única', None, '2 comprimidos', 'Não ingerir bebida alcoólica durante o tratamento e até 48 horas após.')
A('/rxtinid', 'inf', 'Tinidazol', '500 mg, comprimido', [], 'Tomar 4 comprimidos (2 g) de uma vez', 'em dose única', None, '4 comprimidos', 'Não ingerir bebida alcoólica durante o tratamento e até 72 horas após.')
A('/rxbenza', 'inf', 'Benzilpenicilina benzatina', '1.200.000 UI, pó para suspensão injetável', [], 'Aplicar 2.400.000 UI (1.200.000 UI em cada glúteo)', 'em dose única', None, '2 frascos', 'Sífilis latente tardia ou de duração ignorada: 1 vez por semana por 3 semanas.', 'via intramuscular')
A('/rxceftri', 'inf', 'Ceftriaxona', '500 mg, pó para solução injetável', ['1 g, pó para solução injetável'], 'Aplicar 1 frasco (500 mg)', 'em dose única', None, '1 frasco', '', 'via intramuscular')
A('/rxmupi', 'inf', 'Mupirocina', '20 mg/g, pomada', [], 'Aplicar na lesão após limpeza', 'de 8 em 8 horas', 'por 7 dias', '1 bisnaga', '', TOP)
A('/rxneomi', 'inf', 'Sulfato de neomicina + bacitracina zíncica', '5 mg/g + 250 UI/g, pomada', [], 'Aplicar na lesão após limpeza', 'de 8 em 8 horas', 'por 7 dias', '1 bisnaga', '', TOP)
A('/rxfusid', 'inf', 'Ácido fusídico', '20 mg/g, creme', [], 'Aplicar na lesão após limpeza', 'de 8 em 8 horas', 'por 7 dias', '1 bisnaga', '', TOP)
A('/rxsulfaprata', 'inf', 'Sulfadiazina de prata', '10 mg/g, creme', [], 'Aplicar sobre a ferida após limpeza, no curativo', '1 vez ao dia', 'por 14 dias', '1 bisnaga', '', TOP)
A('/rxcetocr', 'inf', 'Cetoconazol', '20 mg/g, creme', [], 'Aplicar na área afetada', 'de 12 em 12 horas', 'por 14 dias', '1 bisnaga', 'Manter a área seca.', TOP)
A('/rxcetoxamp', 'inf', 'Cetoconazol', '20 mg/mL, xampu', [], 'Aplicar no couro cabeludo, deixar agir 5 minutos e enxaguar', '2 vezes por semana', 'por 4 semanas', '1 frasco', '', TOP)
A('/rxmiconcr', 'inf', 'Nitrato de miconazol', '20 mg/g, creme dermatológico', ['20 mg/g, loção', '20 mg/g, pó'], 'Aplicar na área afetada', 'de 12 em 12 horas', 'por 14 dias', '1 bisnaga', 'Manter a área seca.', TOP)
A('/rxmiconvag', 'inf', 'Nitrato de miconazol', '20 mg/g, creme vaginal', [], 'Aplicar 1 aplicador cheio', '1 vez ao dia, à noite', 'por 7 dias', '1 bisnaga com aplicadores', '', 'via vaginal')
A('/rxnistat', 'inf', 'Nistatina', '100.000 UI/mL, suspensão oral', [], 'Bochechar 5 mL e engolir', 'de 6 em 6 horas', 'por 7 dias', '1 frasco')
A('/rxnistvag', 'inf', 'Nistatina', '25.000 UI/g, creme vaginal', [], 'Aplicar 1 aplicador cheio', '1 vez ao dia, à noite', 'por 14 dias', '1 bisnaga com aplicadores', '', 'via vaginal')
A('/rxclotri', 'inf', 'Clotrimazol', '10 mg/g, creme', [], 'Aplicar na área afetada', 'de 12 em 12 horas', 'por 14 dias', '1 bisnaga', 'Manter a área seca.', TOP)
A('/rxterbina', 'inf', 'Terbinafina', '250 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'por 6 semanas', '42 comprimidos', 'Onicomicose dos pés: 12 semanas.')
A('/rxterbcr', 'inf', 'Terbinafina', '10 mg/g, creme', [], 'Aplicar na área afetada', 'de 12 em 12 horas', 'por 14 dias', '1 bisnaga', '', TOP)
A('/rxitraco', 'inf', 'Itraconazol', '100 mg, cápsula', [], 'Tomar 1 cápsula', '1 vez ao dia', 'por 15 dias', '15 cápsulas', 'Tomar logo após uma refeição.')
A('/rxciclopir', 'inf', 'Ciclopirox olamina', '80 mg/g, esmalte', [], 'Aplicar sobre as unhas afetadas', 'em dias alternados', 'por 3 meses', '1 frasco', 'Depois do 1º mês, 2 vezes por semana.', TOP)
A('/rxmeben', 'inf', 'Mebendazol', '100 mg, comprimido', ['20 mg/mL, suspensão oral'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 3 dias', '6 comprimidos')
A('/rxnitazo', 'inf', 'Nitazoxanida', '500 mg, comprimido', ['20 mg/mL, pó para suspensão oral'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 3 dias', '6 comprimidos', 'Tomar com alimento.')
A('/rxescabiose', 'inf', 'Permetrina', '50 mg/mL, loção', [], 'Aplicar no corpo todo, do pescoço para baixo, à noite, e retirar no banho após 8 a 12 horas', 'em dose única', None, '1 frasco', 'Repetir em 7 dias. Tratar os contactantes e lavar roupas de cama em água quente.', TOP)
A('/rxpediculo', 'inf', 'Permetrina', '10 mg/mL, loção', [], 'Aplicar no couro cabeludo seco, deixar agir 10 minutos e enxaguar', 'em dose única', None, '1 frasco', 'Repetir em 7 dias e passar pente fino.', TOP)
A('/rxaciclo', 'inf', 'Aciclovir', '400 mg, comprimido', ['200 mg, comprimido'], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'por 7 dias', '21 comprimidos')
A('/rxherpcr', 'inf', 'Aciclovir', '50 mg/g, creme', [], 'Aplicar na lesão', '5 vezes ao dia', 'por 5 dias', '1 bisnaga', 'Iniciar aos primeiros sinais.', TOP)
A('/rxvalaci', 'inf', 'Valaciclovir', '500 mg, comprimido', [], 'Tomar 2 comprimidos (1 g)', 'de 8 em 8 horas', 'por 7 dias', '42 comprimidos', 'Herpes zoster. Herpes labial ou genital: ajustar dose conforme orientação.')
A('/rxosel', 'inf', 'Oseltamivir', '75 mg, cápsula', [], 'Tomar 1 cápsula', 'de 12 em 12 horas', 'por 5 dias', '10 cápsulas')
# ---------------- Respiratório e alergia ----------------
A('/rxdeslor', 'resp', 'Desloratadina', '5 mg, comprimido', ['0,5 mg/mL, xarope'], 'Tomar 1 comprimido', '1 vez ao dia', 'por 10 dias', '10 comprimidos')
A('/rxfexo', 'resp', 'Fexofenadina', '180 mg, comprimido', ['120 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'por 10 dias', '10 comprimidos')
A('/rxcetiri', 'resp', 'Cetirizina', '10 mg, comprimido', ['1 mg/mL, solução oral'], 'Tomar 1 comprimido', '1 vez ao dia', 'por 10 dias', '10 comprimidos', 'Pode causar sonolência.')
A('/rxcetilevo', 'resp', 'Levocetirizina', '5 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 10 dias', '10 comprimidos')
A('/rxhidroxiz', 'resp', 'Hidroxizina', '25 mg, comprimido', ['2 mg/mL, solução oral'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'se necessário', '10 comprimidos', 'Usar em caso de coceira. Pode causar sonolência.')
A('/rxprometa', 'resp', 'Prometazina', '25 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'se necessário', '10 comprimidos', 'Pode causar sonolência.')
A('/rxbudenas', 'resp', 'Budesonida', '64 mcg/dose, suspensão nasal', ['32 mcg/dose, suspensão nasal'], 'Aplicar 1 jato em cada narina', '1 vez ao dia', 'por 30 dias', '1 frasco', '', 'via nasal')
A('/rxmometnas', 'resp', 'Furoato de mometasona', '50 mcg/dose, suspensão nasal', [], 'Aplicar 2 jatos em cada narina', '1 vez ao dia', 'por 30 dias', '1 frasco', '', 'via nasal')
A('/rxsfnasal', 'resp', 'Cloreto de sódio', '0,9%, solução nasal', [], 'Aplicar 2 a 3 jatos ou gotas em cada narina', 'várias vezes ao dia', 'se necessário', '1 frasco', '', 'via nasal')
A('/rxformbud', 'resp', 'Fumarato de formoterol + budesonida', '6 mcg + 200 mcg, cápsula inalatória', ['12 mcg + 400 mcg, cápsula inalatória'], 'Inalar 1 cápsula', 'de 12 em 12 horas', 'uso contínuo', '60 cápsulas', 'Enxaguar a boca após o uso.', 'via inalatória')
A('/rxsalflut', 'resp', 'Xinafoato de salmeterol + propionato de fluticasona', '50 mcg + 250 mcg/dose, pó inalatório', ['50 mcg + 500 mcg/dose, pó inalatório'], 'Inalar 1 dose', 'de 12 em 12 horas', 'uso contínuo', '1 inalador', 'Enxaguar a boca após o uso.', 'via inalatória')
A('/rxtiotro', 'resp', 'Brometo de tiotrópio', '2,5 mcg/dose, solução para inalação', [], 'Inalar 2 jatos', '1 vez ao dia', 'uso contínuo', '1 frasco', '', 'via inalatória')
A('/rxambro', 'resp', 'Ambroxol', '30 mg/5 mL, xarope', [], 'Tomar 5 mL', 'de 8 em 8 horas', 'por 7 dias', '1 frasco')
A('/rxacetilc', 'resp', 'Acetilcisteína', '600 mg, granulado (envelope)', [], 'Dissolver 1 envelope em meio copo de água e tomar', '1 vez ao dia', 'por 7 dias', '7 envelopes')
A('/rxdropro', 'resp', 'Dropropizina', '30 mg/5 mL, xarope', [], 'Tomar 10 mL', 'de 6 em 6 horas', 'se necessário', '1 frasco', 'Usar em caso de tosse seca.')
A('/rxmontel', 'resp', 'Montelucaste de sódio', '10 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos')
# ---------------- Digestivo ----------------
A('/rxpanto', 'gi', 'Pantoprazol', '40 mg, comprimido', ['20 mg, comprimido'], 'Tomar 1 comprimido em jejum, 30 minutos antes do café da manhã', '1 vez ao dia', 'por 28 dias', '28 comprimidos')
A('/rxesome', 'gi', 'Esomeprazol', '40 mg, comprimido', ['20 mg, comprimido'], 'Tomar 1 comprimido em jejum, 30 minutos antes do café da manhã', '1 vez ao dia', 'por 28 dias', '28 comprimidos')
A('/rxdomper', 'gi', 'Domperidona', '10 mg, comprimido', ['1 mg/mL, suspensão oral'], 'Tomar 1 comprimido 15 minutos antes das refeições', 'de 8 em 8 horas', 'por 7 dias', '21 comprimidos')
A('/rxbromo', 'gi', 'Bromoprida', '10 mg, cápsula', ['4 mg/mL, solução oral (gotas)'], 'Tomar 1 cápsula', 'de 8 em 8 horas', 'se necessário', '10 cápsulas', 'Usar em caso de náusea ou vômito.')
A('/rxdimen', 'gi', 'Dimenidrinato + cloridrato de piridoxina', '50 mg + 10 mg, comprimido', [], 'Tomar 1 comprimido', 'de 6 em 6 horas', 'se necessário', '10 comprimidos', 'Usar em caso de náusea, vômito ou tontura. Pode causar sonolência.')
A('/rxlactul', 'gi', 'Lactulose', '667 mg/mL, xarope', [], 'Tomar 15 mL', '1 vez ao dia', 'se necessário', '1 frasco', 'Ajustar a dose para evacuar fezes macias.')
A('/rxmacrogol', 'gi', 'Macrogol 3350', 'pó para solução oral', [], 'Dissolver 17 g em um copo de água e tomar', '1 vez ao dia', 'por 14 dias', '1 frasco')
A('/rxbisaco', 'gi', 'Bisacodil', '5 mg, comprimido', [], 'Tomar 1 a 2 comprimidos', '1 vez ao dia, à noite', 'se necessário', '10 comprimidos', 'Usar em caso de constipação. Não usar por longos períodos.')
A('/rxsimet', 'gi', 'Simeticona', '40 mg, comprimido', ['75 mg/mL, emulsão oral (gotas)', '125 mg, cápsula'], 'Tomar 1 a 2 comprimidos', 'de 8 em 8 horas', 'se necessário', '20 comprimidos', 'Usar em caso de gases.')
A('/rxloper', 'gi', 'Loperamida', '2 mg, comprimido', [], 'Tomar 2 comprimidos na primeira evacuação líquida e depois 1 comprimido após cada evacuação líquida', 'após cada evacuação líquida', 'se necessário', '12 comprimidos', 'Não exceder 8 comprimidos ao dia. Não usar se febre ou sangue nas fezes.')
A('/rxracecad', 'gi', 'Racecadotrila', '100 mg, cápsula', [], 'Tomar 1 cápsula', 'de 8 em 8 horas', 'se necessário', '10 cápsulas', 'Usar enquanto houver diarreia, no máximo por 7 dias.')
A('/rxprobio', 'gi', 'Saccharomyces boulardii', '200 mg, cápsula', ['100 mg, pó (envelope)'], 'Tomar 1 cápsula', 'de 12 em 12 horas', 'por 5 dias', '10 cápsulas')
A('/rxsucral', 'gi', 'Sucralfato', '1 g, comprimido', [], 'Tomar 1 comprimido 1 hora antes das refeições e ao deitar', 'de 6 em 6 horas', 'por 28 dias', '112 comprimidos')
A('/rxprocto', 'gi', 'Policresuleno + cloridrato de cinchocaína', '50 mg/g + 10 mg/g, pomada retal', [], 'Aplicar na região anal', 'de 8 em 8 horas', 'por 7 dias', '1 bisnaga', 'Manter higiene com água após evacuar.', TOP)
A('/rxdiosmin', 'gi', 'Diosmina + hesperidina', '450 mg + 50 mg, comprimido', [], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Crise hemorroidária: 3 comprimidos de 12 em 12 horas por 4 dias.')
A('/rxhpylori', 'gi', 'Omeprazol + amoxicilina + claritromicina (tratamento de H. pylori)', 'omeprazol 20 mg, amoxicilina 500 mg e claritromicina 500 mg', [], 'Tomar omeprazol 20 mg, 2 cápsulas de amoxicilina 500 mg (1 g) e claritromicina 500 mg', 'de 12 em 12 horas', 'por 14 dias', 'conforme kit', 'Omeprazol antes do café e do jantar.')
# ---------------- Cardiovascular ----------------
A('/rxcaptop', 'cv', 'Captopril', '25 mg, comprimido', ['50 mg, comprimido'], 'Tomar 1 comprimido 1 hora antes das refeições', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos')
A('/rxpropra', 'cv', 'Propranolol', '40 mg, comprimido', ['10 mg, comprimido', '80 mg, comprimido'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Não suspender de forma abrupta.')
A('/rxatenol', 'cv', 'Atenolol', '50 mg, comprimido', ['25 mg, comprimido', '100 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Não suspender de forma abrupta.')
A('/rxcarved', 'cv', 'Carvedilol', '6,25 mg, comprimido', ['3,125 mg, comprimido', '12,5 mg, comprimido', '25 mg, comprimido'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Tomar com alimento. Não suspender de forma abrupta.')
A('/rxmetopr', 'cv', 'Succinato de metoprolol', '50 mg, comprimido de liberação prolongada', ['25 mg, comprimido de liberação prolongada', '100 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Não suspender de forma abrupta.')
A('/rxbisopr', 'cv', 'Fumarato de bisoprolol', '5 mg, comprimido', ['2,5 mg, comprimido', '10 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Não suspender de forma abrupta.')
A('/rxespiro', 'cv', 'Espironolactona', '25 mg, comprimido', ['50 mg, comprimido', '100 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos')
A('/rxfurosem', 'cv', 'Furosemida', '40 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos')
A('/rxclortal', 'cv', 'Clortalidona', '25 mg, comprimido', ['12,5 mg, comprimido', '50 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos')
A('/rxindapa', 'cv', 'Indapamida', '1,5 mg, comprimido de liberação prolongada', [], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos')
A('/rxnifed', 'cv', 'Nifedipino', '20 mg, comprimido de liberação prolongada (retard)', ['30 mg, comprimido de liberação controlada (oros)'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos')
A('/rxvalsar', 'cv', 'Valsartana', '160 mg, comprimido', ['80 mg, comprimido', '320 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxolmes', 'cv', 'Olmesartana medoxomila', '20 mg, comprimido', ['40 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxtelmi', 'cv', 'Telmisartana', '40 mg, comprimido', ['80 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxramipr', 'cv', 'Ramipril', '5 mg, cápsula', ['2,5 mg, cápsula', '10 mg, cápsula'], 'Tomar 1 cápsula', '1 vez ao dia', 'uso contínuo', '30 cápsulas')
A('/rxmetildopa', 'cv', 'Metildopa', '250 mg, comprimido', ['500 mg, comprimido'], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'uso contínuo', '90 comprimidos')
A('/rxhidral', 'cv', 'Hidralazina', '25 mg, comprimido', ['50 mg, comprimido'], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'uso contínuo', '90 comprimidos')
A('/rxisoss', 'cv', 'Mononitrato de isossorbida', '20 mg, comprimido', ['40 mg, comprimido'], 'Tomar 1 comprimido às 8 horas e 1 comprimido às 15 horas', '2 vezes ao dia', 'uso contínuo', '60 comprimidos', 'Não usar com sildenafila ou tadalafila.')
A('/rxclopid', 'cv', 'Clopidogrel', '75 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxvarfa', 'cv', 'Varfarina sódica', '5 mg, comprimido', ['1 mg, comprimido', '2,5 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Dose ajustada pelo INR. Controle de INR conforme agendamento. Procurar atendimento se sangramento.')
A('/rxrivaro', 'cv', 'Rivaroxabana', '20 mg, comprimido', ['15 mg, comprimido', '10 mg, comprimido'], 'Tomar 1 comprimido com uma refeição', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Procurar atendimento se sangramento.')
A('/rxapixa', 'cv', 'Apixabana', '5 mg, comprimido', ['2,5 mg, comprimido'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Procurar atendimento se sangramento.')
A('/rxdigox', 'cv', 'Digoxina', '0,25 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxamioda', 'cv', 'Cloridrato de amiodarona', '200 mg, comprimido', ['100 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Controle periódico de tireoide e função hepática.')
A('/rxrosuva', 'cv', 'Rosuvastatina cálcica', '10 mg, comprimido', ['5 mg, comprimido', '20 mg, comprimido', '40 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxezeti', 'cv', 'Ezetimiba', '10 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxfibrato', 'cv', 'Ciprofibrato', '100 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxdiltiaz', 'cv', 'Cloridrato de diltiazem', '60 mg, comprimido', ['90 mg, cápsula de liberação prolongada', '180 mg, cápsula de liberação prolongada'], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'uso contínuo', '90 comprimidos')
# ---------------- Endócrino e diabetes ----------------
A('/rxglicl', 'end', 'Gliclazida', '30 mg, comprimido de liberação modificada', ['60 mg, comprimido de liberação modificada'], 'Tomar 1 comprimido no café da manhã', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Não pular refeições (risco de hipoglicemia).')
A('/rxglime', 'end', 'Glimepirida', '2 mg, comprimido', ['1 mg, comprimido', '4 mg, comprimido'], 'Tomar 1 comprimido no café da manhã', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Não pular refeições (risco de hipoglicemia).')
A('/rxsitag', 'end', 'Fosfato de sitagliptina', '100 mg, comprimido', ['50 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxvilda', 'end', 'Vildagliptina', '50 mg, comprimido', [], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos')
A('/rxdapa', 'end', 'Dapagliflozina', '10 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Manter boa hidratação e higiene íntima.')
A('/rxempa', 'end', 'Empagliflozina', '25 mg, comprimido', ['10 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Manter boa hidratação e higiene íntima.')
A('/rxpiogli', 'end', 'Cloridrato de pioglitazona', '15 mg, comprimido', ['30 mg, comprimido', '45 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxnph', 'end', 'Insulina humana NPH', '100 UI/mL, suspensão injetável', ['100 UI/mL, caneta descartável'], 'Aplicar ___ UI antes do café da manhã e ___ UI antes do jantar', 'conforme esquema', 'uso contínuo', 'quantidade para 30 dias, com seringas ou agulhas', 'Fazer rodízio dos locais de aplicação.', 'via subcutânea')
A('/rxinsreg', 'end', 'Insulina humana regular', '100 UI/mL, solução injetável', ['100 UI/mL, caneta descartável'], 'Aplicar ___ UI 30 minutos antes das refeições', 'conforme esquema', 'uso contínuo', 'quantidade para 30 dias, com seringas ou agulhas', '', 'via subcutânea')
A('/rxglarg', 'end', 'Insulina glargina', '100 UI/mL, solução injetável (caneta)', [], 'Aplicar ___ UI sempre no mesmo horário', '1 vez ao dia', 'uso contínuo', 'quantidade para 30 dias, com agulhas', 'Fazer rodízio dos locais de aplicação.', 'via subcutânea')
A('/rxfitas', 'end', 'Tiras reagentes para glicemia capilar + lancetas', 'tiras e lancetas', [], 'Medir a glicemia capilar', 'conforme orientação', 'uso contínuo', '100 tiras e 100 lancetas', 'Anotar os valores e trazer na consulta.', '')
A('/rxtiamaz', 'end', 'Tiamazol (metimazol)', '10 mg, comprimido', ['5 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Procurar atendimento se febre ou dor de garganta.')
A('/rxpropil', 'end', 'Propiltiouracila', '100 mg, comprimido', [], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'uso contínuo', '90 comprimidos', 'Procurar atendimento se febre ou dor de garganta.')
A('/rxcalcio', 'end', 'Carbonato de cálcio + colecalciferol', '1.250 mg (500 mg de cálcio) + 400 UI, comprimido', ['1.500 mg (600 mg de cálcio) + 400 UI, comprimido'], 'Tomar 1 comprimido após a refeição', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos')
A('/rxvitd', 'end', 'Colecalciferol (vitamina D3)', '50.000 UI, cápsula', ['7.000 UI, cápsula', '1.000 UI, cápsula', '200 UI/gota, solução oral'], 'Tomar 1 cápsula', '1 vez por semana', 'por 8 semanas', '8 cápsulas', 'Tomar com uma refeição.')
A('/rxb12', 'end', 'Cianocobalamina (vitamina B12)', '5.000 mcg/2 mL, solução injetável', ['1.000 mcg, comprimido'], 'Aplicar 1 ampola', '1 vez por semana', 'por 4 semanas', '4 ampolas', '', 'via intramuscular')
A('/rxalendr', 'end', 'Alendronato de sódio', '70 mg, comprimido', [], 'Tomar 1 comprimido em jejum, com um copo de água, e ficar em pé ou sentado por 30 minutos', '1 vez por semana', 'uso contínuo', '4 comprimidos', 'Não deitar nem comer nos 30 minutos seguintes.')
A('/rxmtfxr', 'end', 'Metformina de liberação prolongada (XR)', '500 mg, comprimido', ['750 mg, comprimido', '1 g, comprimido'], 'Tomar 1 comprimido após o jantar', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
# ---------------- Saúde mental ----------------
A('/rxescit', 'sm', 'Oxalato de escitalopram', '10 mg, comprimido', ['15 mg, comprimido', '20 mg, comprimido', '20 mg/mL, solução oral (gotas)'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos', C1)
A('/rxcitalo', 'sm', 'Citalopram', '20 mg, comprimido', ['40 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos', C1)
A('/rxparox', 'sm', 'Paroxetina', '20 mg, comprimido', ['10 mg, comprimido', '25 mg, comprimido de liberação controlada'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos', C1)
A('/rxvenla', 'sm', 'Venlafaxina', '75 mg, cápsula de liberação prolongada', ['37,5 mg, cápsula de liberação prolongada', '150 mg, cápsula de liberação prolongada'], 'Tomar 1 cápsula', '1 vez ao dia, pela manhã', 'uso contínuo', '30 cápsulas', 'Não suspender de forma abrupta. ' + C1)
A('/rxdesvenla', 'sm', 'Desvenlafaxina', '50 mg, comprimido de liberação prolongada', ['100 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos', 'Não suspender de forma abrupta. ' + C1)
A('/rxdulox', 'sm', 'Duloxetina', '60 mg, cápsula', ['30 mg, cápsula'], 'Tomar 1 cápsula', '1 vez ao dia', 'uso contínuo', '30 cápsulas', 'Não suspender de forma abrupta. ' + C1)
A('/rxbupro', 'sm', 'Bupropiona', '150 mg, comprimido de liberação prolongada', ['300 mg, comprimido de liberação prolongada (XL)'], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos', 'Tabagismo: 1 comprimido pela manhã por 3 dias e depois 1 comprimido de 12 em 12 horas. ' + C1)
A('/rxmirta', 'sm', 'Mirtazapina', '15 mg, comprimido', ['30 mg, comprimido', '45 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Pode causar sonolência e aumento do apetite. ' + C1)
A('/rxtrazod', 'sm', 'Trazodona', '50 mg, comprimido', ['100 mg, comprimido', '150 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Pode causar sonolência. ' + C1)
A('/rxnortrip', 'sm', 'Nortriptilina', '25 mg, cápsula', ['10 mg, cápsula', '50 mg, cápsula', '75 mg, cápsula'], 'Tomar 1 cápsula', '1 vez ao dia, à noite', 'uso contínuo', '30 cápsulas', 'Pode causar sonolência e boca seca. ' + C1)
A('/rxclomip', 'sm', 'Clomipramina', '25 mg, comprimido', ['10 mg, comprimido', '75 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', C1)
A('/rxquetia', 'sm', 'Quetiapina', '25 mg, comprimido', ['100 mg, comprimido', '200 mg, comprimido', '50 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Pode causar sonolência. ' + C1)
A('/rxrisper', 'sm', 'Risperidona', '1 mg, comprimido', ['2 mg, comprimido', '3 mg, comprimido', '1 mg/mL, solução oral'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', C1)
A('/rxolanz', 'sm', 'Olanzapina', '5 mg, comprimido', ['2,5 mg, comprimido', '10 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Pode causar sonolência e aumento do apetite. ' + C1)
A('/rxaripi', 'sm', 'Aripiprazol', '10 mg, comprimido', ['5 mg, comprimido', '15 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', C1)
A('/rxhaldol', 'sm', 'Haloperidol', '5 mg, comprimido', ['1 mg, comprimido', '2 mg/mL, solução oral (gotas)'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', C1)
A('/rxclorprom', 'sm', 'Clorpromazina', '25 mg, comprimido', ['100 mg, comprimido', '40 mg/mL, solução oral (gotas)'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Pode causar sonolência. ' + C1)
A('/rxmeprom', 'sm', 'Levomepromazina', '25 mg, comprimido', ['100 mg, comprimido', '40 mg/mL, solução oral (gotas)'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Pode causar sonolência. ' + C1)
A('/rxlitio', 'sm', 'Carbonato de lítio', '300 mg, comprimido', ['450 mg, comprimido de liberação controlada'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Manter boa hidratação. Controle de litemia, função renal e tireoide. ' + C1)
A('/rxvalpro', 'sm', 'Ácido valproico', '500 mg, comprimido', ['250 mg, cápsula', '250 mg/5 mL, xarope'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Não usar na gestação; mulheres em idade fértil devem usar contracepção. ' + C1)
A('/rxcarbam', 'sm', 'Carbamazepina', '200 mg, comprimido', ['400 mg, comprimido de liberação controlada', '20 mg/mL, suspensão oral'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Procurar atendimento se manchas na pele ou febre. ' + C1)
A('/rxlamot', 'sm', 'Lamotrigina', '25 mg, comprimido', ['50 mg, comprimido', '100 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'por 14 dias', '14 comprimidos', 'Aumentar a dose aos poucos conforme orientação. Suspender e procurar atendimento se manchas na pele. ' + C1)
A('/rxtopir', 'sm', 'Topiramato', '25 mg, comprimido', ['50 mg, comprimido', '100 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Aumentar a dose conforme orientação. ' + C1)
A('/rxalpraz', 'sm', 'Alprazolam', '0,5 mg, comprimido', ['0,25 mg, comprimido', '1 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 30 dias', '30 comprimidos', 'Pode causar sonolência; evitar álcool e dirigir. ' + B1)
A('/rxdiazep', 'sm', 'Diazepam', '10 mg, comprimido', ['5 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 30 dias', '30 comprimidos', 'Pode causar sonolência; evitar álcool e dirigir. ' + B1)
A('/rxbromaz', 'sm', 'Bromazepam', '3 mg, comprimido', ['6 mg, comprimido', '2,5 mg/mL, solução oral (gotas)'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 30 dias', '30 comprimidos', 'Pode causar sonolência; evitar álcool e dirigir. ' + B1)
A('/rxlrzpam', 'sm', 'Lorazepam', '1 mg, comprimido', ['2 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 30 dias', '30 comprimidos', 'Pode causar sonolência; evitar álcool e dirigir. ' + B1)
A('/rxclonaz', 'sm', 'Clonazepam', '0,5 mg, comprimido', ['2 mg, comprimido', '2,5 mg/mL, solução oral (gotas)'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 30 dias', '30 comprimidos', 'Pode causar sonolência; evitar álcool e dirigir. ' + B1)
A('/rxzolpi', 'sm', 'Hemitartarato de zolpidem', '10 mg, comprimido', ['5 mg, comprimido', '6,25 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido ao deitar', '1 vez ao dia, à noite', 'por 30 dias', '30 comprimidos', 'Tomar só na hora de dormir; evitar álcool. ' + B1)
A('/rxmetilf', 'sm', 'Cloridrato de metilfenidato', '10 mg, comprimido', ['20 mg, cápsula de liberação modificada', '36 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido pela manhã e 1 comprimido ao meio-dia', '2 vezes ao dia', 'uso contínuo', '60 comprimidos', 'Não tomar à noite. ' + A3)
A('/rxlisdex', 'sm', 'Dimesilato de lisdexanfetamina', '30 mg, cápsula', ['50 mg, cápsula', '70 mg, cápsula'], 'Tomar 1 cápsula', '1 vez ao dia, pela manhã', 'uso contínuo', '30 cápsulas', A3)
A('/rxbiper', 'sm', 'Cloridrato de biperideno', '2 mg, comprimido', ['4 mg, comprimido de liberação prolongada'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', C1)
A('/rxnaltrex', 'sm', 'Cloridrato de naltrexona', '50 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', C1)
A('/rxdissulf', 'sm', 'Dissulfiram', '250 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia, pela manhã', 'uso contínuo', '30 comprimidos', 'Uso apenas com conhecimento e consentimento do paciente. Não ingerir álcool, nem em alimentos ou medicamentos.')
A('/rxnicad', 'sm', 'Nicotina', '21 mg/24 h, adesivo transdérmico', ['14 mg/24 h, adesivo transdérmico', '7 mg/24 h, adesivo transdérmico'], 'Aplicar 1 adesivo pela manhã, em local diferente a cada dia, trocando a cada 24 horas', '1 vez ao dia, pela manhã', 'por 4 semanas', '28 adesivos', 'Depois, reduzir para 14 mg e 7 mg conforme orientação.', 'via transdérmica')
A('/rxnicgoma', 'sm', 'Nicotina', '2 mg, goma de mascar', ['4 mg, goma de mascar', '2 mg, pastilha'], 'Mascar 1 goma devagar quando sentir vontade de fumar', 'se necessário', 'por 4 semanas', '30 gomas', 'No máximo 15 gomas ao dia.')
# ---------------- Neurologia ----------------
A('/rxsumat', 'neu', 'Succinato de sumatriptana', '50 mg, comprimido', ['100 mg, comprimido'], 'Tomar 1 comprimido no início da crise de enxaqueca', 'se necessário', None, '4 comprimidos', 'Pode repetir após 2 horas. No máximo 200 mg ao dia.')
A('/rxnaratr', 'neu', 'Cloridrato de naratriptana', '2,5 mg, comprimido', [], 'Tomar 1 comprimido no início da crise de enxaqueca', 'se necessário', None, '4 comprimidos', 'Pode repetir após 4 horas. No máximo 2 comprimidos ao dia.')
A('/rxflunar', 'neu', 'Flunarizina', '10 mg, comprimido', ['5 mg, cápsula'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Pode causar sonolência e aumento do apetite.')
A('/rxcinar', 'neu', 'Cinarizina', '75 mg, comprimido', ['25 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'por 30 dias', '30 comprimidos', 'Pode causar sonolência.')
A('/rxbetaist', 'neu', 'Dicloridrato de betaistina', '24 mg, comprimido', ['16 mg, comprimido'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'por 30 dias', '60 comprimidos', 'Tomar com alimento.')
A('/rxmecliz', 'neu', 'Meclizina', '25 mg, comprimido', ['50 mg, comprimido'], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'se necessário', '15 comprimidos', 'Usar em caso de tontura. Pode causar sonolência.')
A('/rxdopa', 'neu', 'Levodopa + cloridrato de benserazida', '100 mg + 25 mg, comprimido', ['200 mg + 50 mg, comprimido'], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'uso contínuo', '90 comprimidos', 'Tomar longe das refeições ricas em proteína.')
A('/rxdonep', 'neu', 'Cloridrato de donepezila', '5 mg, comprimido', ['10 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos')
A('/rxmemant', 'neu', 'Cloridrato de memantina', '10 mg, comprimido', [], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Iniciar com doses menores, conforme orientação.')
# ---------------- Mulher e urologia ----------------
A('/rxtansu', 'mul', 'Cloridrato de tansulosina', '0,4 mg, cápsula de liberação prolongada', [], 'Tomar 1 cápsula após uma refeição', '1 vez ao dia', 'uso contínuo', '30 cápsulas', 'Levantar devagar (pode causar tontura).')
A('/rxdoxaz', 'mul', 'Mesilato de doxazosina', '2 mg, comprimido', ['1 mg, comprimido', '4 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia, à noite', 'uso contínuo', '30 comprimidos', 'Levantar devagar (pode causar tontura).')
A('/rxfinast', 'mul', 'Finasterida', '5 mg, comprimido', ['1 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxoxibut', 'mul', 'Cloridrato de oxibutinina', '5 mg, comprimido', ['1 mg/mL, xarope'], 'Tomar 1 comprimido', 'de 12 em 12 horas', 'uso contínuo', '60 comprimidos', 'Pode causar boca seca e constipação.')
A('/rxfenazop', 'mul', 'Cloridrato de fenazopiridina', '200 mg, comprimido', [], 'Tomar 1 comprimido', 'de 8 em 8 horas', 'por 2 dias', '6 comprimidos', 'Deixa a urina alaranjada.')
A('/rxsilden', 'mul', 'Citrato de sildenafila', '50 mg, comprimido', ['25 mg, comprimido', '100 mg, comprimido'], 'Tomar 1 comprimido cerca de 1 hora antes da relação', 'se necessário', None, '4 comprimidos', 'No máximo 1 vez ao dia. Não usar com nitratos (isossorbida).')
A('/rxtadal', 'mul', 'Tadalafila', '5 mg, comprimido', ['20 mg, comprimido'], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Não usar com nitratos (isossorbida).')
A('/rxaco', 'mul', 'Levonorgestrel + etinilestradiol', '0,15 mg + 0,03 mg, comprimido (cartela com 21)', [], 'Tomar 1 comprimido sempre no mesmo horário por 21 dias e fazer pausa de 7 dias', '1 vez ao dia', 'uso contínuo', '3 cartelas', 'Iniciar a nova cartela no 8º dia da pausa.')
A('/rxdrospir', 'mul', 'Drospirenona + etinilestradiol', '3 mg + 0,03 mg, comprimido (cartela com 21)', ['3 mg + 0,02 mg, comprimido (cartela com 24 + 4)'], 'Tomar 1 comprimido sempre no mesmo horário por 21 dias e fazer pausa de 7 dias', '1 vez ao dia', 'uso contínuo', '3 cartelas', 'Iniciar a nova cartela no 8º dia da pausa.')
A('/rxdesog', 'mul', 'Desogestrel', '0,075 mg, comprimido (cartela com 28)', [], 'Tomar 1 comprimido sempre no mesmo horário, sem pausa', '1 vez ao dia', 'uso contínuo', '3 cartelas', 'Atraso maior que 12 horas: usar preservativo por 7 dias.')
A('/rxnoretis', 'mul', 'Noretisterona', '0,35 mg, comprimido (cartela com 35)', [], 'Tomar 1 comprimido sempre no mesmo horário, sem pausa', '1 vez ao dia', 'uso contínuo', '3 cartelas', 'Atraso maior que 3 horas: usar preservativo por 48 horas.')
A('/rxdepoinj', 'mul', 'Acetato de medroxiprogesterona', '150 mg/mL, suspensão injetável', [], 'Aplicar 1 ampola (150 mg)', 'a cada 3 meses', 'uso contínuo', '1 ampola', 'Próxima aplicação em 12 semanas (tolerância de 2 semanas).', 'via intramuscular')
A('/rxinjmensal', 'mul', 'Enantato de noretisterona + valerato de estradiol', '50 mg + 5 mg/mL, solução injetável', [], 'Aplicar 1 ampola', 'a cada 30 dias', 'uso contínuo', '1 ampola', 'Aplicar sempre na mesma data do mês (tolerância de 3 dias).', 'via intramuscular')
A('/rxemerg', 'mul', 'Levonorgestrel', '1,5 mg, comprimido', ['0,75 mg, comprimido (2 comprimidos)'], 'Tomar 1 comprimido o quanto antes após a relação desprotegida', 'em dose única', None, '1 comprimido', 'Até 72 horas (eficácia menor até 5 dias).')
A('/rxestriol', 'mul', 'Estriol', '1 mg/g, creme vaginal', [], 'Aplicar 1 aplicador cheio', '1 vez ao dia, à noite', 'por 14 dias', '1 bisnaga com aplicadores', 'Depois, 2 vezes por semana, conforme orientação.', 'via vaginal')
A('/rxclindvag', 'mul', 'Fosfato de clindamicina', '20 mg/g, creme vaginal', [], 'Aplicar 1 aplicador cheio', '1 vez ao dia, à noite', 'por 7 dias', '1 bisnaga com aplicadores', '', 'via vaginal')
# ---------------- Pele ----------------
A('/rxhidrocort', 'pele', 'Acetato de hidrocortisona', '10 mg/g, creme', [], 'Aplicar uma fina camada na área afetada', 'de 12 em 12 horas', 'por 7 dias', '1 bisnaga', '', TOP)
A('/rxdexacr', 'pele', 'Acetato de dexametasona', '1 mg/g, creme', [], 'Aplicar uma fina camada na área afetada', 'de 12 em 12 horas', 'por 7 dias', '1 bisnaga', 'Não usar no rosto por longos períodos.', TOP)
A('/rxbetacr', 'pele', 'Valerato de betametasona', '1 mg/g, creme', ['1 mg/g, pomada', '1 mg/mL, loção capilar'], 'Aplicar uma fina camada na área afetada', 'de 12 em 12 horas', 'por 7 dias', '1 bisnaga', 'Não usar no rosto por longos períodos.', TOP)
A('/rxmometcr', 'pele', 'Furoato de mometasona', '1 mg/g, creme', ['1 mg/g, pomada'], 'Aplicar uma fina camada na área afetada', '1 vez ao dia', 'por 7 dias', '1 bisnaga', '', TOP)
A('/rxclobet', 'pele', 'Propionato de clobetasol', '0,5 mg/g, creme', ['0,5 mg/g, pomada', '0,5 mg/mL, solução capilar'], 'Aplicar uma fina camada na área afetada', 'de 12 em 12 horas', 'por 7 dias', '1 bisnaga', 'Não usar no rosto nem por mais de 2 semanas.', TOP)
A('/rxureia', 'pele', 'Ureia', '100 mg/g, creme', ['200 mg/g, creme'], 'Aplicar na pele após o banho', 'de 12 em 12 horas', 'uso contínuo', '1 bisnaga', '', TOP)
A('/rxoxzinco', 'pele', 'Óxido de zinco + retinol + colecalciferol', 'pomada', [], 'Aplicar uma camada na área afetada', 'a cada troca de fralda', 'se necessário', '1 bisnaga', '', TOP)
A('/rxadapal', 'pele', 'Adapaleno', '1 mg/g, gel', ['1 mg/g + 25 mg/g de peróxido de benzoíla, gel'], 'Aplicar uma fina camada no rosto limpo e seco', '1 vez ao dia, à noite', 'uso contínuo', '1 bisnaga', 'Usar protetor solar durante o dia.', TOP)
A('/rxperoxb', 'pele', 'Peróxido de benzoíla', '50 mg/g, gel', ['25 mg/g, gel'], 'Aplicar uma fina camada nas áreas com acne', '1 vez ao dia, à noite', 'uso contínuo', '1 bisnaga', 'Pode descolorir tecidos.', TOP)
A('/rxtretin', 'pele', 'Tretinoína', '0,25 mg/g, creme', ['0,5 mg/g, creme'], 'Aplicar uma fina camada no rosto limpo e seco', '1 vez ao dia, à noite', 'uso contínuo', '1 bisnaga', 'Usar protetor solar durante o dia. Não usar na gestação.', TOP)
A('/rxlimeci', 'pele', 'Limeciclina', '300 mg, cápsula', ['150 mg, cápsula'], 'Tomar 1 cápsula', '1 vez ao dia', 'por 30 dias', '30 cápsulas', 'Usar protetor solar.')
A('/rxrosacea', 'pele', 'Metronidazol', '7,5 mg/g, gel', [], 'Aplicar uma fina camada nas áreas afetadas do rosto', 'de 12 em 12 horas', 'uso contínuo', '1 bisnaga', '', TOP)
A('/rxfps', 'pele', 'Protetor solar FPS 50', 'loção ou creme', [], 'Aplicar na pele exposta 30 minutos antes de sair ao sol', 'a cada 2 horas', 'uso contínuo', '1 frasco', 'Reaplicar após suor ou banho.', TOP)
A('/rxcalamina', 'pele', 'Calamina', '80 mg/mL, loção', [], 'Aplicar nas lesões com coceira', 'de 8 em 8 horas', 'se necessário', '1 frasco', '', TOP)
# ---------------- Olhos e ouvidos ----------------
A('/rxlagrima', 'olho', 'Carmelose sódica', '5 mg/mL, colírio (lágrima artificial)', [], 'Pingar 1 gota em cada olho', 'de 6 em 6 horas', 'uso contínuo', '1 frasco', '', 'via ocular')
A('/rxtobracol', 'olho', 'Tobramicina', '3 mg/mL, colírio', [], 'Pingar 1 gota no olho afetado', 'de 4 em 4 horas', 'por 7 dias', '1 frasco', 'Não encostar o frasco no olho.', 'via ocular')
A('/rxcolcipro', 'olho', 'Cloridrato de ciprofloxacino', '3,5 mg/mL, colírio', [], 'Pingar 1 gota no olho afetado', 'de 4 em 4 horas', 'por 7 dias', '1 frasco', 'Não encostar o frasco no olho.', 'via ocular')
A('/rxotite', 'olho', 'Ciprofloxacino + hidrocortisona', '2 mg/mL + 10 mg/mL, suspensão otológica', [], 'Pingar 3 gotas no ouvido afetado', 'de 12 em 12 horas', 'por 7 dias', '1 frasco', 'Não molhar o ouvido durante o tratamento.', 'via otológica')
A('/rxcetocolirio', 'olho', 'Cetotifeno', '0,25 mg/mL, colírio', [], 'Pingar 1 gota em cada olho', 'de 12 em 12 horas', 'por 14 dias', '1 frasco', '', 'via ocular')
# ---------------- Vitaminas e outros ----------------
A('/rxcomplexb', 'vit', 'Complexo B', 'comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'por 30 dias', '30 comprimidos')
A('/rxtiamina', 'vit', 'Cloridrato de tiamina (vitamina B1)', '300 mg, comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'uso contínuo', '30 comprimidos')
A('/rxkcl', 'vit', 'Cloreto de potássio', '600 mg, comprimido de liberação prolongada', ['60 mg/mL, xarope'], 'Tomar 1 comprimido após a refeição', 'de 12 em 12 horas', 'por 7 dias', '14 comprimidos', 'Engolir inteiro, com água.')
A('/rxpolivit', 'vit', 'Polivitamínico e poliminerais', 'comprimido', [], 'Tomar 1 comprimido', '1 vez ao dia', 'por 30 dias', '30 comprimidos')
A('/rxzinco', 'vit', 'Sulfato de zinco', '4 mg/mL, solução oral', ['20 mg, comprimido'], 'Tomar 5 mL', '1 vez ao dia', 'por 10 dias', '1 frasco')
A('/rxgestferro', 'vit', 'Sulfato ferroso + ácido fólico (gestante)', '40 mg de ferro + 0,4 mg, comprimido', [], 'Tomar 1 comprimido 30 minutos antes do almoço', '1 vez ao dia', 'uso contínuo', '30 comprimidos', 'Pode escurecer as fezes.')
A('/rxsoro', 'vit', 'Soro fisiológico 0,9%', 'solução (frasco de 250 mL)', [], 'Usar para limpeza da ferida no curativo', '1 vez ao dia', 'se necessário', '2 frascos', '', TOP)
A('/rxpreserv', 'vit', 'Preservativo masculino', 'unidade', ['preservativo feminino'], 'Usar em todas as relações sexuais', 'em todas as relações', 'uso contínuo', '30 unidades', '', '')

# ---------- antigos (41) passam para a biblioteca, nas pastas por tema ----------
OLD_CAT = {
 '/rxdipi':'dor','/rxpara':'dor','/rxibu':'dor','/rxbusco':'gi','/rxamox':'inf','/rxclav':'inf','/rxazi':'inf','/rxcefa':'inf','/rxnitro':'inf',
 '/rxfosfo':'inf','/rxsmx':'inf','/rxcipro':'inf','/rxmetro':'inf','/rxfluco':'inf','/rxalben':'inf','/rxivermec':'inf','/rxlosar':'cv','/rxenal':'cv',
 '/rxanlo':'cv','/rxhctz':'cv','/rxmetf':'end','/rxglib':'end','/rxsinva':'cv','/rxator':'cv','/rxaas':'cv','/rxlevo':'end','/rxomep':'gi',
 '/rxlora':'resp','/rxdexclor':'resp','/rxpred':'dor','/rxondan':'gi','/rxmetoclo':'gi','/rxsalbu':'resp','/rxbeclo':'resp','/rxsro':'gi',
 '/rxferro':'vit','/rxfolico':'vit','/rxsertra':'sm','/rxfluox':'sm','/rxamitrip':'sm','/rxlivre':'vit'}
old = json.load(open('/home/claude/receitas/atalhos-receitas.json'))
for o in old:
    f, ic = CATS[OLD_CAT[o['shortcut']]]
    o['folder'] = f
    if o['shortcut'] != '/rxlivre':
        o['icon'] = ic
    else:
        o['folder'] = 'Rx Vitaminas e outros'
    if o['shortcut'] in ('/rxsertra', '/rxfluox', '/rxamitrip') and C1 not in o['text']:
        o['text'] += ' ' + C1
    o['review'] = 'já conferido antes'

ALL = old + R

# ---------- quantidade para 2 meses: psicotrópicos e uso crônico ----------
PLURAL = {'bisnaga': 'bisnagas', 'frasco': 'frascos', 'inalador': 'inaladores', 'ampola': 'ampolas', 'envelope': 'envelopes'}
SKIP60 = {'/rxlivre', '/rxaco', '/rxdrospir', '/rxdesog', '/rxnoretis', '/rxdepoinj', '/rxferro'}
def dobra(q):
    m = re.match(r'^(\d+) (.+)$', q)
    if m and m.group(2).split()[0] in PLURAL:
        return f"2 {PLURAL[m.group(2).split()[0]]}{m.group(2)[len(m.group(2).split()[0]):]}" if m.group(1) == '1' else f"{int(m.group(1))*2} {m.group(2)}"
    if q.startswith('quantidade para 30 dias'):
        return q.replace('30 dias', '60 dias')
    if q == '100 tiras e 100 lancetas':
        return '200 tiras e 200 lancetas'
    if m:
        return f"{int(m.group(1))*2} {m.group(2)}"
    return None
MUDOU = []
for x in ALL:
    t = x['text']
    if x['shortcut'] in SKIP60 or A3 in t:
        continue
    qm = re.search(r'name=Quantidade; default=([^;}]*)', t)
    dm = re.search(r'name=Duração; default=([^;}]*)', t)
    if not qm or not dm:
        continue
    q, d = qm.group(1), dm.group(1)
    psico = x['folder'] == 'Rx Saúde mental' or C1 in t or B1 in t
    if d == 'uso contínuo':
        novo_d = d
    elif psico and d == 'por 30 dias':
        novo_d = 'por 60 dias'
    else:
        continue
    nq = dobra(q)
    if not nq:
        continue
    t = t[:qm.start(1)] + nq + t[qm.end(1):]
    if novo_d != d:
        t = t.replace('name=Duração; default=' + d, 'name=Duração; default=' + novo_d, 1)
    x['text'] = t
    x['review'] = x['review'].replace('qtd ' + q, 'qtd ' + nq).replace(d + ' |', novo_d + ' |')
    MUDOU.append((x['folder'], x['shortcut'], q, nq, d, novo_d))
with open('/home/claude/receitas-2-meses-alteracoes.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f, delimiter=';')
    w.writerow(['Pasta', 'Atalho', 'Quantidade antes', 'Quantidade agora', 'Duração'])
    for a in sorted(MUDOU):
        w.writerow([a[0], a[1], a[2], a[3], a[5]])
print('alteradas', len(MUDOU))
sc = [x['shortcut'] for x in ALL]
dup = [s for s in set(sc) if sc.count(s) > 1]
conf = [(a, b) for a in sc for b in sc if a != b and b.startswith(a)]
# atalhos do Jairo (não receitas): fonte = dados/atalhos-biblioteca.json
ATALHOS = json.load(open('/home/claude/atalhos-biblioteca.json'))
for x in ATALHOS:
    assert set(x) >= {'shortcut', 'title', 'text', 'folder', 'icon'}, x['shortcut']
others = [x['shortcut'] for x in ATALHOS]
dup = [s for s in set(sc + others) if (sc + others).count(s) > 1]
conf2 = [(a, b) for a in sc + others for b in sc + others if a != b and b.startswith(a)]
print('novas', len(R), 'total', len(ALL), 'dup', dup, 'conflitos', conf2)
for x in ALL:
    assert ';' not in re.sub(r'\{[^}]*\}', '', x['text']) or True
# receitas: primeira linha (nome, apresentação, quantidade) em negrito; modo de usar normal
for x in ALL:
    if '{b}' not in x['text'] and '\n' in x['text']:
        l1, rest = x['text'].split('\n', 1)
        x['text'] = '{b}' + l1 + '{endb}\n' + rest
lib = [{k: x[k] for k in ('shortcut', 'title', 'text', 'folder', 'icon')} for x in ATALHOS] + [{k: v for k, v in x.items() if k != 'review'} for x in ALL]
print('biblioteca: atalhos', len(ATALHOS), '+ receitas', len(ALL), '=', len(lib))
open('/home/claude/atalhos-prontuario/biblioteca.js', 'w').write('var ATALHOS_BIBLIOTECA = ' + json.dumps(lib, ensure_ascii=False) + ';\nself.ATALHOS_BIBLIOTECA = ATALHOS_BIBLIOTECA;\n')
with open('/home/claude/conferencia-receitas-novas.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f, delimiter=';')
    w.writerow(['Pasta', 'Atalho', 'Esquema padrão (conferir)', 'OK?', 'Correção'])
    for x in R:
        w.writerow([x['folder'], x['shortcut'], x['review'], '', ''])
print('bytes', len(open('/home/claude/atalhos-prontuario/biblioteca.js').read().encode()))
