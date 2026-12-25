"""Baixador em lote (tools/video/youtube_baixar): simula a falha de cada camada, sem internet, e prova que a próxima entra."""
import http.server
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

PASTA = Path(__file__).resolve().parent.parent / "tools/video/youtube_baixar"
_s = importlib.util.spec_from_file_location("lote", PASTA / "lote.py")
lote = importlib.util.module_from_spec(_s)
_s.loader.exec_module(lote)
FFMPEG = shutil.which("ffmpeg") and shutil.which("ffprobe")
ID = "aaaaaaaaaaa"
OP = types.SimpleNamespace(transcrever="nao", insistir=False, refazer=False)


def video_de_teste(arq, segundos=4):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=s=180x320:r=30:d={segundos}", "-f", "lavfi", "-i",
                    f"sine=d={segundos}", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", str(arq)], check=True)


class Classificacao(unittest.TestCase):
    def test_mensagens_reais(self):
        for texto, tipo in [
            ("ERROR: [youtube] x: Sign in to confirm you’re not a bot. Use --cookies", "robo"),
            ("ERROR: [youtube] x: Sign in to confirm your age. This video may be inappropriate", "restrito"),
            ("ERROR: [youtube] x: Private video. Sign in if you've been granted access", "restrito"),
            ("ERROR: [youtube] x: Join this channel to get access to members-only content", "restrito"),
            ("ERROR: This video is DRM protected", "restrito"),
            ("ERROR: unable to download video data: HTTP Error 403: Forbidden", "fluxo_403"),
            ("ERROR: Unable to download webpage: HTTP Error 429: Too Many Requests", "limite_429"),
            ("ERROR: The downloaded file is empty", "vazio"),
            ("ERROR: [youtube] x: Video unavailable", "indisponivel"),
            ("ERROR: The read operation timed out", "tempo_esgotado"),
            ("erro do Cobalt: error.api.auth.jwt.missing", "exige_verificacao"),
            ("instância do Cobalt fora do ar em x (ECONNREFUSED)", "rede"),
            ("servidor respondeu 404", "rede"),
            ("algo novo", "outro")]:
            self.assertEqual(lote.classifica(texto), tipo, texto)

    def test_ids_e_lista(self):
        for u in (ID, f"https://youtu.be/{ID}?si=x", f"https://www.youtube.com/shorts/{ID}", f"https://m.youtube.com/watch?a=1&v={ID}"):
            self.assertEqual(lote.id_de(u), ID)
        for u in ("https://youtube.com.golpe.com/watch?v=" + ID, "https://exemplo.com/" + ID, "curto", "--exec=rm"):
            self.assertIsNone(lote.id_de(u))
        videos, ruins = lote.le_lista(f"# lista\n{ID}  # nota\nhttps://youtu.be/{ID}\n\nlixo\nbbbbbbbbbbb | https://www.tiktok.com/@a/video/1\n")
        self.assertEqual([v["id"] for v in videos], [ID, "bbbbbbbbbbb"])
        self.assertEqual(videos[1]["outros"], ["https://www.tiktok.com/@a/video/1"])
        self.assertEqual(ruins, ["lixo"])

    def test_camadas_desligadas_ficam_desligadas(self):
        for proibida in lote.CONFIG["desligadas"]:
            with mock.patch.dict(lote.CONFIG, {"reserva": [proibida]}), self.assertRaises(SystemExit):
                lote.monta_camadas({"id": ID})
        conf = [l for l in (PASTA / "yt-dlp.conf").read_text().splitlines() if l.startswith("-")]
        for exigida in ("--no-cookies", "--no-cookies-from-browser", "--no-plugin-dirs", "--no-remote-components"):
            self.assertIn(exigida, conf)
        self.assertFalse([l for l in conf if l.startswith(("--cookies", "--proxy", "--username", "--exec"))])

    def test_legenda_sem_sobreposicao(self):
        t = lote.le_legenda({"events": [{"tStartMs": 0, "dDurationMs": 4000, "segs": [{"utf8": "um "}, {"utf8": "dois"}]}, {"tStartMs": 2000},
                                        {"tStartMs": 2500, "dDurationMs": 1000, "segs": [{"utf8": "três"}]}]})
        self.assertEqual(t, [{"ini": 0, "fim": 2.5, "texto": "um dois"}, {"ini": 2.5, "fim": 3.5, "texto": "três"}])


