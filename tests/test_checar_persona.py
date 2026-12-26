import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools" / "video"))
from checar_persona import checar

def r(fala, quem="narrador", **k): return {"falas": [{"quem": quem, "fala": fala, "fonte": "x"}], "voz": "gravada", "assinatura": "Fulano, advogado", **k}

class T(unittest.TestCase):
    def test_fato_passa(self):
        self.assertEqual(checar(r("Em 1957, seis mil colonos tomaram a cidade.")), [])
    def test_conselho_e_lei_reprovam(self):
        for t in ("Você tem direito de ficar com a terra.", "A lei diz que ele vira dono.", "Procure um advogado.", "O artigo 1.238 vale aqui."): self.assertTrue(checar(r(t)), t)
    def test_personagem_especialista_reprova(self):
        self.assertTrue(checar(r("Guarda o recibo.", "Dr. Pelicioni")))
    def test_exige_fonte_voz_e_assinatura(self):
        self.assertEqual(len(checar({"falas": [{"quem": "narrador", "fala": "Choveu."}]})), 3)
    def test_ficcao_deixa_agir_mas_nao_aconselhar(self):
        self.assertEqual(checar(r("Dono paga aluguel?", "Dr. Pelicioni", ficcao=True)), [])
        self.assertTrue(checar(r("Cobra um real. Mas nunca perde o recibo.", "Dr. Pelicioni", ficcao=True)))

if __name__ == "__main__": unittest.main()
