import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools" / "video"))
from conferir_piso import texto

def r(*f, fim=6): return {"fim": fim, "falas": [{"t": i, "fala": x, "tipo": t, "cor": c} for i, (x, t, c) in enumerate(f)]}
BOM = [("Ele compra todas as pás da cidade.", "acontece", "azul"), ("A cidade ri.", "acontece", "rosa"), ("Ele sorri.", "acontece", "verde"), ("O ouro cai na mão dele.", "acontece", "ouro")]

class T(unittest.TestCase):
    def test_historia_passa(self): self.assertTrue(all(k for _, k, _ in texto(r(*BOM, fim=7))))
    def test_aula_reprova(self):
        o = texto(r(("Você sabia que o contrato pode ser anulado?", "pergunta", "azul"), ("Quem compra sem registro perde.", "explica", "azul")))
        self.assertGreaterEqual(sum(not k for _, k, _ in o), 5)
    def test_exige_tipo(self):
        with self.assertRaises(ValueError): texto({"fim": 5, "falas": [{"t": 0, "fala": "Oi."}]})

if __name__ == "__main__": unittest.main()
