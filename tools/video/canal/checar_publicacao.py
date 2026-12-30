"""Confere a ficha de publicação antes de publicar (docs/video/canal/ESTEIRA.md).
Uso: python3 tools/video/canal/checar_publicacao.py publicacao.json"""
import json, re, sys
from datetime import datetime, timedelta, timezone

OFERTA = r"(?i)\b(consulta gr[áa]tis|contrate|entre em contato|agende|fale (com|comigo)|chama? no (direct|zap|whats\w*)|garant\w+ (o|seu) (resultado|direito))\b"

from pathlib import Path

def crivo(p):
    """História só sai com o roteiro aprovado no crivo da vergonha, sem fala mudada depois (editor, 30/12/2026)."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1])); from crivo_vergonha import valido
    f = Path(__file__).resolve().parents[3] / str(p.get("roteiro") or "falta")
    return f.is_file() and valido(json.loads(f.read_text(encoding="utf-8")))

def checar(p, agora=None):
    e = []; t = p.get("titulo", ""); d = p.get("descricao", ""); h = re.findall(r"#\w+", d); agora = agora or datetime.now(timezone.utc)
    if not 10 <= len(t) <= 100: e.append(f"título com {len(t)} letras (10 a 100)")
    if re.search(r"\s[?!]|  ", t): e.append("título com espaço antes do sinal ou espaço duplo")
    if re.search(r"[<>]", t + d): e.append("o YouTube recusa < e >")
    if len(d) > 5000: e.append("descrição acima de 5.000 letras")
    if p.get("ficcao") and "inventada" not in d: e.append("falta dizer que a história é inventada")
    if p.get("ficcao") and not crivo(p): e.append("roteiro sem o crivo da vergonha aprovado (tools/video/crivo_vergonha.py)")
    if "Pelicioni" not in d: e.append("falta o nome do editor na descrição")
    if "__" in d + p.get("instagram", ""): e.append("ficou campo em branco (__)")
    if not 1 <= len(h) <= 3: e.append(f"{len(h)} hashtags na descrição (1 a 3)")
    if re.search(OFERTA, " ".join((t, d, p.get("instagram", "")))): e.append("parece oferta de serviço")
    if p.get("para_criancas") is not False: e.append("marcar para_criancas: false")
    if "conteudo_ia" not in p: e.append("dizer se leva aviso de conteúdo de IA")
    for c in ("video", "capa", "instagram"):
        if not p.get(c): e.append(f"falta {c}")
    if p.get("quando"): # sem data, sai assim que o YouTube processar
      try:
        q = datetime.fromisoformat(p["quando"])
        if q.utcoffset() is None: e.append("horário sem fuso (use -03:00)")
        elif q < agora + timedelta(minutes=15): e.append("horário já passou ou está perto demais")
      except ValueError: e.append("quando: data inválida")
    if p.get("aprovado_por_editor") is not True: e.append("falta o OK do editor")
    elif not p.get("aprovacao"): e.append("aprovacao: copiar a frase do editor e a data")
    return e

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    e = checar(json.load(open(sys.argv[1], encoding="utf-8"))); print("\n".join(e) or "OK: pode publicar"); raise SystemExit(bool(e))
