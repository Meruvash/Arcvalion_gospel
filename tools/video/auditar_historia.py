#!/usr/bin/env python3
"""Auditoria de história com critério fixo (docs/video/BASE.md, seção 14B).
  1) python3 tools/video/auditar_historia.py pedido roteiro.json        -> texto a entregar, igual, a dois auditores
  2) python3 tools/video/auditar_historia.py veredito roteiro.json a.json b.json
As perguntas e a nota de corte são lidas da própria base."""
import json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2] / "docs/video/BASE.md"
INVERTIDAS = {"B3", "B6"}  # nestas, quem precisa de prova é o "não"


def ler_base(texto=None):
    texto = BASE.read_text(encoding="utf-8") if texto is None else texto
    perguntas = dict(re.findall(r"^\| (B\d+) \| ([^|]+?) \|", texto, re.M))
    corte = re.search(r"Nota de corte: (\d+) de (\d+)", texto)
    if not perguntas or not corte or int(corte[2]) != len(perguntas):
        raise ValueError("BASE.md: perguntas e nota de corte não batem")
    return perguntas, int(corte[1])


def norm(s):
    return re.sub(r"\s+", " ", str(s or "")).strip().lower()


def falas(roteiro):
    return [f["fala"] for f in roteiro.get("falas", []) if norm(f.get("fala"))]


def pedido(caminho, roteiro, perguntas):
    lista = "\n".join(f"- {c}: {p}" for c, p in perguntas.items())
    texto = "\n".join(falas(roteiro))
    return f"""Você é auditor. Não escreveu este roteiro e não deve ajudá-lo a passar.
1. Leia INTEIRO {BASE}. Sem isso a auditoria não vale.
2. Leia o texto abaixo uma vez, inteiro. Não abra {caminho} nem procure explicação de quem escreveu: o público também não terá.
3. Responda 1 (sim) ou 0 (não) a cada pergunta, contando no texto, sem opinião. "Nosso lado" é o produtor protegido e quem o ajuda. "Virada" é o momento em que quem estava por cima perde o controle. Na dúvida, 0.
{lista}
4. Todo 1 leva a frase do texto que prova, copiada igual. Em {", ".join(sorted(INVERTIDAS))} é o contrário: o 0 leva a frase que o causou.
5. Em "base", copie igual uma frase da BASE.md que este roteiro mais corre o risco de quebrar. Em "defeito", diga em uma frase o pior problema.
Devolva só este JSON: {{"base": "...", "defeito": "...", "notas": {{"B1": [1, "frase"], ...}}}}
Não diga se aprova: quem soma é a ferramenta.

TEXTO
{texto}"""


def conferir(auditoria, texto_falas, perguntas, texto_base):
    """Erros que anulam a auditoria: não leu a base, faltou resposta ou inventou prova."""
    erros, corpo = [], norm(" ".join(texto_falas))
    base = norm(auditoria.get("base"))
    if len(base) < 20 or base not in norm(texto_base):
        erros.append("não provou que leu a base")
    notas = auditoria.get("notas", {})
    for c in perguntas:
        n = notas.get(c)
        if not isinstance(n, list) or len(n) != 2 or n[0] not in (0, 1):
            erros.append(f"{c} sem resposta de 0 ou 1")
            continue
        precisa = (n[0] == 0) if c in INVERTIDAS else (n[0] == 1)
        if precisa and (not norm(n[1]) or norm(n[1]) not in corpo):
            erros.append(f"{c}: a frase de prova não está no texto")
    return erros


def veredito(a, b, perguntas, corte):
    """Só conta o sim que os dois deram. Divergência vale como não, e é mostrada."""
    na, nb = a["notas"], b["notas"]
    sim = [c for c in perguntas if na[c][0] == nb[c][0] == 1]
    diverge = [c for c in perguntas if na[c][0] != nb[c][0]]
    nao = [c for c in perguntas if na[c][0] == nb[c][0] == 0]
    return ("APROVA" if len(sim) >= corte else "REPROVA"), len(sim), nao, diverge


def main(args):
    if len(args) not in (2, 4) or args[0] != {2: "pedido", 4: "veredito"}[len(args)]:
        sys.exit(__doc__)
    perguntas, corte = ler_base()
    roteiro = json.loads(Path(args[1]).read_text(encoding="utf-8"))
    if not falas(roteiro):
        sys.exit("roteiro sem falas")
    if args[0] == "pedido":
        print(pedido(args[1], roteiro, perguntas))
        return 0
    auditorias = [json.loads(Path(p).read_text(encoding="utf-8")) for p in args[2:]]
    texto_base, anulada = BASE.read_text(encoding="utf-8"), False
    for p, au in zip(args[2:], auditorias):
        for e in conferir(au, falas(roteiro), perguntas, texto_base):
            anulada = True
            print(f"AUDITORIA ANULADA ({p}): {e}")
    if anulada:
        return 2
    v, n, nao, diverge = veredito(*auditorias, perguntas, corte)
    print(f"{v}: {n} de {len(perguntas)} (corte {corte})")
    for c in nao:
        print(f"  NÃO      {c}: {perguntas[c]}")
    for c in diverge:
        print(f"  DIVERGEM {c}: {perguntas[c]}")
    for au in auditorias:
        print("  defeito apontado:", au.get("defeito"))
    return 0 if v == "APROVA" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
