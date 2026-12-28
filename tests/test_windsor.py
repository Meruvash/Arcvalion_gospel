import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools/video/canal"))
import windsor as w

P = dict(video_url="v", titulo="T", descricao="D", bytes=9, para_criancas=False, conteudo_ia=False, capa_url="c", aprovado_por_editor=True, aprovacao="pode postar")


class T(unittest.TestCase):
    def rodar(self, p, falha=None):
        feitas = []
        def agir(a, x):
            feitas.append((a, x))
            if a == falha: raise RuntimeError(a)
            return 'data: {"video_id": "abcdefghijk"}'
        try: w.publicar(p, agir, w.CANAL)
        except RuntimeError: pass
        return feitas

    def test_so_abre_depois_da_capa(self):
        f = self.rodar(P)
        self.assertEqual([a for a, _ in f], ["upload_video", "update_video_thumbnail", "update_video_details"])
        self.assertEqual((f[0][1]["privacy_status"], f[2][1]["privacy_status"]), ("private", "public"))
        self.assertEqual(len(self.rodar(P, "update_video_thumbnail")), 2)

    def test_agenda_e_teste(self):
        self.assertEqual(self.rodar({**P, "quando": "Q"})[2][1]["publish_at"], "Q")
        self.assertEqual(len(self.rodar({**P, "privacidade": "private", "aprovado_por_editor": False})), 2)

    def test_travas(self):
        for d in ({"aprovacao": ""}, {"aprovado_por_editor": False}, {"capa_url": ""}, {"bytes": 200_000_000}):
            with self.assertRaises(SystemExit): self.rodar({**P, **d})
        with self.assertRaises(SystemExit): w.publicar(P, None, "OUTRO")

    def test_queda(self):
        self.assertEqual(w.quedas([1.0] * 40 + [.6] * 60, 100, 1)[0][2], 40)
        self.assertEqual(w.segundos("0:01:16"), 76)


if __name__ == "__main__": unittest.main()
