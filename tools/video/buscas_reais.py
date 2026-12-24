"""O que o povo digita: sugestões do Google e do YouTube no Brasil para cada começo de frase (docs/video/SISTEMA_IDEIAS.md, passo 1).
Uso: python3 tools/video/buscas_reais.py "filho que cuidou do pai" "vizinho mudou a cerca" ...
Linha vazia = nenhuma sugestão. "falhou" = o serviço não respondeu: rode de novo, não conte como ausência de busca."""
import json, sys, urllib.parse as u, urllib.request as r

def busca(q, yt):
    url = "https://suggestqueries.google.com/complete/search?client=firefox&hl=pt-BR&gl=br&ie=utf8&oe=utf8" + ("&ds=yt" if yt else "") + "&q=" + u.quote(q)
    try: return " | ".join(json.loads(r.urlopen(url, timeout=15).read().decode("utf8", "replace"))[1][:8])
    except Exception as e: return "falhou: " + str(e)[:50]

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    for q in sys.argv[1:]: print(f"# {q}\n  Google:  {busca(q, 0)}\n  YouTube: {busca(q, 1)}")
