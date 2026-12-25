"""Transcreve um WAV com faster-whisper, com o tempo de cada trecho e palavra. Uso: transcrever.py audio.wav small"""
import json
import sys
import wave

import numpy as np
from faster_whisper import WhisperModel

with wave.open(sys.argv[1]) as w:   # lê direto: dispensa o PyAV, que quebra a cada versão
    assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (16000, 1, 2), "o WAV precisa ser 16 kHz, mono, 16 bits"
    som = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel(sys.argv[2], device="cpu", compute_type="int8", cpu_threads=2)
partes, info = m.transcribe(som, word_timestamps=True, beam_size=3, condition_on_previous_text=False, vad_filter=True)
trechos = [{"ini": round(s.start, 2), "fim": round(s.end, 2), "texto": s.text.strip(),
            "palavras": [[round(p.start, 2), round(p.end, 2), p.word.strip()] for p in s.words or []]} for s in partes]
print(json.dumps({"fonte": f"whisper_{sys.argv[2]}", "idioma": info.language, "trechos": trechos}, ensure_ascii=False))
