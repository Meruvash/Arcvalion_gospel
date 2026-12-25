import csv,json,re,random,collections as C
r=list(csv.DictReader(open('../saida/mercado.csv',encoding='utf-8-sig')))
mine={v['id'] for x in json.load(open('../mercado/canais.json')).values() for v in x['L']}
esc={x['canal'] for x in r if x['id'] in mine and x['canal']}
print(len(esc),esc)
T=re.compile(r'fazend|s[ií]tio|ro[çc]a|terra\b|terreno|vizinh|muro|cerca\b|divisa|heran|herdeir|invent[aá]rio|usucap|escritura|produtor rural|cr[eé]dito rural|arrend|agr[aá]ri|direito|\blei\b|patr[aã]o|pe[aã]o|caseiro|d[ií]vida|leil[aã]o|posse|im[oó]vel|gado|\bvaca|testamento|causo|sitiante',re.I)
def idade(q):
  m=re.search(r'(\d+)\s*(min|h|dia|sem|m[eê]s|mes|ano)',q or '')
  return 0 if not m else int(m[1])*{'min':0,'h':0,'dia':1,'sem':7,'mês':30,'mes':30,'ano':365}[m[2]]
P=[x for x in r if x['formato']=='curto' and x['id'] not in mine and x['canal'] not in esc and x['visualizacoes'] and idade(x['publicado'])>=7 and T.search(x['titulo'])]
P={x['id']:x for x in P};P=sorted(P.values(),key=lambda x:x['id']);print(len(P),C.Counter(x['canal'] for x in P).most_common(8))
random.seed(2512);S=random.sample(P,300)
json.dump([x for x in S],open('chave.json','w'))
for i,x in enumerate(S):print(i,re.sub(r'\s+',' ',x['titulo'])[:120])
