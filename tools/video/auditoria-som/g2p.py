"""g2p.py: da escrita ao som, em português do Brasil, no alfabeto do modelo de fonemas da UFJF. E/O maiúsculos = aberta ou fechada, tanto faz."""
import re,os
AQUI=os.environ.get("SOM_MODELOS",os.path.join(os.path.dirname(os.path.abspath(__file__)),"modelos")); D={}
def _dic():
    if not D:
        for l in open(os.path.join(AQUI,"ptbr.txt"),encoding="utf8"):
            w,p=l.rstrip("\n").split("\t"); D[w]=p.split(",")[0]
    return D
# palavra cujo dicionário erra ou que tem dois sons: vogal forte certa NO SENTIDO USADO (seca = falta de chuva)
FORTE={"recebe":"ɛ","dele":"e","parcela":"ɛ","bigode":"ɔ","esse":"e","papel":"ɛ","doutor":"o","farol":"ɔ","pros":"o","nos":"u","seca":"e","colhe":"ɔ","pode":"ɔ","controle":"o","chefe":"ɛ","hoje":"o","todo":"o","toma":"o","voto":"ɔ","quebrada":"ɛ","ler":"e","resolveu":"ɔ","acorda":"ɔ","perda":"e","sexta":"e","novo":"o","nova":"ɔ","novos":"ɔ","foto":"ɔ","bônus":"o","socorro":"o","agora":"ɔ","prova":"ɔ","mostra":"ɔ","consegue":"ɛ","pede":"ɛ","dono":"o","roça":"ɔ","terra":"ɛ","cerca":"e","gosto":"o","acordo":"o","jogo":"o","olho":"o","força":"o","posse":"ɔ","porco":"o","corpo":"o","leva":"ɛ","ele":"e","ela":"ɛ","eles":"e","elas":"ɛ","qualquer":"ɛ","certo":"ɛ","erro":"e","neta":"ɛ","velho":"ɛ","negócio":"ɔ","senhor":"o","mora":"ɔ","hora":"ɔ","porta":"ɔ","porteira":"","governo":"e","verde":"e","medo":"e","cedo":"e","peso":"e","preço":"e","começo":"e","inteiro":"","boi":"o","dois":"o","poço":"o","soja":"ɔ","gerente":"ẽ","leve":"ɛ","serve":"ɛ","deve":"ɛ","quer":"ɛ","é":"ɛ","ué":"ɛ","sede":"ɛ"}
FIXO={"microfone":"mikrofõni","mesmo":"mˈezmu","mesma":"mˈezma","pros":"prus","nos":"nus","diesel":"dʒˈizew","seca":"sˈeka","ué":"uˈɛ","muito":"muj̃tu","muita":"muj̃ta","stj":"ɛsitɛʒɔta","o":"u","a":"a","os":"us","as":"as","e":"i","do":"du","da":"da","no":"nu","na":"na","que":"ki","se":"si","de":"dʒi","me":"mi","te":"tʃi","lhe":"ʎi","um":"ũ","uma":"ũma","dr":"dowtoχ","mais":"majs","mas":"mas","pra":"pra","pro":"pru","não":"nãw̃","tem":"tẽj̃","quem":"kẽj̃","sem":"sẽj̃","bem":"bẽj̃","sim":"sĩ","tá":"ta","vez":"ves","por":"poχ","ué":"uɛ","há":"a","exemplo":"ezẽplu","próximo":"prɔsimu","sexta":"sesta","banco":"bãku"}
AC="áéíóúâêôãõà"; V="aeiou"+AC
def silaba_forte(w):
    """índice (na escrita) da vogal forte"""
    for i,c in enumerate(w):
        if c in "áéíóúâêô": return i
    vs=[i for i,c in enumerate(w) if c in V and not(c=="u" and i and w[i-1] in "qg" and i+1<len(w) and w[i+1] in "eiéêí")]
    if not vs: return -1
    for i in vs:
        if w[i] in "ãõ": return i
    g=[]                                             # junta ditongos
    for i in vs:
        if g and i==g[-1][-1]+1 and w[i] in "iu" and w[g[-1][-1]] not in "iu": g[-1].append(i)
        else: g.append([i])
    if re.search(r"([aeo]s?|em|ens|am)$",w) and len(g)>1: return g[-2][0]
    return g[-1][0]
