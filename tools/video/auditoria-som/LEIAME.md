# Crivo de pronúncia do português (pedido do editor, 25/12/2026)
O editor não ouve fala por fala. O programa grava, julga e regrava até passar.

## Três juízes, nenhum vê o texto
1. **Ouvido de fonemas** treinado com fala de brasileiros: [`caiocrocha/wav2vec2-large-xlsr-53-phoneme-portuguese`](https://huggingface.co/caiocrocha/wav2vec2-large-xlsr-53-phoneme-portuguese) (UFJF, licença Apache 2.0). Escreve os sons; `g2p.py` diz qual é a pronúncia certa.
2 e 3. **Dois transcritores** (faster-whisper `medium` e `large-v3`), ideia da auditoria de vozes do jogo do editor: os dois têm de ouvir o texto certo.

**Prova (25/12/2026):** pegou as 3 falas que o editor reprovou ("Que **séca**", "gerentch**ia** foi", "deci**dir** sou eu") e 10 de 12 erros plantados (`plantados.json`, `plantar.py`); 1 alarme falso em 12. Rode `--prova` ao mexer na régua.

## Uso
- `python gravar_ate_passar.py falas.json vozes.json SAIDA`: grava até passar.
- `python crivo_pronuncia.py falas.json PASTA`: audita a narração **final** (depois de cortar, acelerar e nivelar). Som reprovado não entra em vídeo.

## O que já custou caro
- Transcrição sozinha não serve: deu nota máxima para "guévida". O primeiro crivo (dois modelos genéricos + espeak) também foi reprovado pelo editor: perdoava "é/ê" e reclamava de sotaque.
- **Palavra de dois sons** (seca, jogo, gosto, acordo, cerca): pôr a vogal certa em `FORTE` ou `FIXO`, no `g2p.py`, antes de gravar. "Seca" vai para a voz como "sêca".
- Nunca escrever a palavra torta ("Dji noitchi") nem regravar fala que passou.
- Acelerar acima de 1,10 e cortar rente estragam a pronúncia.
- **Conferir também o som de dentro do vídeo pronto.** No espantalho, "Que seca?" e "Socorro!" passaram limpas e reprovaram no vídeo: a trilha (mesmo 40 dB abaixo) e o trovão cobriam a primeira sílaba. Fala curta que abre com consoante muda: trilha calada de vez e nenhum efeito em cima da primeira palavra.
- Recorte para o crivo: 0,06 s do som real antes da fala. Silêncio artificial cria vogal fantasma ("a quando"), e atraso em um canal só cria eco e reprova tudo.

- **Régua errada também custa caro:** o crivo reprovava "mesmo", "pros" e número lido em algarismo. Desde 25/12/2026, algarismo vale o mesmo que por extenso, e para/pra e está/tá contam como iguais. Reprovou três vezes a mesma palavra que soa certa? Confira a palavra no `g2p.py` antes de regravar.

## Limites
Não julga entonação, emoção nem ênfase. O modelo tende a fechar "é" e "ó": vogal aberta ouvida como fechada só reprova junto com outro sinal.

## Instalação (de graça; 6 GB em `SOM_MODELOS`)
`pip install torch transformers faster-whisper` (torch de CPU). `ptm/`: `config.json`, `vocab.json`, `preprocessor_config.json` e `model.safetensors` do modelo da UFJF. `ptbr.txt`: `data/pt_BR.txt` de [open-dict-data/ipa-dict](https://github.com/open-dict-data/ipa-dict). O Whisper baixa sozinho.
