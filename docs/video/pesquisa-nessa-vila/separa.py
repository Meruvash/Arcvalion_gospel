# Previsões escritas ANTES: P1 dinheiro/casa/terra/comida rende mais; P2 regra curta (até 8 palavras) rende mais; P3 perda ou castigo rende mais; P4 regra de comportamento ("quem...", "cada vez que...") rende MENOS que regra do mundo. Corte: 1,25% (quatro testes).
import json,re,random,statistics as st
from an import RX2
from can import canais
K=json.load(open('canais.json'));T={x['k']:x for x in json.load(open('tarefas.json'))}
def limpa(t): return re.sub(r'\s+',' ',re.sub(r'[^\w\s,]',' ',re.sub(r'#\S+','',t))).strip().lower()
P={'P1 dinheiro/casa/terra/comida':r'dinheiro|ouro|rico|pobre|moeda|pix|sal[aá]rio|paga|aluguel|d[ií]vida|deve\b|casa|terra|ch[aã]o|lama|terreno|comida|p[aã]o|comer|fome|pre[cç]o|compra|vend|imposto|boleto|real\b|reais',
 'P3 perda ou castigo':r'perde|some|sumi|morre|preso|pris[aã]o|expuls|castig|encolh|esquec|apag|quebr|paga|nunca|proibid|mata|vira pedra|cai\b|explod|pun',
 'P4 comportamento':r'\bquem\b|cada vez|toda vez|cada mentira|se voc[eê]|quando voc[eê]'}
D=[];tot=0
for k,c in K.items():
    L=[(limpa(x['t']),x['n']) for x in c['L'] if x['n'] is not None and RX2.search(x['t'] or '')]
    if len(L)<4: continue
    tot+=len(L);v=[n for _,n in L];o=sorted(v)
    D.append([(t,(sum(a<n for a in v)+.5*sum(a==n for a in v)-.5)/(len(v)-1) if len(v)>1 else .5,n) for t,n in L])
print(len(D),'canais',tot,'videos')
def teste(nome,f):
    d=[]; A=[];B=[]
    for L in D:
        a=[p for t,p,n in L if f(t)];b=[p for t,p,n in L if not f(t)]
        A+=[n for t,p,n in L if f(t)];B+=[n for t,p,n in L if not f(t)]
        if a and b: d.append((st.mean(a)-st.mean(b))*(len(a)*len(b)/(len(a)+len(b)))**.5)
    m=sum(d);random.seed(1);p=sum(abs(sum(x*random.choice((1,-1)) for x in d))>=abs(m) for _ in range(5000))/5000
    print(f"{nome}: {len(d)} canais; efeito {m/len(d):+.3f}; acaso {p:.3f}; medianas {st.median(A):.0f} ({len(A)}) x {st.median(B):.0f} ({len(B)}); 10mil+ {sum(n>=1e4 for n in A)/len(A):.0%} x {sum(n>=1e4 for n in B)/len(B):.0%}")
teste('P1 dinheiro/casa/terra/comida',lambda t:re.search(P['P1 dinheiro/casa/terra/comida'],re.sub(RX2,'',t)) is not None)
teste('P2 curta',lambda t:len(t.split())<=8)
teste('P3 perda ou castigo',lambda t:re.search(P['P3 perda ou castigo'],t) is not None)
teste('P4 comportamento',lambda t:re.search(P['P4 comportamento'],t) is not None)
# só descrição, sem previsão
teste('(olhado depois) terra/chão/casa/terreno',lambda t:re.search(r'terra\b|ch[aã]o|terreno|casa\b|casas\b',re.sub(RX2,'',t)) is not None)
X=sorted((n,t) for L in D for t,p,n in L if re.search(r'\bterras?\b|terreno|ch[aã]o|fazenda|ro[cç]a|planta',t))
print(len(X),'com terra/roça; mediana',st.median(n for n,_ in X) if X else '');[print(n,t[:90]) for n,t in X[::-1][:14]]