def pal(w):
    w=re.sub(r"[^\wáéíóúâêôãõàç]","",w.lower())
    if w in FIXO: return FIXO[w]
    f=silaba_forte(w); o=[]; i=0; n=len(w)
    ab=FORTE.get(w)
    if ab is None:
        d=_dic().get(w,""); m=re.search(r"ˈ[^.aeiouɛɔãẽĩõũ]*(?:[jw])?([aeiouɛɔãẽĩõũ])",d); ab=m[1] if m and m[1] in "eɛoɔ" else ""
    while i<n:
        c=w[i]; p=w[i-1] if i else ""; q=w[i+1] if i+1<n else ""; r=w[i+2] if i+2<n else ""; fim=i==n-1 or (i==n-2 and w[-1]=="s")
        two=c+q
        if two in("lh","nh","ch"): o.append({"lh":"ʎ","nh":"ɲ","ch":"ʃ"}[two]); i+=2; continue
        if two in("rr","ss"): o.append("χ" if c=="r" else "s"); i+=2; continue
        if two in("sc","xc") and r in "eiéêí": o.append("s"); i+=2; continue
        if c in "qg" and q=="u" and r and r in "eiéêí": o.append("k" if c=="q" else "ɡ"); i+=2; continue
        if c in "qg" and q=="u" and r and r in "aoáâãó": o+=["k" if c=="q" else "ɡ","w"]; i+=2; continue
        if c=="ã" and q=="o": o+=["ã","w̃"]; i+=2; continue
        if c=="ã" and q=="e": o+=["ã","j̃"]; i+=2; continue
        if c=="õ" and q=="e": o+=["õ","j̃"]; i+=2; continue
        if c in V:
            b={"á":"a","à":"a","â":"a","ã":"ã","é":"ɛ","ê":"e","í":"i","ó":"ɔ","ô":"o","õ":"õ","ú":"u"}.get(c,c)
            nas=q in "mn" and q and (i+2>=n or r not in V+"h")
            if nas:
                b={"a":"ã","e":"ẽ","ɛ":"ẽ","i":"ĩ","o":"õ","ɔ":"õ","u":"ũ"}[b]; o.append(("ˈ" if i==f else "")+b)
                if i+2>=n and b=="ẽ": o.append("j̃")
                if i+2>=n and b=="ã": o.append("w̃")
                i+=2; continue
            if c in "eo":
                if i==f: b=ab if ab in("e","ɛ","o","ɔ") and (ab in "eɛ")==(c=="e") else ("e" if q in "iu" and c=="e" else "o" if q in "iu" else {"e":"E","o":"O"}[c])
                elif fim: b={"e":"i","o":"u"}[c]
                else: b=c
            if c in "iu" and p and p in "aeoáéêóô" and i!=f and not nas: b={"i":"j","u":"w"}[c]
            o.append(("ˈ" if i==f else "")+b)
        elif c=="h": pass
        elif c=="c": o.append("s" if q and q in "eiéêí" else "k")
        elif c=="ç": o.append("s")
        elif c=="g": o.append("ʒ" if q and q in "eiéêí" else "ɡ")
        elif c=="j": o.append("ʒ")
        elif c=="x": o.append("z" if p=="e" and q and q in V and i==1 else "ʃ" if q and q in V else "s")
        elif c=="s": o.append("z" if p and p in V and q and q in V else "s")
        elif c=="z": o.append("s" if i==n-1 else "z")
        elif c=="r": o.append("χ" if i==0 or i==n-1 or (q not in V) or p in "nls" else "r")
        elif c=="l": o.append("w" if i==n-1 or q not in V else "l")
        elif c=="q": o.append("k")
        elif c in "mn": o.append(c)
        else: o.append(c)
        i+=1
    s=[]
    for k,x in enumerate(o):
        if x in "td" and k+1<len(o) and o[k+1].strip("ˈ") in("i","ĩ","j"): x={"t":"tʃ","d":"dʒ"}[x]
        s.append(x)
    return "".join(s)
