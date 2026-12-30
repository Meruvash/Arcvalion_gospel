import pathlib, sys, unittest
from datetime import datetime, timezone
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools" / "video" / "canal"))
from checar_publicacao import checar
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools" / "video"))
import crivo_vergonha as cv, json, tempfile
_R = {"falas": [{"quem": "A", "fala": "Oi, dono."}]}; _R["crivo_vergonha"] = dict(aprovado=True, leitores=2, texto=cv.marca(_R))
_F = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False); json.dump(_R, _F); _F.close()
AG = datetime(2026, 12, 26, tzinfo=timezone.utc)
BOM = dict(roteiro=_F.name, titulo="Ele cobrou um real pela terra de um milhão", descricao="História inventada. Por Wan Anderson Pelicioni. #roça", ficcao=True, para_criancas=False, conteudo_ia=False, video="v.mp4", capa="c.jpg", instagram="Todo mundo riu.", quando="2026-12-28T18:00:00-03:00", aprovado_por_editor=True, aprovacao="pode postar, 26/12")

class T(unittest.TestCase):
    def test_boa_passa(self): self.assertEqual(checar(BOM, AG), [])
    def test_sem_ok_do_editor_nao_passa(self): self.assertTrue(checar({**BOM, "aprovado_por_editor": False}, AG))
    def test_sem_data_sai_logo(self): self.assertEqual(checar({**BOM, "quando": ""}, AG), [])
    def test_pedido(self):
        from pedido import montar
        p = montar({**BOM, "quando": ""}, "a" * 40, lambda u: 9)
        self.assertEqual((p["bytes"], p["aprovacao"]), (9, "pode postar, 26/12")); self.assertNotIn("privacidade", p)
        self.assertEqual(montar({**BOM, "aprovado_por_editor": False}, "a" * 40, lambda u: 9, teste=True)["privacidade"], "private")
        with self.assertRaises(SystemExit): montar({**BOM, "aprovado_por_editor": False}, "a" * 40, lambda u: 9)
    def test_crivo_da_vergonha(self):
        self.assertTrue(checar({**BOM, "roteiro": ""}, AG))
        self.assertFalse(cv.valido({**_R, "falas": [{"quem": "A", "fala": "Outra fala."}]}))   # mudou a fala, caducou
        n = lambda nao: {"notas": {c: [int(c not in nao), "x"] for c in cv.PERGUNTAS}}
        self.assertTrue(cv.veredito([n("V3 V4 V5 V7".split()), n([])])[0])        # o caseiro
        self.assertFalse(cv.veredito([n(["V1"]), n([])])[0]); self.assertFalse(cv.veredito([n([]), n(["V6"])])[0])
        self.assertFalse(cv.veredito([n("V3 V4".split()), n("V5 V7 V2".split())])[0])
    def test_defeitos(self):
        for k, v in (("titulo", "E se você fosse surdo ?"), ("descricao", "História inventada. Pelicioni. Fale comigo. #a"), ("quando", "2026-12-28T18:00:00"), ("quando", "2026-12-01T18:00:00-03:00"), ("para_criancas", None), ("instagram", ""), ("aprovacao", "")):
            self.assertTrue(checar({**BOM, k: v}, AG), k)

if __name__ == "__main__": unittest.main()
