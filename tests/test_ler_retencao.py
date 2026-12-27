import importlib.util, shutil, subprocess, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def modulo(nome):
    spec = importlib.util.spec_from_file_location(nome, RAIZ / f"tools/video/canal/{nome}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


lr = modulo("ler_retencao")
# 100 s: perde 0,2 ponto por segundo até os 50 s e 1 ponto por segundo depois
CURVA = [1 - .002 * k if k <= 50 else .9 - .01 * (k - 50) for k in range(1, 101)]


class Retencao(unittest.TestCase):
    def test_queda_depois_da_resposta(self):
        antes, depois = lr.teste({"ficou": CURVA, "seg": 100.0}, 50)
        self.assertAlmostEqual(antes, .02)
        self.assertAlmostEqual(depois, .10)

    def test_janela_que_nao_cabe(self):
        self.assertIsNone(lr.teste({"ficou": [1.0] * 100, "seg": 60.0}, 55))
        self.assertIsNone(lr.teste({"ficou": [], "seg": 60.0}, 30))

    def test_acha_o_segundo_e_a_frase(self):
        c = [1.0] * 40 + [.6] * 60  # todo mundo sai entre 40 e 41 s
        srt = "1\n00:00:00,000 --> 00:00:05,000\nabre\n\n2\n00:00:39,000 --> 00:00:42,000\na lei diz\n"
        v = dict(titulo="T", publicado="2026-12-01", segundos=100, resumo={"colunas": ["views", "engagedViews"], "linhas": [[10, 5]]},
                 curva={"colunas": ["elapsedVideoTimeRatio", "audienceWatchRatio"], "linhas": [[k / 100, x] for k, x in enumerate(c, 1)]}, legenda=srt)
        r = lr.relatorio({"videos": {"A": v, "B": {**v, "curva": {"erro": "x"}, "legenda": {"erro": "y"}}}})
        self.assertIn('40.0 pontos | "a lei diz"', r)
        self.assertIn('"abre"', r)
        self.assertIn("sem curva: x", r)

    @unittest.skipUnless(shutil.which("node"), "sem node")
    def test_programa_do_canal(self):
        r = subprocess.run(["node", str(RAIZ / "tests/canal_youtube_simulado.js")], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
