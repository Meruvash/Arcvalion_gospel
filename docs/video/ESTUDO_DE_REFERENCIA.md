# Como estudar uma referência (regra do editor, 24/12/2026)

**O erro que criou a regra:** na pesquisa da Jenny Hoyos, os roteiros estavam baixados, mas foram transformados em números antes de serem lidos. Os vídeos não foram assistidos, só o primeiro quadro. Dali saíram regras, um motor de ideias e quatro roteiros ruins.

## Ordem obrigatória
1. **Reunir:** texto completo e vídeo. Faltou um dos dois? Pare e avise o editor.
2. **Ler e assistir:** uma ficha por vídeo, fala por fala, com o que aparece na tela.
3. **Escrever o padrão:** cada um com 3 trechos ou mais, de vídeos diferentes, e pelo menos 1 vídeo que o contraria, se houver.
4. **Conferir com números.** Número confirma ou derruba o que foi lido. Não substitui a leitura.
5. **Escrever o roteiro** apontando, em cada fala, qual padrão ela usa. Antes do editor, comparar lado a lado com um roteiro da referência.

## Ficha (um arquivo .md por vídeo, em `fichas/`)
```
# Título
id: ...
assistido: sim
lido inteiro: sim
## Fala por fala
| Tempo | Fala (original) | O que aparece | O que a fala faz | O que ensina |
## O que prende
## O que a pessoa leva embora
## O que não funciona
```

## Trava
`python3 tools/video/checar_estudo_referencia.py <pasta>` exige: 10 fichas ou mais, todas lidas e assistidas, com pelo menos 5 falas analisadas; e `PADROES.md` com 3 fichas citadas em cada padrão. Sem passar, não se escreve roteiro com base no estudo. A trava confere se o trabalho existe, não se ficou bom: isso se vê na comparação do passo 5.
