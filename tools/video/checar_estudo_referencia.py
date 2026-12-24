"""Trava do estudo de referência (docs/video/ESTUDO_DE_REFERENCIA.md).
Uso: python3 tools/video/checar_estudo_referencia.py <pasta com fichas/ e PADROES.md>"""
import pathlib, re, sys

def checar(pasta, minimo=10):
    p = pathlib.Path(pasta); erros = []; F = sorted((p / "fichas").glob("*.md"))
    if len(F) < minimo: erros.append(f"só {len(F)} fichas (mínimo {minimo})")
    for f in F:
        t = f.read_text(encoding="utf-8")
        for campo in ("assistido", "lido inteiro"):
            if not re.search(rf"^{campo}: sim\b", t, re.M): erros.append(f"{f.name}: falta '{campo}: sim'")
        s = re.search(r"^## Fala por fala\n(.*?)(?=^## |\Z)", t, re.M | re.S)
        n = len([l for l in (s.group(1) if s else "").splitlines() if l.startswith("|")]) - 2
        if n < 5: erros.append(f"{f.name}: {max(n, 0)} falas analisadas (mínimo 5)")
        s = re.search(r"^## O que a pessoa leva embora\n(.*?)(?=^## |\Z)", t, re.M | re.S)
        if not (s and s.group(1).strip()): erros.append(f"{f.name}: falta 'O que a pessoa leva embora'")
    m = p / "PADROES.md"
    if not m.exists(): return erros + ["falta PADROES.md"]
    nomes = {f.stem for f in F}; B = re.split(r"^## (?=Padrão)", m.read_text(encoding="utf-8"), flags=re.M)[1:]
    if not B: erros.append("PADROES.md: nenhum '## Padrão'")
    for b in B:
        c = {n for n in nomes if re.search(rf"\b{re.escape(n)}\b", b)}
        if len(c) < 3: erros.append(f"PADROES.md, '{b.splitlines()[0]}': cita {len(c)} fichas (mínimo 3)")
    return erros

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    e = checar(sys.argv[1]); print("\n".join(e) or "OK: estudo completo"); raise SystemExit(bool(e))
