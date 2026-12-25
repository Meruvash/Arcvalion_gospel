#!/usr/bin/env python3
"""Baixa e prepara uma lista de vídeos públicos do YouTube para análise. Falhou uma camada, entra a próxima.

  python3 lote.py lista.txt --saida ~/videos            baixa e prepara tudo
  python3 lote.py --canal @ZelvaStudio --max 10 --saida ~/videos    os Shorts mais novos do canal
  python3 lote.py --relatorio --saida ~/videos          números por camada

Lista: um endereço ou ID por linha; "#" comenta; "URL | https://www.tiktok.com/..." dá o mesmo vídeo em outro site.
Camadas: camadas.json (yt-dlp primeiro; depois Cobalt local, YouTube.js e servidores de servidores.json, em rodízio).
Sem cookie, senha, CAPTCHA, token de robô, proxy ou serviço pago: essas camadas não têm código aqui (ver LEIAME.md).
Saída: 0 tudo certo · 1 algum vídeo falhou · 2 uso errado · 3 falha acima do limite (alerta) · 4 parou por falhas seguidas
"""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
import random
import re
import shutil
import signal
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CASA = Path(os.environ.get("YOUTUBE_BAIXAR_CASA", Path.home() / ".cache/youtube_baixar"))
CONFIG = json.loads((AQUI / "camadas.json").read_text("utf-8"))
SEGURO = ["-protocol_whitelist", "file", "-format_whitelist", "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm"]


def agora():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def avisa(texto):
    print(texto, file=sys.stderr, flush=True)


