import json,random,math,re,statistics as st
from rot import *
random.seed(3)
S=json.load(open('chave.json'));v=lambda i:math.log(int(S[i]['visualizacoes'])+1)
def p(a,b):
  x=a+b;n=len(a);o=st.mean(a)-st.mean(b);c=0
  for _ in range(10000):random.shuffle(x);c+=abs(st.mean(x[:n])-st.mean(x[n:]))>=abs(o)
  return round(math.exp(o),2),c/10000
B2=[i for i in B if i!=273]
print('sem 29mi',p([v(i) for i in B2],[v(i) for i in A]))
tec=re.compile(r'produtor rural|d[ií]vida|arrend|cr[eé]dito|cpr|cnpj|agr[ií]col|fazenda',re.I)
An=[i for i in A if not tec.search(S[i]['titulo'])]
print('sem 29mi x aula comum',p([v(i) for i in B2],[v(i) for i in An]))
# mediana: permutacao
a=[v(i) for i in B];b=[v(i) for i in A];o=abs(st.median(a)-st.median(b));x=a+b;c=0
for _ in range(10000):random.shuffle(x);c+=abs(st.median(x[:32])-st.median(x[32:]))>=o
print('p mediana',c/10000)
for t in(1e4,1e5):
  f=[int(int(S[i]['visualizacoes'])>t) for i in B+A];o=sum(f[:32]);c=0
  for _ in range(10000):random.shuffle(f);c+=sum(f[:32])>=o
  print('p >',t,c/10000)
agro=[243,790,2139,1144,905,211,223,291,4,85,253,1272,616,1601,28,503];print('agro',st.median(agro))
for m in(1000,2000,3000,5000,8000):
  for s in(.5,.6):
    q=[st.median(10**random.gauss(math.log10(m),s) for _ in range(9)) for _ in range(5000)]
    print(m,s,'suc',sum(x>5000 for x in q)/5000,'frac',sum(x<2200 for x in q)/5000)
