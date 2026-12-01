# Previews da Novela Bíblica

Imagens de prova do traço, guardadas para consulta. Todas são desenhadas em código, sem IA.

| Arquivo | O que é | Gerado por |
|---|---|---|
| `2026-11-30_ref2_jesus.jpg` | close de Jesus no traço da referência ("me dê um pouco de água") | `tools/video/novela-biblica/toon/ref2.py` |
| `2026-11-30_ref2_mulher.jpg` | close da samaritana com o pote, Jesus de costas em primeiro plano | `tools/video/novela-biblica/toon/ref2.py` |
| `2026-11-30_ref2_aberto.jpg` | plano aberto no poço ao entardecer | `tools/video/novela-biblica/toon/ref2.py` |

Para gerar de novo: `cd tools/video/novela-biblica/toon && python3 ref2.py` (saída em `toon/ref2/`).

A comparação lado a lado com o vídeo de referência não fica aqui: ela contém quadros do vídeo, que tem direito autoral
(ver `PROMPT_ESTILO_REFERENCIA.md`).

## 01/12/2026: estilo "cartum de contorno grosso" (nova referência do editor)
- `2026-12-01_cartum_jose_governador.jpg`: primeira prévia em 16:9 do José governador ("Eles não o reconheceram"),
  feita em código por `tools/video/novela-biblica/toon/cartum.py`. Os quadros da referência foram usados só para
  medir (contorno, paleta, olhos, legenda) e não ficam no repositório.
- `2026-12-01_mescla_rosto_ref2_cenario_cartum.jpg`: teste da mescla pedida pelo editor. O rosto está no traço do
  "estilo referência v2" (sombra preta, pálpebra pesada, sardas, cabelo em mechas) e o cenário e o corpo no estilo
  cartum. Feito por `tools/video/novela-biblica/toon/mescla.py`.
- `2026-12-01_mescla_v2_melhorada.jpg`: a mescla aprovada pelo editor, ajustada. Mudou:
  - o cabelo, repartido de lado e sem a franja espetada;
  - o colar egípcio, com contas e pingentes;
  - as mãos, agora entrelaçadas, com o anel de sinete;
  - a sombra de José na parede;
  - feixes de luz da janela e poeira dourada;
  - o feixe de trigo na mesa, que lembra o sonho de Gênesis 37:7.
- `2026-12-01_mescla_v3_cabelo_anterior.jpg`: a mesma mescla ajustada, com o cabelo do primeiro teste (mechas para o lado, franja em pontas), a pedido do editor.
