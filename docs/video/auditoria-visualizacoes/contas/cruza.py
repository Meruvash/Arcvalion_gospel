import json,random,math,statistics as st,re
from rot import *
S=json.load(open('chave.json'));K=json.load(open('chave2.json'))
random.seed(1)
v=lambda i:int(S[i]['visualizacoes'])
def d(n,L):print(f"{n:34} n={len(L):3} med={st.median(L):8.0f} geo={math.exp(st.mean(math.log(x+1) for x in L)):8.0f} >10k={sum(x>1e4 for x in L)/len(L):.0%} >100k={sum(x>1e5 for x in L)/len(L):.0%} >1M={sum(x>1e6 for x in L)}")
def p(a,b,N=10000):
  g=lambda x:[math.log(y+1) for y in x];x=g(a)+g(b);n=len(a)
  o=st.mean(x[:n])-st.mean(x[n:]);r=[]
  om=math.log(st.median(a)/st.median(b));c=cm=0
  for _ in range(N):
    random.shuffle(x);c+=abs(sum(x[:n])/n-sum(x[n:])/len(b))>=abs(o)-1e-12
    
  bs=sorted(math.exp(st.mean(random.choices(g(a),k=n))-st.mean(random.choices(g(b),k=len(b)))) for _ in range(2000))
  print(f"   razao geo {math.exp(o):.1f}x [{bs[50]:.1f};{bs[1949]:.1f}] razao med {math.exp(om):.1f} p={(c+1)/(N+1):.4f}")
O=[i for i in range(300) if i not in A and i not in B]
g=lambda L:[v(i) for i in L]
d('Briga',g(B));d('Aula',g(A));d('Outro',g(O));p(g(B),g(A));p(g(B),g(O));p(g(O),g(A))
NF=[i for i in B if i not in FIC]
d('Briga ficcao',g(FIC));d('Briga nao-ficcao',g(NF));p(g(NF),g(A));p(g(FIC),g(NF))
AN=[i for i in A if i not in AB]
d('Aula com briga no titulo',g(AB));d('Aula sem briga',g(AN));p(g(AB),g(AN))
tec=re.compile(r'produtor rural|d[ií]vida|arrend|cr[eé]dito|cpr|cnpj|agr[ií]col|fazenda',re.I)
At=[i for i in A if tec.search(S[i]['titulo'])];An=[i for i in A if i not in At]
d('Aula rural tecnica',g(At));d('Aula tema comum',g(An));p(g(An),g(At));p(g(B),g(An))
viz=re.compile('vizinh',re.I)
for nm,rx in(('vizinho',viz),('heranca',re.compile('heran|testament|inventar|irm',re.I))):
  b=[i for i in B if rx.search(S[i]['titulo'])];a=[i for i in A if rx.search(S[i]['titulo'])]
  print('MESMO TEMA',nm);d(' briga',g(b));d(' aula',g(a));p(g(b),g(a))
print('B top',sorted([(v(i),S[i]['titulo'][:60],S[i]['publicado']) for i in B])[::-1][:8]);print('A top',sorted([(v(i),S[i]['titulo'][:60]) for i in A])[::-1][:10])
C=json.load(open('../mercado/canais.json'))
print({k:(len(x['L']),list(x['L'][0])) for k,x in list(C.items())[:3]})
pos={};viz={}
for k,x in C.items():
  L=x['L']
  for j,y in enumerate(L):
    nb=[z['n'] for z in L[max(0,j-10):j]+L[j+1:j+11] if z.get('n')]
    if y.get('n') and nb: viz[y['id']]=y['n']/st.median(nb)
    pos[y['id']]=j
for k,(b,a) in W.items():
  print('CANAL',k);f=lambda L:[int(K[i]['visualizacoes']) for i in L]
  d(' briga',f(b));d(' aula',f(a));p(f(b),f(a))
  h=lambda L:[viz[K[i]['id']] for i in L if K[i]['id'] in viz]
  print('  indice vizinhos',round(st.median(h(b)),2),round(st.median(h(a)),2),'pos mediana',st.median(pos[K[i]['id']] for i in b),st.median(pos[K[i]['id']] for i in a))
  x=[math.log(q) for q in h(b)+h(a)];n=len(h(b));o=st.mean(x[:n])-st.mean(x[n:]);c=0
  for _ in range(5000):random.shuffle(x);c+=abs(st.mean(x[:n])-st.mean(x[n:]))>=abs(o)
  print('  razao indice',round(math.exp(o),2),'p',c/5000)
