#!/usr/bin/env python3
"""Crivo da vergonha (editor, 30/12/2026: "Quando tu vê que tá idiota, tu muda o roteiro e a animação").
  1) python3 tools/video/crivo_vergonha.py pedido roteiro.json             texto igual para dois leitores que não escreveram
  2) python3 tools/video/crivo_vergonha.py veredito roteiro.json a.json b.json [--gravar]
REPROVA com um "não", de qualquer leitor, em V1, V2 ou V6, ou com "não" em mais de 4 perguntas. Reprovou, reescreve ou troca a ideia; não desenha.
O resto dos "não" é furo a consertar antes de mostrar, e vai na mensagem ao editor. Calibrado em só dois vídeos já julgados por ele (30/12/2026):
a vaca, reprovada, levou "não" em 6, com V1 e V6; o caseiro, validado, em 4, sem V1, V2 nem V6. Passar não quer dizer bom: quem aprova é ele.
Com --gravar, o resultado fica no roteiro, preso ao texto das falas: mudou uma fala, o crivo caduca."""
import hashlib, json, re, sys
from pathlib import Path

FATAIS, LIMITE = {"V1", "V2", "V6"}, 4
PERGUNTAS = {
    "V1": "Um produtor rural experiente e esperto poderia mesmo passar por esse problema ou cair nesse golpe?",
    "V2": "O que está em jogo é sério (terra, dinheiro que quebra a família, liberdade), e não uma brincadeira?",
    "V3": "A saída depende de algo que só o advogado percebeu? Se um vizinho qualquer resolveria igual, responda 0.",
    "V4": "Todos do nosso lado agem como adultos inteligentes em todas as cenas?",
    "V5": "O plano e a prova convenceriam um adulto desconfiado, sem depender de coincidência nem de mágica?",
    "V6": "A graça nasce da situação? Se depende de careta, bicho fofo, voz boba ou bobagem infantil, responda 0.",
    "V7": "Um advogado sério postaria isso com o próprio nome, diante de juízes, colegas e clientes, sem vergonha?",
}


def norm(s):
    return re.sub(r"\s+", " ", str(s or "")).strip().lower()


def falas(r):
    return [f for f in r.get("falas", []) if norm(f.get("fala"))]


def marca(r):
    return hashlib.sha256("\n".join(norm(f["fala"]) for f in falas(r)).encode()).hexdigest()[:16]


def pedido(r):
    texto = "\n".join(f"({f.get('imagem', '')}) {f.get('quem', '')}: {f['fala']}" for f in falas(r))
    lista = "\n".join(f"- {c}: {p}" for c, p in PERGUNTAS.items())
    return f"""Você é um advogado brasileiro de 50 anos, respeitado no agronegócio, exigente e sem paciência para bobagem. Um assistente quer postar este vídeo com o SEU nome. Não abra arquivo nenhum e não ajude o texto a passar.
Responda 1 (sim) ou 0 (não) a cada pergunta. Na dúvida, 0. Toda resposta leva o motivo em uma frase curta.
{lista}
Em "pior", copie igual a fala mais vergonhosa. Em "conserto", diga em uma frase se dá para consertar ou se a ideia deve ser jogada fora.
Devolva só este JSON: {{"pior": "...", "conserto": "...", "notas": {{"V1": [1, "motivo"], ...}}}}

TEXTO
{texto}"""


def conferir(a, r):
    e = [f"{c} sem resposta" for c in PERGUNTAS if not (isinstance(a.get("notas", {}).get(c), list) and len(a["notas"][c]) == 2 and a["notas"][c][0] in (0, 1) and norm(a["notas"][c][1]))]
    if not norm(a.get("pior")) or norm(a["pior"]).strip('."') not in norm(" ".join(f["fala"] for f in falas(r))):
        e.append('"pior" não está no texto')
    return e


def veredito(leitores):
    nao = [(c, a["notas"][c][1]) for a in leitores for c in PERGUNTAS if a["notas"][c][0] == 0]
    c = {x for x, _ in nao}
    return not (c & FATAIS) and len(c) <= LIMITE, nao


def valido(r):
    """O roteiro passou, com dois leitores, e nenhuma fala mudou depois?"""
    v = r.get("crivo_vergonha", {})
    return v.get("aprovado") is True and v.get("leitores", 0) >= 2 and v.get("texto") == marca(r)


def main(a):
    if len(a) < 2 or a[0] not in ("pedido", "veredito"):
        sys.exit(__doc__)
    p = Path(a[1]); r = json.loads(p.read_text(encoding="utf-8"))
    if not falas(r):
        sys.exit("roteiro sem falas")
    if a[0] == "pedido":
        print(pedido(r)); return 0
    L = [json.loads(Path(x).read_text(encoding="utf-8")) for x in a[2:] if x != "--gravar"]
    if len(L) < 2:
        sys.exit("são dois leitores")
    erros = [e for x in L for e in conferir(x, r)]
    if erros:
        print("LEITURA ANULADA:", "; ".join(erros)); return 2
    ok, nao = veredito(L)
    print("PASSOU, com os furos abaixo a consertar" if ok and nao else "PASSOU" if ok else "REPROVA: reescrever ou trocar a ideia. Não desenhar.")
    for c, m in nao:
        print(f"  {c}: {PERGUNTAS[c]}\n      {m}")
    for x in L:
        print("  pior fala:", x["pior"], "|", x.get("conserto"))
    if "--gravar" in a:
        r["crivo_vergonha"] = dict(aprovado=ok, leitores=len(L), texto=marca(r), motivos=[f"{c}: {m}" for c, m in nao])
        p.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