class Base(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        self.dir = Path(self.t.name)
        self.saida = self.dir / "saida"
        (self.saida / "registro").mkdir(parents=True)
        self.hora = 1000.0
        self.saude = lote.Saude(self.dir / "saude.json", lambda: self.hora)
        self.chamadas = []
        for alvo, valor in [("consulta_oembed", lambda v: (True, "Título de teste", "Canal")), ("avisa", lambda t: None),
                            ("metadados", lambda *a: {"upload_date": "20261225"})]:
            p = mock.patch.object(lote, alvo, valor)
            p.start()
            self.addCleanup(p.stop)

    def dorme(self, s):
        self.hora += s

    def camada(self, nome, efeito, terceiro=False):
        """efeito: tipo de falha (str) ou caminho do arquivo que ela entrega."""
        def f(video, pasta, limite):
            self.chamadas.append(nome)
            if isinstance(efeito, str):
                raise lote.Falha(efeito, efeito)
            shutil.copy(efeito, pasta / "video.mp4")
            return pasta / "video.mp4"
        return (nome, f, 10, terceiro)

    def processa(self, camadas, op=OP):
        return lote.processa({"id": ID}, self.saida, self.saude, 0, op, camadas, self.dorme)

    def registro(self):
        return json.loads((self.saida / "registro" / f"{ID}.json").read_text())


@unittest.skipUnless(FFMPEG, "precisa de FFmpeg")
class Cadeia(Base):
    def setUp(self):
        super().setUp()
        self.bom = self.dir / "bom.mp4"
        video_de_teste(self.bom)

    def test_cada_camada_falha_e_a_proxima_entra(self):
        nomes = [c[0] for c in lote.monta_camadas({"id": ID, "outros": ["https://www.tiktok.com/@a/video/1"]}, ["https://s1.exemplo/", "https://s2.exemplo/"])]
        self.assertEqual(nomes, ["ytdlp", "cobalt", "youtubejs", "servidor:s1.exemplo", "servidor:s2.exemplo", "outro_site:tiktok.com"])
        tipos = ["robo", "fluxo_403", "vazio", "tempo_esgotado", "limite_429"]
        for k in range(len(nomes)):   # as k primeiras falham, cada uma de um jeito; a seguinte entrega
            with self.subTest(entrega=nomes[k]):
                self.chamadas.clear()
                shutil.rmtree(self.saida)
                (self.saida / "registro").mkdir(parents=True)
                self.saude = lote.Saude(self.dir / f"saude{k}.json", lambda: self.hora)
                camadas = [self.camada(n, tipos[i] if i < k else self.bom) for i, n in enumerate(nomes)]
                self.assertEqual(self.processa(camadas), "ok")
                self.assertEqual(self.chamadas, nomes[:k + 1])
                reg = self.registro()
                self.assertEqual(reg["metodo"], nomes[k])
                self.assertEqual([t.get("tipo") for t in reg["tentativas"]], tipos[:k] + [None])

    def test_entrega_completa_e_nao_baixa_de_novo(self):
        camadas = [self.camada("ytdlp", self.bom)]
        self.assertEqual(self.processa(camadas), "ok")
        pasta = self.saida / self.registro()["pasta"]
        self.assertEqual(pasta.name, f"2026-12-25_{ID}_titulo-de-teste_4s")
        self.assertEqual(subprocess.run(["sha256sum", "-c", "--quiet", "SHA256SUMS"], cwd=pasta).returncode, 0)
        dados = json.loads((pasta / "dados.json").read_text())
        tempos = [q["t"] for q in dados["quadros"]]
        self.assertEqual(len(tempos), 10)   # 0; 0,33; ... 3,0 no gancho; depois 1 por segundo
        self.assertAlmostEqual(tempos[1] - tempos[0], 1 / 3, delta=.02)
        self.assertEqual(self.processa(camadas), "ja_tinha")
        self.assertEqual(self.chamadas, ["ytdlp"])
        self.assertEqual(self.processa(camadas, types.SimpleNamespace(**{**vars(OP), "refazer": True})), "ok")
        self.assertEqual(self.chamadas, ["ytdlp"])
        self.assertFalse((self.saida / ".quarentena" / ID).exists())

    def test_data_que_faltou_e_completada_sem_baixar(self):
        camadas = [self.camada("ytdlp", self.bom)]
        with mock.patch.object(lote, "metadados", lambda *a: {}):
            self.assertEqual(self.processa(camadas), "ok")
            self.assertIn("sem-data", self.registro()["pasta"])
            self.assertEqual(self.processa(camadas), "ja_tinha")   # o YouTube continua mudo: fica como está
        self.hora += 5000
        self.assertEqual(self.processa(camadas), "ok")
        self.assertEqual(self.registro()["pasta"], f"canal/2026-12-25_{ID}_titulo-de-teste_4s")
        self.assertEqual([p.name for p in (self.saida / "canal").iterdir()], [f"2026-12-25_{ID}_titulo-de-teste_4s"])
        with mock.patch.object(lote, "metadados", lambda *a: {}):   # refazer com o YouTube mudo não perde a data
            self.assertEqual(self.processa(camadas, types.SimpleNamespace(**{**vars(OP), "refazer": True})), "ok")
        self.assertIn("2026-12-25", self.registro()["pasta"])
        self.assertEqual(self.chamadas, ["ytdlp"])

    def test_arquivo_ruim_nao_passa(self):
        html, cortado = self.dir / "erro.mp4", self.dir / "cortado.mp4"
        html.write_text("<html>pague</html>")
        cortado.write_bytes(self.bom.read_bytes()[:20000])
        lista = self.dir / "lista.mp4"
        lista.write_text(f"ffconcat version 1.0\nfile {self.bom}\n")   # playlist que leria arquivos da máquina
        camadas = [self.camada("a", html), self.camada("b", cortado), self.camada("c", lista), self.camada("d", self.bom)]
        self.assertEqual(self.processa(camadas), "ok")
        self.assertEqual([t.get("tipo") for t in self.registro()["tentativas"]], ["verificacao"] * 3 + [None])

    def test_duracao_errada_nao_passa(self):
        with self.assertRaises(lote.Falha):
            lote.confere(self.bom, self.dir / "x.mp4", 60)

    def test_caiu_no_preparo_nao_baixa_de_novo(self):
        camadas = [self.camada("ytdlp", self.bom)]
        with mock.patch.object(lote, "prepara", side_effect=lote.Falha("preparo", "disco cheio")):
            self.assertEqual(self.processa(camadas), "falhou")
        self.assertEqual(self.processa(camadas), "ok")
        self.assertEqual(self.chamadas, ["ytdlp"])

    def test_programas_de_verdade_com_servidores_falsos(self):
        """yt-dlp falso dá erro de robô; Cobalt local falso entrega 0 byte; o servidor de fora entrega. baixar.mjs é o verdadeiro."""
        if not shutil.which("node") or (os.environ.get("HTTPS_PROXY") and not (PASTA / "node_modules/undici").exists()):
            self.skipTest("precisa do Node")
        conteudo = self.bom.read_bytes()

        def servidor(corpo):
            class H(http.server.BaseHTTPRequestHandler):
                def do_POST(self):
                    self.responde(json.dumps({"status": "tunnel", "filename": "x.mp4", "url": f"http://localhost:{self.server.server_port}/t"}).encode())

                def do_GET(self):
                    self.responde(corpo)

                def responde(self, b):
                    self.send_response(200)
                    self.send_header("Content-Length", str(len(b)))
                    self.end_headers()
                    self.wfile.write(b)

                def log_message(self, *a):
                    pass
            s = http.server.ThreadingHTTPServer(("localhost", 0), H)
            threading.Thread(target=s.serve_forever, daemon=True).start()
            self.addCleanup(s.server_close)
            self.addCleanup(s.shutdown)
            return f"http://localhost:{s.server_port}/"
        falso = self.dir / "yt-dlp"
        falso.write_text(f"#!{sys.executable}\nimport sys\nprint('ERROR: [youtube] x: Sign in to confirm you’re not a bot.', file=sys.stderr)\nsys.exit(1)\n")
        falso.chmod(0o755)
        with mock.patch.dict(os.environ, {"YTDLP_BIN": str(falso), "COBALT_API_URL": servidor(b""), "TMPDIR": self.t.name}), \
                mock.patch.dict(lote.CONFIG, {"reserva": ["cobalt", "servidores"]}):
            self.assertEqual(self.processa(lote.monta_camadas({"id": ID}, [servidor(conteudo)])), "ok")
        self.assertEqual([(t["camada"], t.get("tipo")) for t in self.registro()["tentativas"]],
                         [("ytdlp", "robo"), ("cobalt", "vazio"), ("servidor:localhost", None)])


class Regras(Base):
    def test_restrito_para_na_hora(self):
        self.assertEqual(self.processa([self.camada("a", "restrito"), self.camada("b", "robo", True)]), "impossivel")
        self.assertEqual(self.chamadas, ["a"])
        self.assertEqual(self.processa([self.camada("a", "robo")]), "impossivel")
        self.assertEqual(self.chamadas, ["a"])

    def test_indisponivel_precisa_de_duas_fontes(self):
        self.assertEqual(self.processa([self.camada(n, "indisponivel") for n in "abc"]), "impossivel")
        self.assertEqual(self.chamadas, ["a", "b"])

    def test_nao_confirmado_publico_nao_vai_a_terceiros(self):
        with mock.patch.object(lote, "consulta_oembed", lambda v: (None, None, None)):
            self.assertEqual(self.processa([self.camada("a", "robo"), self.camada("b", "robo", True)]), "falhou")
        self.assertNotIn("b", self.chamadas)

    def test_espera_exponencial(self):
        esperas = []
        for _ in range(9):
            self.saude.registra("a", "robo")
            esperas.append(self.saude.falta("a"))
        self.assertTrue(51 <= esperas[0] <= 69 and 102 <= esperas[1] <= 138 and 204 <= esperas[2] <= 276, esperas)
        self.assertLessEqual(esperas[-1], 3600 * 1.15)
        self.saude.registra("a", None)
        self.assertEqual(self.saude.falta("a"), 0)
        self.saude.registra("a", "indisponivel")   # culpa do vídeo, não da fonte
        self.assertEqual(self.saude.falta("a"), 0)

    def test_fonte_em_descanso_e_pulada_e_volta(self):
        self.saude.registra("a", "robo")
        self.processa([self.camada("a", "outro"), self.camada("b", "outro")])
        self.assertEqual(self.chamadas[0], "b")
        self.chamadas.clear()
        self.hora += 5000
        self.processa([self.camada("a", "outro"), self.camada("b", "outro")])
        self.assertEqual(self.chamadas[0], "a")

    def test_rodizio_das_reservas(self):
        camadas = [(n, None, 1, False) for n in ("ytdlp", "x", "y", "z")]
        self.assertEqual([[c[0] for c in lote.ordena(camadas, v)][:2] for v in range(3)], [["ytdlp", "x"], ["ytdlp", "y"], ["ytdlp", "z"]])

    def test_tempo_esgotado_mata_o_programa(self):
        with self.assertRaises(lote.Falha) as e:
            lote.roda(["sleep", "30"], .2)
        self.assertEqual(e.exception.tipo, "tempo_esgotado")

    def lote_que_falha(self, situacoes):
        lista = self.dir / "lista.txt"
        lista.write_text("\n".join(f"video{i:06d}" for i in range(len(situacoes))))
        with mock.patch.object(lote, "processa", side_effect=situacoes) as p, mock.patch.object(lote, "mostra"), mock.patch("builtins.print"), \
                mock.patch.object(lote.time, "sleep"), mock.patch.object(lote, "CASA", self.dir):
            return lote.main([str(lista), "--saida", str(self.saida)]), p.call_count

    def test_alerta_e_parada(self):
        self.assertEqual(self.lote_que_falha(["ok"] * 4), (0, 4))
        self.assertEqual(self.lote_que_falha(["ok", "ok", "ok", "ok", "falhou"]), (1, 5))
        self.assertFalse((self.saida / "alertas.jsonl").exists())
        self.assertEqual(self.lote_que_falha(["ok", "falhou", "ok", "falhou", "ok"]), (3, 5))
        self.assertTrue((self.saida / "alertas.jsonl").exists())
        self.assertEqual(self.lote_que_falha(["falhou"] * 9), (4, 4))

    def test_relatorio(self):
        for ok, s in ((True, 10), (False, 2)):
            lote.acrescenta(self.saida / "tentativas.jsonl", {"camada": "a", "ok": ok, "segundos": s, "tipo": "robo"})
        self.assertEqual(lote.relatorio(self.saida)["camadas"]["a"], {"tentativas": 2, "sucessos": 1, "erros": {"robo": 1}, "taxa": .5, "segundos_medio": 6.0})


if __name__ == "__main__":
    unittest.main()
