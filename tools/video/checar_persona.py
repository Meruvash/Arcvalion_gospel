"""Afasta o vídeo da regra do YouTube sobre "personas de IA dando conselho jurídico ou interpretando leis".
Regras: docs/video/FORMATO_CASO_HISTORICO.md
Uso: python3 tools/video/checar_persona.py roteiro.json
{"falas": [{"quem": "narrador", "fala": "...", "fonte": "link ou nome da fonte"}], "voz": "gravada" | "clonada", "assinatura": "nome real e função na descrição"}
Com "ficcao": true, o Dr. pode agir e falar, mas não aconselhar nem explicar lei, e a fonte por fala é dispensada.
Não garante a decisão do YouTube: aponta as frases que parecem conselho ou explicação da lei."""
import json, re, sys

CONSELHO = [r"\bvoc[êe]s? (pode|podem|deve|devem|precisa|precisam|tem que|têm que|tem direito|têm direito)\b", r"\b(seu|sua|seus|suas) (direito|contrato|escritura|matr[íi]cula|d[íi]vida|terra|fazenda)s?\b",
            r"\b(procure|consulte|entre com|exija|n[ãa]o assine|deposite|registre|fale com)\b", r"\b(prazo|dias|anos) para voc[êe]\b"]
LEI = [r"\b(a|pela|nossa) lei (diz|manda|permite|pro[íi]be|garante|exige|considera)\b", r"\bpela lei\b", r"\bart(igo|\.)?\s*\d", r"\bc[óo]digo (civil|penal|florestal)\b", r"\b(significa|quer dizer) que\b", r"\b(o STJ|o STF|a jurisprud[êe]ncia) (entende|decidiu que)\b", r"\bquem (paga|mora|planta|ocupa|herda|compra) .{0,40}\b(tem direito|vira dono|perde)\b"]
ESPECIALISTA = re.compile(r"\b(dr|dra|doutor|doutora|advogad[oa]|juiz|ju[íi]za)\b", re.I)

ORDEM = r"^(cobr[ae]|guard[ae]|fa[çc]a|faz|pe[çc]a|pede|assin[ae]|registr[ae]|procur[ae]|nunca|n[ãa]o) "

def checar(r):
    e = []; fic = r.get("ficcao")
    for i, f in enumerate(r.get("falas", []), 1):
        t, q = f.get("fala", ""), f.get("quem", "")
        for nome, L in (("conselho a quem assiste", CONSELHO), ("explica a lei", LEI)):
            m = next((m for p in L if (m := re.search(p, t, re.I))), None)
            if m: e.append(f"fala {i}: {nome}: \"{m.group(0)}\"")
        if fic and ESPECIALISTA.search(q) and re.search(ORDEM, t.strip(), re.I): e.append(f"fala {i}: o especialista aconselha em cena: \"{t}\"")
        if not fic and ESPECIALISTA.search(q): e.append(f"fala {i}: personagem especialista falando: {q}")
        if not fic and not f.get("fonte") and not f.get("graca"): e.append(f"fala {i}: sem fonte")
    if fic: return e
    if r.get("voz") not in ("gravada", "clonada"): e.append("diga se a voz é gravada ou clonada")
    if not r.get("assinatura"): e.append("falta a assinatura da pessoa real na descrição")
    return e

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    r = json.load(open(sys.argv[1], encoding="utf-8")); e = checar(r); print("\n".join(e) or "OK: nenhuma fala parece conselho ou explicação da lei")
    if r.get("voz") == "clonada": print("aviso: voz clonada é o ponto mais fraco; gravada por ele elimina a dúvida")
    raise SystemExit(bool(e))
