import importlib.util, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("auditar_historia", RAIZ / "tools/video/auditar_historia.py")
ah = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ah)
P = {f"B{i}": "pergunta" for i in range(1, 9)}
FALAS = ["O patrão ri do velho.", "A água sobe."]
TEXTO_BASE = "Tristeza sem justiça fica entre as fracas."


def auditoria(zeros=()):
    n = {}
    for c in P:
        v = 0 if c in zeros else 1
        prova = (v == 0) if c in ah.INVERTIDAS else (v == 1)
        n[c] = [v, "a água  sobe." if prova else ""]
    return {"base": TEXTO_BASE, "defeito": "x", "notas": n}


class Auditar(unittest.TestCase):
    def conf(self, a):
        return ah.conferir(a, FALAS, P, TEXTO_BASE)

    def test_base_tem_oito_perguntas_e_corte(self):
        perguntas, corte = ah.ler_base()
        self.assertEqual(list(perguntas), [f"B{i}" for i in range(1, 9)])
        self.assertEqual(corte, 7)

    def test_valida(self):
        self.assertEqual(self.conf(auditoria(("B1", "B3"))), [])

    def test_anula_quem_nao_leu_a_base(self):
        a = auditoria(); a["base"] = "Li tudo e concordo com a base."
        self.assertTrue(self.conf(a))

    def test_anula_prova_inventada_e_resposta_faltando(self):
        a = auditoria(); a["notas"]["B1"][1] = "O juiz chora"; del a["notas"]["B2"]
        self.assertEqual(len(self.conf(a)), 2)

    def test_nao_invertido_exige_a_frase(self):
        a = auditoria(("B3",)); a["notas"]["B3"][1] = ""
        self.assertTrue(self.conf(a))

    def test_corte(self):
        v = lambda x, y: ah.veredito(auditoria(x), auditoria(y), P, 7)[:2]
        self.assertEqual(v(("B1",), ("B1",)), ("APROVA", 7))
        self.assertEqual(v(("B1",), ("B2",)), ("REPROVA", 6))  # divergência conta como não

    def test_pedido_manda_ler_a_base(self):
        t = ah.pedido("r.json", {"falas": [{"fala": f} for f in FALAS]}, P)
        self.assertIn("docs/video/BASE.md", t)
        self.assertIn(FALAS[1], t)


if __name__ == "__main__":
    unittest.main()
