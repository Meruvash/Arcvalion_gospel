import pathlib, sys, unittest
from datetime import datetime, timezone
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools" / "video" / "canal"))
from checar_publicacao import checar
AG = datetime(2026, 12, 26, tzinfo=timezone.utc)
BOM = dict(titulo="Ele cobrou um real pela terra de um milhão", descricao="História inventada. Por Wan Anderson Pelicioni. #roça", ficcao=True, para_criancas=False, conteudo_ia=False, video="v.mp4", capa="c.jpg", instagram="Todo mundo riu.", quando="2026-12-28T18:00:00-03:00", aprovado_por_editor=True)

class T(unittest.TestCase):
    def test_boa_passa(self): self.assertEqual(checar(BOM, AG), [])
    def test_sem_ok_do_editor_nao_passa(self): self.assertTrue(checar({**BOM, "aprovado_por_editor": False}, AG))
    def test_defeitos(self):
        for k, v in (("titulo", "E se você fosse surdo ?"), ("descricao", "História inventada. Pelicioni. Fale comigo. #a"), ("quando", "2026-12-28T18:00:00"), ("quando", "2026-12-01T18:00:00-03:00"), ("para_criancas", None), ("instagram", "")):
            self.assertTrue(checar({**BOM, k: v}, AG), k)

if __name__ == "__main__": unittest.main()
