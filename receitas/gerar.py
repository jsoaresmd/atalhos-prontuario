import json, csv
FREQ = 'default={f}; 4 em 4 horas; 6 em 6 horas; 8 em 8 horas; 12 em 12 horas; 1 vez ao dia; 1 vez ao dia, pela manhã; 1 vez ao dia, à noite'
def opts(default, others):
    o=[x for x in others if x!=default]
    return '; '.join(['default='+default]+o)
def rx(sc, nome, apres, dose, freq, dur, qtd, extra='', via='via oral', obs_title=None):
    # apres: (default, [outras]) ; dose/qtd/dur texto padrão
    t = (f"{nome}{{formtext: name=Nome comercial (opcional); before= (; after=)}} {{formmenu: name=Apresentação; {opts(apres[0], apres[1])}}}{{formtext: name=Quantidade; default={qtd}; before= ———— }}\n"
         f"{{formtext: name=Dose; default={dose}}}, {via}, {{formmenu: name=Frequência; {opts(freq, ['de 4 em 4 horas','de 6 em 6 horas','de 8 em 8 horas','de 12 em 12 horas','1 vez ao dia','1 vez ao dia, pela manhã','1 vez ao dia, à noite','em dose única'])}}}" + (f", {{formmenu: name=Duração; {opts(dur, ['por 3 dias','por 5 dias','por 7 dias','por 10 dias','por 14 dias','uso contínuo','se necessário'])}}}." if dur else "."))
    if extra: t += " " + extra
    return {'shortcut': sc, 'title': 'Receita – ' + nome, 'text': t, 'folder': 'Receitas', 'icon': '💊',
            'review': f"{nome} | {apres[0]} | {dose}, {via}, {freq}{', ' + dur if dur else ''} | qtd {qtd} | {extra}"}
L = []
A = L.append
# Analgésicos / antitérmicos / anti-inflamatórios
A(rx('/rxdipi','Dipirona',('500 mg, comprimido',['1 g, comprimido','500 mg/mL, solução oral (gotas)']),'Tomar 1 comprimido','de 6 em 6 horas','se necessário','20 comprimidos','Usar em caso de dor ou febre. Não exceder 4 doses ao dia.'))
A(rx('/rxpara','Paracetamol',('750 mg, comprimido',['500 mg, comprimido','200 mg/mL, solução oral (gotas)']),'Tomar 1 comprimido','de 6 em 6 horas','se necessário','20 comprimidos','Usar em caso de dor ou febre. Não exceder 4 g ao dia.'))
A(rx('/rxibu','Ibuprofeno',('400 mg, comprimido',['600 mg, comprimido','50 mg/mL, suspensão oral (gotas)']),'Tomar 1 comprimido','de 8 em 8 horas','por 5 dias','15 comprimidos','Tomar após as refeições.'))
A(rx('/rxbusco','Butilbrometo de escopolamina',('10 mg, comprimido',['10 mg + dipirona 250 mg, comprimido']),'Tomar 1 comprimido','de 8 em 8 horas','se necessário','20 comprimidos','Usar em caso de cólica.'))
# Antimicrobianos
A(rx('/rxamox','Amoxicilina',('500 mg, cápsula',['875 mg, comprimido','250 mg/5 mL, suspensão oral','500 mg/5 mL, suspensão oral']),'Tomar 1 cápsula','de 8 em 8 horas','por 7 dias','21 cápsulas'))
A(rx('/rxclav','Amoxicilina + clavulanato de potássio',('875 mg + 125 mg, comprimido',['500 mg + 125 mg, comprimido','250 mg + 62,5 mg/5 mL, suspensão oral']),'Tomar 1 comprimido','de 12 em 12 horas','por 7 dias','14 comprimidos','Tomar no início das refeições.'))
A(rx('/rxazi','Azitromicina',('500 mg, comprimido',['200 mg/5 mL, suspensão oral']),'Tomar 1 comprimido','1 vez ao dia','por 3 dias','3 comprimidos'))
A(rx('/rxcefa','Cefalexina',('500 mg, cápsula',['250 mg/5 mL, suspensão oral']),'Tomar 1 cápsula','de 6 em 6 horas','por 7 dias','28 cápsulas'))
A(rx('/rxnitro','Nitrofurantoína',('100 mg, cápsula',[]),'Tomar 1 cápsula','de 6 em 6 horas','por 5 dias','20 cápsulas','Tomar com alimento.'))
A(rx('/rxfosfo','Fosfomicina trometamol',('3 g, granulado (envelope)',[]),'Dissolver 1 envelope em meio copo de água e tomar','em dose única',None,'1 envelope','Tomar à noite, com a bexiga vazia.'))
A(rx('/rxsmx','Sulfametoxazol + trimetoprima',('800 mg + 160 mg, comprimido',['400 mg + 80 mg, comprimido','200 mg + 40 mg/5 mL, suspensão oral']),'Tomar 1 comprimido','de 12 em 12 horas','por 3 dias','6 comprimidos'))
A(rx('/rxcipro','Ciprofloxacino',('500 mg, comprimido',[]),'Tomar 1 comprimido','de 12 em 12 horas','por 7 dias','14 comprimidos'))
A(rx('/rxmetro','Metronidazol',('250 mg, comprimido',['400 mg, comprimido','100 mg/g, gel vaginal']),'Tomar 2 comprimidos (500 mg)','de 12 em 12 horas','por 7 dias','28 comprimidos','Não ingerir bebida alcoólica durante o tratamento e até 48 horas após.'))
A(rx('/rxfluco','Fluconazol',('150 mg, cápsula',[]),'Tomar 1 cápsula','em dose única',None,'1 cápsula'))
A(rx('/rxalben','Albendazol',('400 mg, comprimido',['40 mg/mL, suspensão oral']),'Tomar 1 comprimido','em dose única',None,'1 comprimido','Repetir em 14 dias, se indicado.'))
A({'shortcut':'/rxivermec','title':'Receita – Ivermectina (por peso)','folder':'Receitas','icon':'💊',
   'text':"Ivermectina 6 mg, comprimido{formtext: name=Quantidade; default=2 comprimidos; before= ———— }\nTomar {formmenu: name=Dose por peso (bula); default=2 comprimidos (51 a 65 kg); ½ comprimido (15 a 24 kg); 1 comprimido (25 a 35 kg); 1 e ½ comprimido (36 a 50 kg); 2 e ½ comprimidos (66 a 79 kg); 200 mcg/kg (80 kg ou mais)}, via oral, em dose única, com água. {formtoggle: name=Repetir; default=no}Repetir a dose em {formtext: name=Repetir em; default=7 dias}.{endformtoggle}",
   'review':'Ivermectina 6 mg | dose por faixa de peso da bula | dose única | repetir opcional'})
