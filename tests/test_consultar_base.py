import importlib.util, unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("consultar_base", RAIZ / "tools/video/consultar_base.py")
cb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cb)
LISTA = {"R1": "tema", "R2": "abertura"}


def roteiro():
    return {"falas": [{"fala": "A cerca cai.", "imagem": "A vaca foge", "origem": "Z01"}],
            "consulta": {"R1": {"prova": "a cerca  cai"}, "R2": {"prova": "A vaca foge"}}}


class Consulta(unittest.TestCase):
    def test_le_as_12_regras_da_base(self):
        self.assertEqual(list(cb.regras()), [f"R{i}" for i in range(1, 13)])

    def test_aprova(self):
        self.assertEqual(cb.conferir(roteiro(), LISTA), ([], []))

    def test_reprova_regra_sem_resposta(self):
        r = roteiro(); del r["consulta"]["R2"]
        self.assertTrue(cb.conferir(r, LISTA)[0])

    def test_reprova_prova_inventada(self):
        r = roteiro(); r["consulta"]["R1"]["prova"] = "O juiz chora"
        self.assertTrue(cb.conferir(r, LISTA)[0])

    def test_reprova_fala_sem_origem(self):
        r = roteiro(); r["falas"][0]["origem"] = ""
        self.assertTrue(cb.conferir(r, LISTA)[0])

    def test_em_parte_avisa_sem_reprovar(self):
        r = roteiro(); r["consulta"]["R1"]["em_parte"] = "fraco"
        erros, avisos = cb.conferir(r, LISTA)
        self.assertEqual((erros, len(avisos)), ([], 1))


if __name__ == "__main__":
    unittest.main()