def grava_json(arq, dados):
    """Grava inteiro ou não grava: queda no meio não deixa arquivo pela metade."""
    arq.parent.mkdir(parents=True, exist_ok=True)
    tmp = arq.with_name(arq.name + ".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), "utf-8")
    tmp.replace(arq)


def le_json(arq, padrao):
    try:
        return json.loads(arq.read_text("utf-8"))
    except (OSError, ValueError):
        return padrao


def acrescenta(arq, dados):
    with arq.open("a", encoding="utf-8") as f:
        f.write(json.dumps(dados, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- falhas
class Falha(Exception):
    def __init__(self, tipo, mensagem):
        super().__init__(mensagem)
        self.tipo, self.mensagem = tipo, " ".join(str(mensagem).split())[:400]


# A ordem importa: "Sign in to confirm your age" é restrição; "Sign in to confirm you're not a bot" é bloqueio do IP.
SINAIS = [
    ("restrito", r"private video|v[ií]deo privado|confirm your age|age.restricted|restri[cç][aã]o de idade|members.only|join this channel"
                 r"|requires payment|\bDRM\b|premium members"),
    ("robo", r"not a bot|n[aã]o [eé] um rob[oô]|sou um rob[oô]|LOGIN_REQUIRED|exige login"),
    ("limite_429", r"\b429\b|too many requests|rate.?limit|try again later"),
    ("fluxo_403", r"\b403\b|forbidden|po token"),
    ("vazio", r"0 byte|file is empty|did not get any data"),
    ("indisponivel", r"video unavailable|no longer available|has been removed|account .*terminated|does not exist|indispon[ií]vel ou removido"
                     r"|not available in your country|bloqueado nesta regi|live event|ao vivo"),
    ("tempo_esgotado", r"timed? ?out|tempo esgotado"),
    ("exige_verificacao", r"auth\.(jwt|key|turnstile)"),
    ("rede", r"servidor respondeu [45]\d\d|connection|network|ECONN|ENOTFOUND|EAI_AGAIN|fetch failed|fora do ar|unable to download|resolve"),
]
# Falha destes tipos é da fonte, não do vídeo: a fonte descansa.
DA_FONTE = {"robo", "limite_429", "fluxo_403", "vazio", "tempo_esgotado", "exige_verificacao", "rede", "ferramenta"}


def classifica(texto):
    for tipo, padrao in SINAIS:
        if re.search(padrao, texto, re.I):
            return tipo
    return "outro"


def roda(cmd, limite, **kw):
    """Executa com tempo máximo e mata o grupo inteiro de processos se estourar."""
    env = {**os.environ, "YTDLP_NO_PLUGINS": "1", "NODE_NO_WARNINGS": "1"}
    try:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL, text=True,
                             errors="replace", start_new_session=True, env=env, **kw)
    except OSError as e:
        raise Falha("ferramenta", f"não consegui executar {cmd[0]}: {e}") from e
    try:
        out, err = p.communicate(timeout=limite)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        raise Falha("tempo_esgotado", f"tempo esgotado depois de {limite} s") from None
    except BaseException:
        os.killpg(p.pid, signal.SIGKILL)
        raise
    return p.returncode, out, err


# ---------------------------------------------------------------- camadas de download: devolvem o arquivo ainda não conferido
def ytdlp(*args):
    if os.environ.get("YTDLP_BIN"):
        base = [os.environ["YTDLP_BIN"]]
    else:
        py = CASA / "venv/bin/python"
        if not py.exists():
            raise Falha("ferramenta", "yt-dlp não instalado: rode sh instalar.sh")
        base = [str(py), "-I", "-m", "yt_dlp"]
    return [*base, "--ignore-config", "--config-locations", str(AQUI / "yt-dlp.conf"), *args]


def camada_ytdlp(video, pasta, limite):
    cod, out, err = roda(ytdlp("-P", str(pasta), "-o", "video.%(ext)s", url_de(video["id"])), limite)
    achados = [p for p in pasta.glob("video.*") if p.suffix in (".mp4", ".mkv", ".webm")]
    if cod or not achados:
        erros = "\n".join(l for l in err.splitlines() if l.startswith("ERROR")) or err[-600:] or "terminou sem arquivo"
        raise Falha(classifica(erros), erros)
    return achados[0]


TIPO_NODE = {"exige_login": "robo", "po_token": "fluxo_403", "fluxo_403": "fluxo_403", "fluxo_vazio": "vazio", "limite_ip": "limite_429",
             "indisponivel": "indisponivel", "cobalt_fora": "rede", "rede": "rede", "verificacao": "verificacao"}


def camada_node(motor, extra=()):
    def baixa(video, pasta, limite):
        cod, out, err = roda(["node", str(AQUI / "baixar.mjs"), url_de(video["id"]), "--pasta", str(pasta), "--motor", motor,
                              "--rodadas", "1", "--json", *extra], limite)
        try:
            r = json.loads(out.strip().splitlines()[-1])
        except (IndexError, ValueError):
            raise Falha("ferramenta", err[-400:] or "baixar.mjs não respondeu") from None
        if r.get("ok"):
            return Path(r["arquivo"])
        f = (r.get("falhas") or [{"tipo": "outro", "mensagem": f"motor {motor} não existe para este vídeo"}])[0]
        tipo = classifica(f["mensagem"])
        raise Falha(tipo if tipo in ("restrito", "exige_verificacao") else TIPO_NODE.get(f["tipo"], tipo), f["mensagem"])
    return baixa


def monta_camadas(video, servidores=None):
    """Lista de (nome, função, limite em segundos, é de terceiros), na ordem de camadas.json."""
    if servidores is None:
        servidores = json.loads((AQUI / "servidores.json").read_text("utf-8"))
    lim = CONFIG["limite_s"]
    saida = []
    for nome in [*CONFIG["base"], *CONFIG["reserva"]]:
        if nome == "ytdlp":
            saida.append((nome, camada_ytdlp, lim[nome], False))
        elif nome in ("cobalt", "youtubejs"):
            saida.append((nome, camada_node(nome), lim[nome], False))
        elif nome == "servidores":
            for s in servidores:
                motor = "servidor:" + urllib.parse.urlsplit(s).hostname
                saida.append((motor, camada_node(motor, ["--servidores", s]), lim["servidor"], True))
        else:
            raise SystemExit(f"camadas.json: camada desconhecida ou desligada: {nome}")
    for alt in video.get("outros", []):
        motor = "outro_site:" + re.sub(r"^www\.", "", urllib.parse.urlsplit(alt).hostname)
        saida.append((motor, camada_node(motor, ["--tambem", alt]), lim["outro_site"], False))
    return saida


# ---------------------------------------------------------------- conferência do arquivo
def confere(bruto, destino, esperado_s=None):
    """O arquivo é suspeito até aqui. Refaz a embalagem (só 1 vídeo e 1 áudio), lê tudo e só então entrega em destino."""
    tmp = destino.with_name("." + destino.name)
    base = ["ffmpeg", "-v", "error", "-xerror", "-y", *SEGURO, "-i", str(bruto), "-map", "0:v:0", "-map", "0:a:0",
            "-map_metadata", "-1", "-c:v", "copy"]
    for audio in (["-c:a", "copy"], ["-c:a", "aac", "-b:a", "192k"]):
        cod, _, err = roda([*base, *audio, "-movflags", "+faststart", "-f", "mp4", str(tmp)], 300)
        if not cod:
            break
    if cod:
        tmp.unlink(missing_ok=True)
        raise Falha("verificacao", "arquivo inválido: " + err)
    cod, _, err = roda(["ffmpeg", "-v", "error", "-xerror", *SEGURO, "-i", str(tmp), "-f", "null", "-"], 600)
    ficha = ficha_de(tmp)
    problema = err or "não decodifica" if cod else None
    if not problema and abs(ficha["duracao_video_s"] - ficha["duracao_audio_s"]) > max(2, ficha["duracao_s"] * .05):
        problema = f"vídeo com {ficha['duracao_video_s']} s e áudio com {ficha['duracao_audio_s']} s: veio cortado"
    if not problema and esperado_s and abs(ficha["duracao_s"] - esperado_s) > max(2, esperado_s * .05):
        problema = f"duração de {ficha['duracao_s']} s, mas o YouTube diz {esperado_s} s"
    if problema:
        tmp.unlink(missing_ok=True)
        raise Falha("verificacao", problema)
    tmp.replace(destino)
    return {**ficha, "duracao_conferida_com_youtube": bool(esperado_s)}


def ficha_de(arq):
    cod, out, err = roda(["ffprobe", "-v", "error", *SEGURO, "-show_entries",
                          "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,duration", "-of", "json", str(arq)], 60)
    if cod:
        raise Falha("verificacao", "ffprobe recusou: " + err)
    j = json.loads(out)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    dur = float(j["format"].get("duration") or 0)
    if not (v and a and dur > 0):
        raise Falha("verificacao", "falta vídeo, áudio ou duração")
    num, den = (v.get("avg_frame_rate") or "0/1").split("/")
    return {"largura": v["width"], "altura": v["height"], "qualidade": f"{min(v['width'], v['height'])}p", "video": v["codec_name"],
            "audio": a["codec_name"], "fps": round(int(num) / int(den), 3) if int(den) else 0, "duracao_s": round(dur, 2),
            "duracao_video_s": round(float(v.get("duration") or dur), 2), "duracao_audio_s": round(float(a.get("duration") or dur), 2),
            "bytes": int(j["format"]["size"])}


# ---------------------------------------------------------------- saúde das fontes
class Saude:
    """Espera exponencial por fonte: 1, 2, 4... minutos. Vale entre execuções, porque o bloqueio do IP também vale."""

    def __init__(self, arq, relogio=time.time):
        self.arq, self.relogio, self.d = arq, relogio, le_json(arq, {})

    def falta(self, nome):
        return max(0, self.d.get(nome, {}).get("ate", 0) - self.relogio())

    def registra(self, nome, tipo):
        r = CONFIG["ritmo"]
        if tipo is None:
            self.d.pop(nome, None)
        elif tipo in DA_FONTE:
            n = self.d.get(nome, {}).get("seguidas", 0) + 1
            espera = min(r["descanso_max_s"], r["descanso_base_s"] * 2 ** (n - 1)) * random.uniform(.85, 1.15)
            self.d[nome] = {"seguidas": n, "ate": self.relogio() + espera, "tipo": tipo}
        grava_json(self.arq, self.d)


def ordena(camadas, vez):
    """A base vem primeiro. As reservas giram a cada vídeo, para não pesar sempre na mesma fonte."""
    base = [c for c in camadas if c[0] in CONFIG["base"]]
    res = [c for c in camadas if c[0] not in CONFIG["base"]]
    k = vez % len(res) if res else 0
    return base + res[k:] + res[:k]


def baixa(video, camadas, quarentena, destino, saude, anota, publico=True, dormir=time.sleep):
    """Tenta as camadas até uma entregar arquivo conferido. Devolve (camada, ficha, pasta da camada). Falha se nenhuma entregar."""
    usaveis = [c for c in camadas if publico or not c[3]]
    if len(usaveis) < len(camadas):
        anota({"camada": "terceiros", "ok": False, "pulada": True, "tipo": "nao_confirmado_publico", "erro": "o YouTube não confirmou que o vídeo é público"})
    falhas, indisponivel, r = [], set(), CONFIG["ritmo"]
    for rodada in range(r["rodadas"]):
        prontas = [c for c in usaveis if not saude.falta(c[0])]
        if not prontas and usaveis:
            espera = min(saude.falta(c[0]) for c in usaveis)
            if espera > r["espera_max_s"]:
                falhas.append(Falha("em_descanso", f"todas as fontes em descanso; a primeira volta em {espera:.0f} s"))
                break
            avisa(f"   todas as fontes em descanso; espero {espera:.0f} s")
            dormir(espera + .1)
            prontas = [c for c in usaveis if not saude.falta(c[0])]
        for nome, funcao, limite, _ in prontas:
            pasta = quarentena / re.sub(r"\W+", "_", nome)
            shutil.rmtree(pasta, ignore_errors=True)
            pasta.mkdir(parents=True)
            t0 = time.monotonic()
            try:
                bruto = Path(funcao(video, pasta, limite)).resolve()
                if not bruto.is_relative_to(pasta.resolve()):
                    raise Falha("verificacao", "a camada devolveu arquivo fora da quarentena")
                esperado = le_json(pasta / "video.info.json", {}).get("duration") or video.get("duracao")
                ficha = confere(bruto, destino, esperado)
            except Falha as f:
                seg = round(time.monotonic() - t0, 1)
                saude.registra(nome, f.tipo)
                anota({"camada": nome, "ok": False, "segundos": seg, "tipo": f.tipo, "erro": f.mensagem})
                avisa(f"   {nome}: {f.tipo} ({seg} s) → próxima")
                falhas.append(f)
                if f.tipo == "restrito":   # pago, privado, de membros, com idade ou DRM: não se contorna
                    raise
                if f.tipo == "indisponivel":
                    indisponivel.add(nome)
                    if len(indisponivel) >= 2:   # uma fonte sozinha pode estar enganada pelo bloqueio
                        raise
                continue
            seg = round(time.monotonic() - t0, 1)
            saude.registra(nome, None)
            anota({"camada": nome, "ok": True, "segundos": seg})
            avisa(f"   {nome}: baixou {ficha['qualidade']}, {ficha['duracao_s']} s de vídeo, em {seg} s")
            return nome, ficha, pasta
    raise falhas[-1] if falhas else Falha("ferramenta", "nenhuma camada disponível")


# ---------------------------------------------------------------- metadados, áudio, quadros, transcrição
def consulta_oembed(vid):
    """(público?, título, canal). Público None = o YouTube não respondeu com clareza."""
    url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(url_de(vid), safe="")
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            j = json.load(r)
            return True, j.get("title"), j.get("author_name")
    except urllib.error.HTTPError as e:
        if e.code in (400, 404):
            raise Falha("indisponivel", "o YouTube diz que este vídeo não existe") from None
        return (False if e.code in (401, 403) else None), None, None
    except (OSError, ValueError):
        return None, None, None


def metadados(vid, pasta, do_download):
    """Lê título, data, descrição e números. Funciona mesmo com o vídeo bloqueado (aí vêm menos campos)."""
    info = pasta / "meta.info.json"
    origem = do_download / "video.info.json"
    if origem.exists():
        shutil.copy(origem, info)
        for mini in do_download.glob("video.jpg"):
            shutil.copy(mini, pasta / "meta.jpg")
    else:
        try:
            roda(ytdlp("--skip-download", "--ignore-no-formats-error", "-P", str(pasta), "-o", "meta.%(ext)s", url_de(vid)), 90)
        except Falha as f:
            avisa(f"   metadados: {f.tipo}")
    meta = le_json(info, {})
    if str(meta.get("title") or "").startswith("youtube video #"):   # título inventado pelo yt-dlp quando o YouTube não responde
        meta["title"] = None
    return meta


def junta(meta, dados):
    """Completa com o que já se sabia: uma leitura pior não apaga uma melhor."""
    antes = {"title": dados.get("titulo"), "channel": dados.get("canal"), "upload_date": (dados.get("data") or "").replace("-", ""),
             "description": dados.get("descricao"), "view_count": dados.get("visualizacoes"), "like_count": dados.get("curtidas")}
    return {**meta, **{k: meta.get(k) or v for k, v in antes.items()}}


def legenda(info, pasta):
    """Legenda do YouTube na língua original, com tempos. None se não houver ou se o YouTube recusar."""
    manuais, autos = info.get("subtitles") or {}, info.get("automatic_captions") or {}
    lingua = info.get("language") or ""
    escolha = next((("youtube_manual", k) for k in manuais if k != "live_chat" and (not lingua or k.split("-")[0] == lingua.split("-")[0])), None) \
        or next((("youtube_automatica", k) for k in autos if k.endswith("-orig")), None) \
        or (("youtube_automatica", lingua) if lingua in autos else None)
    if not escolha:
        return None
    try:
        roda(ytdlp("--load-info-json", str(pasta / "meta.info.json"), "--skip-download", "--ignore-no-formats-error", "--write-subs", "--write-auto-subs",
                   "--sub-langs", re.escape(escolha[1]), "--sub-format", "json3", "-P", str(pasta), "-o", "meta.%(ext)s"), 90)
    except Falha:
        return None
    for arq in pasta.glob("meta.*.json3"):
        trechos = le_legenda(le_json(arq, {}))
        if trechos:
            return {"fonte": escolha[0], "idioma": escolha[1].removesuffix("-orig"), "trechos": trechos}
    return None


def le_legenda(j):
    trechos = []
    for e in j.get("events", []):
        texto = "".join(s.get("utf8", "") for s in e.get("segs", [])).strip()
        if texto:
            ini = e.get("tStartMs", 0) / 1000
            trechos.append({"ini": round(ini, 2), "fim": round(ini + e.get("dDurationMs", 0) / 1000, 2), "texto": texto})
    for a, b in zip(trechos, trechos[1:]):   # a automática sobrepõe uma linha à outra
        a["fim"] = max(a["ini"], min(a["fim"], b["ini"]))
    return trechos


def whisper(wav, modelo):
    py = CASA / "venv/bin/python"
    if modelo == "nao" or not py.exists():
        return None
    try:
        cod, out, err = roda([str(py), "-I", str(AQUI / "transcrever.py"), str(wav), modelo], 1200)
        if cod:
            raise Falha("ferramenta", err.strip().splitlines()[-1] if err.strip() else "sem detalhe")
        return json.loads(out)
    except (Falha, ValueError) as e:
        avisa(f"   transcrição local não saiu: {e}")
        return None


def quadros(video, pasta, q):
    """1 quadro a cada 0,33 s no gancho e 1 por segundo depois. O nome traz o tempo real do quadro."""
    shutil.rmtree(pasta, ignore_errors=True)
    pasta.mkdir()
    g, e = q["gancho_s"], .002
    passo = f"if(lt(t,{g}),{q['gancho_passo_s']},{q['passo_s']})"
    filtro = f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{passo}-{e})',scale={q['largura']}:-2,showinfo"
    cod, _, err = roda(["ffmpeg", "-hide_banner", "-nostats", "-y", *SEGURO, "-i", str(video), "-map", "0:v:0", "-vf", filtro, "-fps_mode", "vfr",
                        "-q:v", "3", str(pasta / "tmp_%05d.jpg")], 600)
    tempos = [float(t) for t in re.findall(r"Parsed_showinfo.*?pts_time:\s*([\d.]+)", err)]
    arqs = sorted(pasta.glob("tmp_*.jpg"))
    if cod or not arqs or len(arqs) != len(tempos):
        raise Falha("preparo", f"quadros: {len(arqs)} imagens e {len(tempos)} tempos. {err[-200:]}")
    lista = []
    for a, t in zip(arqs, tempos):
        nome = f"q_{t:07.2f}s.jpg"
        a.rename(pasta / nome)
        lista.append({"arquivo": f"quadros/{nome}", "t": round(t, 3)})
    return lista


def sha256(arq):
    with arq.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def slug(texto):
    s = unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60].strip("-") or "sem-titulo"