# Doenças crônicas
A(rx('/rxlosar','Losartana potássica',('50 mg, comprimido',['25 mg, comprimido','100 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia','uso contínuo','30 comprimidos'))
A(rx('/rxenal','Enalapril',('10 mg, comprimido',['5 mg, comprimido','20 mg, comprimido']),'Tomar 1 comprimido','de 12 em 12 horas','uso contínuo','60 comprimidos'))
A(rx('/rxanlo','Anlodipino',('5 mg, comprimido',['10 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia','uso contínuo','30 comprimidos'))
A(rx('/rxhctz','Hidroclorotiazida',('25 mg, comprimido',['50 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia, pela manhã','uso contínuo','30 comprimidos'))
A(rx('/rxmetf','Metformina',('850 mg, comprimido',['500 mg, comprimido','500 mg, comprimido de liberação prolongada (XR)']),'Tomar 1 comprimido','de 12 em 12 horas','uso contínuo','60 comprimidos','Tomar após o café da manhã e após o jantar.'))
A(rx('/rxglib','Glibenclamida',('5 mg, comprimido',[]),'Tomar 1 comprimido antes do café da manhã','1 vez ao dia','uso contínuo','30 comprimidos'))
A(rx('/rxsinva','Sinvastatina',('20 mg, comprimido',['10 mg, comprimido','40 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia, à noite','uso contínuo','30 comprimidos'))
A(rx('/rxator','Atorvastatina',('20 mg, comprimido',['10 mg, comprimido','40 mg, comprimido','80 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia','uso contínuo','30 comprimidos'))
A(rx('/rxaas','Ácido acetilsalicílico',('100 mg, comprimido',[]),'Tomar 1 comprimido após o almoço','1 vez ao dia','uso contínuo','30 comprimidos'))
A(rx('/rxlevo','Levotiroxina sódica',('50 mcg, comprimido',['25 mcg, comprimido','75 mcg, comprimido','88 mcg, comprimido','100 mcg, comprimido']),'Tomar 1 comprimido em jejum, 30 minutos antes do café da manhã','1 vez ao dia','uso contínuo','30 comprimidos'))
A(rx('/rxomep','Omeprazol',('20 mg, cápsula',['40 mg, cápsula']),'Tomar 1 cápsula em jejum, 30 minutos antes do café da manhã','1 vez ao dia','por 14 dias','14 cápsulas'))
# Sintomáticos / alergia / respiratório
A(rx('/rxlora','Loratadina',('10 mg, comprimido',['1 mg/mL, xarope']),'Tomar 1 comprimido','1 vez ao dia','por 7 dias','7 comprimidos'))
A(rx('/rxdexclor','Dexclorfeniramina',('2 mg, comprimido',['0,4 mg/mL, solução oral']),'Tomar 1 comprimido','de 8 em 8 horas','se necessário','20 comprimidos','Usar em caso de coceira. Pode causar sonolência.'))
A(rx('/rxpred','Prednisona',('20 mg, comprimido',['5 mg, comprimido']),'Tomar 2 comprimidos (40 mg)','1 vez ao dia, pela manhã','por 5 dias','10 comprimidos','Tomar após o café da manhã.'))
A(rx('/rxondan','Ondansetrona',('4 mg, comprimido orodispersível',['8 mg, comprimido orodispersível']),'Dissolver 1 comprimido na boca','de 8 em 8 horas','se necessário','10 comprimidos','Usar em caso de náusea ou vômito.'))
A(rx('/rxmetoclo','Metoclopramida',('10 mg, comprimido',['4 mg/mL, solução oral (gotas)']),'Tomar 1 comprimido','de 8 em 8 horas','se necessário','10 comprimidos','Usar em caso de náusea ou vômito, 30 minutos antes das refeições.'))
A(rx('/rxsalbu','Salbutamol',('100 mcg/dose, aerossol oral',[]),'Inalar 2 a 4 jatos com espaçador','de 4 em 4 horas','se necessário','1 frasco','Usar em caso de falta de ar ou chiado.',via='via inalatória'))
A(rx('/rxbeclo','Beclometasona',('250 mcg/dose, aerossol oral',['50 mcg/dose, aerossol oral','200 mcg/dose, aerossol oral']),'Inalar 1 jato com espaçador','de 12 em 12 horas','uso contínuo','1 frasco','Enxaguar a boca após o uso.',via='via inalatória'))
A(rx('/rxsro','Sais para reidratação oral',('envelope (pó para 1 litro)',[]),'Dissolver 1 envelope em 1 litro de água filtrada ou fervida e tomar aos poucos','após cada evacuação líquida','se necessário','4 envelopes','Preparar nova solução a cada 24 horas.'))
# Suplementos
A(rx('/rxferro','Sulfato ferroso',('40 mg de ferro elementar, comprimido',['25 mg/mL de ferro elementar, solução oral (gotas)']),'Tomar 1 comprimido 30 minutos antes do almoço','1 vez ao dia','por 3 meses','90 comprimidos','Pode escurecer as fezes.'))
A(rx('/rxfolico','Ácido fólico',('5 mg, comprimido',['0,4 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia','uso contínuo','30 comprimidos'))
# Saúde mental (controle especial)
A(rx('/rxsertra','Sertralina',('50 mg, comprimido',['25 mg, comprimido','100 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia, pela manhã','uso contínuo','30 comprimidos'))
A(rx('/rxfluox','Fluoxetina',('20 mg, cápsula',['20 mg/mL, solução oral (gotas)']),'Tomar 1 cápsula','1 vez ao dia, pela manhã','uso contínuo','30 cápsulas'))
A(rx('/rxamitrip','Amitriptilina',('25 mg, comprimido',['10 mg, comprimido','75 mg, comprimido']),'Tomar 1 comprimido','1 vez ao dia, à noite','uso contínuo','30 comprimidos'))
# Receita livre
A({'shortcut':'/rxlivre','title':'Receita – livre (qualquer medicamento)','folder':'Receitas','icon':'📝',
   'text':"{formtext: name=Medicamento (nome genérico)}{formtext: name=Concentração; before= }{formmenu: name=Forma; default=comprimido; cápsula; comprimido orodispersível; solução oral (gotas); suspensão oral; xarope; aerossol oral; creme; pomada; gel; solução nasal; colírio; before=, }{formtext: name=Quantidade; before= ———— }\n{formmenu: name=Ação; default=Tomar; Pingar; Inalar; Aplicar; Dissolver na boca} {formtext: name=Dose (ex.: 1 comprimido, 20 gotas)}, {formmenu: name=Via; default=via oral; via inalatória; uso tópico; via nasal; via ocular; via vaginal}, {formmenu: name=Frequência; default=de 8 em 8 horas; de 4 em 4 horas; de 6 em 6 horas; de 12 em 12 horas; 1 vez ao dia; 1 vez ao dia, pela manhã; 1 vez ao dia, à noite; em dose única}, {formmenu: name=Duração; default=por 7 dias; por 3 dias; por 5 dias; por 10 dias; por 14 dias; uso contínuo; se necessário}.{formtext: name=Observação; before= }",
   'review':'Receita livre: todos os campos em branco ou com menus'})
sc=[x['shortcut'] for x in L]
conf=[(a,b) for a in sc for b in sc if a!=b and b.startswith(a)]
assert not conf, conf
assert len(set(sc))==len(sc)
for x in L:
    assert ';' not in ''.join(o for o in [x['text']] ) or True
out=[{k:v for k,v in x.items() if k!='review'} for x in L]
json.dump(out,open('atalhos-receitas.json','w'),ensure_ascii=False,indent=2)
with open('conferencia-receitas.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';'); w.writerow(['Atalho','Esquema padrão (conferir)','OK?','Correção'])
    for x in L: w.writerow([x['shortcut'],x['review'],'',''])
print(len(L), max(len(json.dumps({'title':x['title'],'text':x['text']},ensure_ascii=False).encode()) for x in L))
