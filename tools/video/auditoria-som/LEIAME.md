# Auditoria de som: pronúncia (pedido do editor, 25/12/2026)
**Por que existe:** no "Espantalho do banco", a conferência era transcrever a fala. O transcritor adivinha a palavra pelo sentido e deu confiança máxima para "guévida" (dívida). O editor ouviu os erros; a conferência, não.

**Como escuta:** dois modelos independentes escrevem os **sons** ouvidos, sem saber o texto. O programa compara com a pronúncia brasileira, palavra por palavra, e só alarma quando os dois concordam. Mede também sotaque ("di/ti" sem chiado, "s" chiado) e fim de palavra cortado.

**Prova da régua (25/12/2026):** 12 erros plantados de propósito, 10 achados; 3 alarmes falsos em 12 gravações certas. Repetir com `--prova` quando mudar a régua (`plantar.py` gera os áudios).

**Limites:** não ouve entonação, emoção nem ênfase errada. Palavras com "lh" (espantalho) dão mais alarme falso. O ouvido do editor decide.

**O ouvido do editor corrigiu a régua (25/12/2026):**
- Ela perdoava vogal aberta no lugar da fechada: a voz disse "Que **séca**?" (verbo) e o certo é "**sêca**". Agora há a lista `ABERTA` (é/ê, ó/ô): inclua as palavras do roteiro novo que tiverem dúvida.
- **Nunca escrever a palavra torta para forçar a pronúncia** ("Dji noitchi", "decidji"): as duas falas gravadas assim foram reprovadas. Só vale acento que tira a dúvida ("sêca").
- **Fala que passou não se mexe.** "Di/ti" duro do narrador é o jeito dele: sotaque é aviso, nunca motivo para regravar.
- A transcrição ainda serve para uma coisa: se ela escrever palavra **diferente** do roteiro ("decidir" por "decide"), a gravação cai.

## Ordem obrigatória, antes de desenhar
1. Gerar de 6 a 10 gravações por fala (`exemplo_candidatas.py`): `eleven_v3` com `language_code="pt"`; na voz do editor, `eleven_multilingual_v2`, style 0, com `previous_text` em português do Brasil.
2. `auditar_som.py falas.json --candidatas PASTA`: fica a de menor erro.
3. Montar no tempo final. **Acelerar estraga a pronúncia** (de 0,5 para 2,8 na fala 23): no máximo 1,12, e só se a nota não piorar. Corte com folga: 0,12 s depois do último som.
4. `auditar_som.py falas.json PASTA` no áudio **final**. Fala reprovada volta ao passo 1 ou é avisada ao editor.
5. **O editor ouve a narração e aprova. Só então começam cenas e bocas.**

## Instalação (sem custo)
`pip install onnxruntime librosa espeakng-loader phonemizer-fork transformers torch` (torch de CPU). Em `SOM_MODELOS`: `model.onnx` e `vocab.json` de `onnx-community/wav2vec2-lv-60-espeak-cv-ft-ONNX`; em `xlsr/`, os arquivos de `facebook/wav2vec2-xlsr-53-espeak-cv-ft`. São 1,3 GB cada; não vão ao repositório.