def prepara(pasta, ficha, meta, origem, modelo, meta_dir, transcricao=None):
    """Áudio, quadros, transcrição, dados.json e somas. Pode ser refeito sem baixar de novo."""
    video = pasta / "video.mp4"
    wav = pasta / "audio_16k.wav"
    cod, _, err = roda(["ffmpeg", "-v", "error", "-y", *SEGURO, "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(wav)], 300)
    if cod:
        raise Falha("preparo", "WAV: " + err)
    lista = quadros(video, pasta / "quadros", CONFIG["quadros"])
    transcricao = transcricao or legenda(meta, meta_dir) or whisper(wav, modelo)
    if (meta_dir / "meta.jpg").exists():
        shutil.copy(meta_dir / "meta.jpg", pasta / "miniatura.jpg")
    dados = {"id": origem["id"], "url": url_de(origem["id"]), "titulo": meta.get("title"), "canal": meta.get("channel") or meta.get("uploader"),
             "data": data_iso(meta), "duracao_s": ficha["duracao_s"], "descricao": meta.get("description"), "visualizacoes": meta.get("view_count"),
             "curtidas": meta.get("like_count"), "lido_em": agora(), "arquivo": ficha, "origem": origem,
             "transcricao": transcricao or {"fonte": None, "trechos": []}, "quadros": lista}
    grava_json(pasta / "dados.json", dados)
    arqs = sorted(p for p in pasta.rglob("*") if p.is_file() and p.name != "SHA256SUMS")
    (pasta / "SHA256SUMS").write_text("".join(f"{sha256(p)}  {p.relative_to(pasta)}\n" for p in arqs), "utf-8")
    return {"quadros": len(lista), "transcricao": dados["transcricao"]["fonte"], "trechos": len(dados["transcricao"]["trechos"])}


def data_iso(meta):
    d = str(meta.get("upload_date") or "")
    return f"{d[:4]}-{d[4:6]}-{d[6:]}" if re.fullmatch(r"\d{8}", d) else None


# ---------------------------------------------------------------- lista
def url_de(vid):
    return f"https://www.youtube.com/watch?v={vid}"


def id_de(texto):
    texto = texto.strip()
    if re.fullmatch(r"[\w-]{11}", texto):
        return texto
    u = urllib.parse.urlsplit(texto if "://" in texto else "https://" + texto)
    host = (u.hostname or "").lower()
    if host == "youtu.be":
        cand = u.path[1:].split("/")[0]
    elif host == "youtube.com" or host.endswith(".youtube.com"):
        m = re.match(r"/(?:shorts|embed|live|v)/([\w-]{11})", u.path)
        cand = m[1] if m else urllib.parse.parse_qs(u.query).get("v", [""])[0]
    else:
        cand = ""
    return cand if re.fullmatch(r"[\w-]{11}", cand) else None


def le_lista(texto):
    videos, ruins = {}, []
    for linha in texto.splitlines():
        linha = re.sub(r"(^|\s)#.*", "", linha).strip()
        if not linha:
            continue
        principal, *outros = [p.strip() for p in linha.split("|")]
        vid = id_de(principal)
        if not vid or any(not re.match(r"https://[\w.-]+/", o) or "," in o for o in outros):
            ruins.append(linha)
        else:
            videos.setdefault(vid, {"id": vid, "outros": [o for o in outros if o]})
    return list(videos.values()), ruins


def do_canal(canal, maximo):
    if not re.fullmatch(r"@[\w.-]+", canal):
        raise Falha("uso", "canal no formato @nome")
    cod, out, err = roda(ytdlp("--flat-playlist", "--yes-playlist", "--playlist-end", str(maximo), "--print", "id", "--no-write-info-json",
                               "--no-write-thumbnail", f"https://www.youtube.com/{canal}/shorts"), 90)
    ids = [l for l in out.split() if re.fullmatch(r"[\w-]{11}", l)]
    if not ids:
        raise Falha(classifica(err), "não consegui listar o canal: " + err[-300:])
    return "\n".join(ids)


# ---------------------------------------------------------------- relatório e alerta
def relatorio(saida):
    linhas = []
    arq = saida / "tentativas.jsonl"
    if arq.exists():
        linhas = [json.loads(l) for l in arq.read_text("utf-8").splitlines() if l.strip()]
    camadas = {}
    for l in linhas:
        if l.get("pulada"):
            continue
        c = camadas.setdefault(l["camada"], {"tentativas": 0, "sucessos": 0, "segundos": 0.0, "erros": {}})
        c["tentativas"] += 1
        c["segundos"] += l["segundos"]
        if l["ok"]:
            c["sucessos"] += 1
        else:
            c["erros"][l["tipo"]] = c["erros"].get(l["tipo"], 0) + 1
    for c in camadas.values():
        c["taxa"] = round(c["sucessos"] / c["tentativas"], 3)
        c["segundos_medio"] = round(c.pop("segundos") / c["tentativas"], 1)
    regs = [le_json(p, {}) for p in sorted((saida / "registro").glob("*.json"))]
    return {"videos": len(regs), "prontos": sum(r.get("situacao") == "ok" for r in regs), "camadas": camadas}


def mostra(rel):
    print(f"Vídeos prontos: {rel['prontos']} de {rel['videos']}")
    print(f"{'camada':<42}{'tentou':>7}{'baixou':>7}{'taxa':>6}{'média':>9}  erros")
    for nome, c in sorted(rel["camadas"].items(), key=lambda x: -x[1]["sucessos"]):
        erros = ", ".join(f"{k} {v}" for k, v in c["erros"].items()) or "-"
        print(f"{nome:<42}{c['tentativas']:>7}{c['sucessos']:>7}{c['taxa']:>6.0%}{c['segundos_medio']:>7.1f} s  {erros}")


def passa_do_limite(resultados):
    a = CONFIG["alerta"]
    ult = resultados[-a["janela"]:]
    return len(ult) >= a["minimo"] and ult.count(False) / len(ult) > a["falha_maxima"]


# ---------------------------------------------------------------- um vídeo
def pronto(reg, saida):
    """Já está baixado e inteiro? Confere tamanho e presença do dados.json."""
    pasta = saida / reg.get("pasta", "/nao-existe")
    v = pasta / "video.mp4"
    return reg.get("situacao") == "ok" and v.exists() and v.stat().st_size == reg.get("bytes") and (pasta / "dados.json").exists()


def processa(video, saida, saude, vez, op, camadas=None, dormir=time.sleep):
    vid = video["id"]
    arq_reg = saida / "registro" / f"{vid}.json"
    reg = le_json(arq_reg, {"id": vid, "url": url_de(vid), "tentativas": []})
    if reg.get("situacao") == "impossivel" and not op.insistir:
        return "impossivel"
    t0 = time.monotonic()

    def anota(d):
        d = {"quando": agora(), "id": vid, **d}
        reg["tentativas"].append(d)
        acrescenta(saida / "tentativas.jsonl", d)

    quarentena = saida / ".quarentena" / vid
    inteiro, meta_dir = quarentena / "video.mp4", quarentena / "meta"
    antiga, anterior, meta = None, {}, None
    if pronto(reg, saida):
        antiga = saida / reg["pasta"]
        anterior = le_json(antiga / "dados.json", {})
        if not op.refazer and (anterior.get("data") or saude.falta("metadados")):
            return "ja_tinha"
        shutil.rmtree(quarentena, ignore_errors=True)
        meta_dir.mkdir(parents=True)
        if not op.refazer:   # ficou sem data porque o YouTube não respondeu: tenta só a ficha, sem baixar o vídeo
            meta = metadados(vid, meta_dir, quarentena)
            saude.registra("metadados", None if data_iso(meta) else "robo")
            if not data_iso(meta):
                shutil.rmtree(quarentena)
                return "ja_tinha"
        os.link(antiga / "video.mp4", inteiro)
        if (antiga / "miniatura.jpg").exists() and not (meta_dir / "meta.jpg").exists():
            shutil.copy(antiga / "miniatura.jpg", meta_dir / "meta.jpg")
        reg["baixado"] = {"camada": reg["metodo"], "ficha": anterior["arquivo"]}
    try:
        # Baixou antes e caiu no preparo: aproveita o arquivo já conferido.
        if reg.get("baixado") and inteiro.exists() and inteiro.stat().st_size == reg["baixado"]["ficha"]["bytes"]:
            nome, ficha = reg["baixado"]["camada"], reg["baixado"]["ficha"]
            da_camada = quarentena / re.sub(r"\W+", "_", nome)
            titulo = canal = None
        else:
            shutil.rmtree(quarentena, ignore_errors=True)
            quarentena.mkdir(parents=True)
            publico, titulo, canal = consulta_oembed(vid)
            nome, ficha, da_camada = baixa(video, ordena(camadas or monta_camadas(video), vez), quarentena, inteiro, saude, anota,
                                           publico is True, dormir)
            reg["baixado"] = {"camada": nome, "ficha": ficha}
            grava_json(arq_reg, {**reg, "situacao": "preparando"})
        meta_dir.mkdir(exist_ok=True)
        meta = junta(meta or metadados(vid, meta_dir, da_camada), anterior)
        meta["title"] = meta.get("title") or titulo
        meta["channel"] = meta.get("channel") or canal
        final = Path(slug(meta["channel"] or "sem-canal")) / f"{data_iso(meta) or 'sem-data'}_{vid}_{slug(meta['title'])}_{round(ficha['duracao_s'])}s"
        montagem = quarentena / "pronto"
        shutil.rmtree(montagem, ignore_errors=True)
        montagem.mkdir()
        os.link(inteiro, montagem / "video.mp4")
        origem = {"id": vid, "camada": nome, "tentativas": len(reg["tentativas"])}
        resumo = prepara(montagem, ficha, meta, origem, op.transcrever, meta_dir,
                         None if op.refazer or not (anterior.get("transcricao") or {}).get("trechos") else anterior["transcricao"])
        (saida / final).parent.mkdir(parents=True, exist_ok=True)
        if (saida / final).exists():   # sobra de execução anterior incompleta deste mesmo ID
            shutil.rmtree(saida / final)
        montagem.rename(saida / final)
        if antiga and antiga != saida / final:
            shutil.rmtree(antiga, ignore_errors=True)
        shutil.rmtree(quarentena, ignore_errors=True)
        reg.pop("baixado", None)
        reg.pop("erro", None)
        reg.update(situacao="ok", metodo=nome, pasta=str(final), bytes=ficha["bytes"], titulo=meta["title"], **resumo)
    except Falha as f:
        reg.update(situacao="impossivel" if f.tipo in ("restrito", "indisponivel") else "falhou", erro={"tipo": f.tipo, "mensagem": f.mensagem})
    reg.update(terminado_em=agora(), segundos=round(time.monotonic() - t0, 1))
    grava_json(arq_reg, reg)
    return reg["situacao"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lista", nargs="?", help="arquivo com um endereço por linha")
    ap.add_argument("--canal", help="@nome: usa os Shorts mais novos do canal")
    ap.add_argument("--max", type=int, default=10, help="quantos do canal (padrão 10)")
    ap.add_argument("--saida", type=Path, required=True)
    ap.add_argument("--transcrever", default="small", metavar="MODELO", help="modelo do faster-whisper quando não há legenda (padrão small); nao desliga")
    ap.add_argument("--insistir", action="store_true", help="tenta de novo os vídeos dados como impossíveis")
    ap.add_argument("--refazer", action="store_true", help="refaz áudio, quadros e transcrição dos que já tem, sem baixar")
    ap.add_argument("--relatorio", action="store_true", help="só mostra os números por camada")
    op = ap.parse_args(argv)
    saida = op.saida.expanduser().resolve()
    if op.relatorio:
        mostra(relatorio(saida))
        return 0
    if bool(op.lista) == bool(op.canal):
        ap.error("dê uma lista ou --canal")
    try:
        videos, ruins = le_lista(do_canal(op.canal, op.max) if op.canal else Path(op.lista).read_text("utf-8"))
    except (Falha, OSError) as e:
        avisa(str(e))
        return 2
    for r in ruins:
        avisa(f"ignorado (não é vídeo do YouTube): {r}")
    if not videos:
        avisa("lista vazia")
        return 2
    (saida / "registro").mkdir(parents=True, exist_ok=True)
    with (saida / ".trava").open("w") as trava:
        try:
            fcntl.flock(trava, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            avisa("já há outro lote rodando nesta pasta")
            return 2
        return roda_lote(videos, ruins, saida, op)


def roda_lote(videos, ruins, saida, op):
    saude, resultados, seguidas, alertou, parou = Saude(CASA / "saude.json"), [], 0, False, False
    contagem = {}
    vez = random.randrange(1000)
    for n, video in enumerate(videos, 1):
        avisa(f"[{n}/{len(videos)}] {video['id']}")
        sit = processa(video, saida, saude, vez + n, op)
        contagem[sit] = contagem.get(sit, 0) + 1
        avisa(f"   {sit}")
        if sit in ("ja_tinha", "impossivel"):   # não diz nada sobre a saúde das fontes
            continue
        resultados.append(sit == "ok")
        seguidas = 0 if sit == "ok" else seguidas + 1
        if passa_do_limite(resultados) and not alertou:
            alertou = True
            aviso = {"quando": agora(), "falhas": resultados.count(False), "de": len(resultados), "camadas": relatorio(saida)["camadas"]}
            acrescenta(saida / "alertas.jsonl", aviso)
            avisa(f"ALERTA: {aviso['falhas']} de {aviso['de']} vídeos falharam. Veja --relatorio.")
        if seguidas >= CONFIG["alerta"]["parar_apos_falhas_seguidas"]:
            parou = True
            avisa(f"PAREI: {seguidas} vídeos seguidos falharam em todas as camadas. Insistir agora só piora o bloqueio.")
            break
        if n < len(videos):
            time.sleep(random.uniform(CONFIG["ritmo"]["pausa_min_s"], CONFIG["ritmo"]["pausa_max_s"]))
    mostra(relatorio(saida))
    print("Nesta execução: " + ", ".join(f"{k} {v}" for k, v in contagem.items()))
    ruim = contagem.get("falhou", 0) + contagem.get("impossivel", 0)
    return 4 if parou else 3 if alertou else 1 if ruim or ruins else 0


if __name__ == "__main__":
    sys.exit(main())
