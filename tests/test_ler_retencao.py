import importlib.util, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ler_retencao", RAIZ / "tools/video/canal/ler_retencao.py")
lr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lr)


class Retencao(unittest.TestCase):
    def test_curva(self):
        self.assertEqual(lr.curva("c:1;0.5"), [1.0, 0.5])
        self.assertEqual(lr.curva(""), [])

    def test_queda_depois_da_resposta(self):
        # 100 s: perde 0,2 ponto por segundo até os 50 s e 1 ponto por segundo depois
        c = [1 - .002 * k if k <= 50 else .9 - .01 * (k - 50) for k in range(1, 101)]
        antes, depois = lr.teste({"ficou": c, "seg": 100.0}, 50)
        self.assertAlmostEqual(antes, .02)
        self.assertAlmostEqual(depois, .10)

    def test_janela_que_nao_cabe(self):
        self.assertIsNone(lr.teste({"ficou": [1.0] * 100, "seg": 60.0}, 55))
        self.assertIsNone(lr.teste({"ficou": [], "seg": 60.0}, 30))


if __name__ == "__main__":
    unittest.main()
