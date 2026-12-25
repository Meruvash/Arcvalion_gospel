import csv,random,re,json,collections as C
r=list(csv.DictReader(open('../saida/mercado.csv',encoding='utf-8-sig')))
random.seed(7)
o=[]
for c in ['É o TGB','Direito da Massa','Miriane Ferreira','Clessi Bulgarelli - Advogada','Eduardo Bitencourt','Seus Direitos','O Vô Avisou','Bloco B','Dunquetas']:
  L=[x for x in r if x['canal']==c and x['formato']=='curto' and x['visualizacoes']]
  if c not in('É o TGB',):L=random.sample(L,min(len(L),45 if c=='Direito da Massa' else 12 if c in('O Vô Avisou','Dunquetas','Bloco B') else 70))
  else: random.shuffle(L)
  print('##',c,len(L))
  for x in L: print(len(o),re.sub(r'#\S+|\s+',' ',x['titulo']).strip()[:95]);o.append(x)
json.dump(o,open('chave2.json','w'))
