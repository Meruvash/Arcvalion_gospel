---
name: roteiro
description: Escreve e confere roteiro de vídeo curto com história para o agro (Shorts e Reels, 25 a 40 s) pelo que segura o público nos vídeos da Jenny Hoyos — quadro zero, pergunta que se repete e piora, alguém duvidando em cena, placar na tela e corte seco na resposta. Use quando pedirem "roteiro", "gancho", "ideia de vídeo", "melhorar a retenção", "roteiro da Jenny" ou antes de produzir qualquer vídeo com história.
---

**Primeiro leia `docs/video/BASE.md`.** Ela vale acima desta skill: tempo de 25 a 40 s, molde "Você sabia", nota de auditoria e assinatura falada caíram (seção 15). Todo roteiro passa por `python3 tools/video/consultar_base.py`. **História com vilão passa também pela auditoria da seção 14B** (`tools/video/auditar_historia.py`): dois auditores que leram a base inteira, 8 perguntas, corte 7.

# Roteiro que segura

Base: 46 vídeos da Jenny assistidos e com ficha (`docs/video/pesquisa-jenny/`), 84 primeiros quadros (`docs/video/GANCHO.md`) e o nosso placar (`docs/video/PLACAR.md`). Vale acima de `FORMULA_ROTEIRO.md` e do tempo de 50 a 62 s para vídeo **com história**.

## Antes de tudo: o piso
`docs/video/PADRAO_PISO.md` vale acima de tudo aqui: 5 regras de roteiro, 5 de imagem e a régua `conferir_piso.py`. Roteiro reprovado nela não vai ao editor.

## Regra e opcional do tema
Leia `docs/video/REGRA_OU_OPCIONAL.md`; ele vale acima do resto desta skill. **Só barram a ideia:** (1) tema que qualquer um entende e vê (terra, casa, vizinho, herança), nunca crédito, norma ou papel; (2) 1ª frase com alguém fazendo ou perdendo algo que se vê, sem termo de lei. Aposta nº 1: briga por dentro, lei como virada, título em pergunta útil. Os passos 3, 4 e 5 e as medidas abaixo são cardápio: escolha um ou dois; nota do conferidor não aprova nem reprova. Nenhum vídeo é produzido sem o OK do editor.

**O Dr. Pelicioni age na história e resolve;** não explica lei nem aconselha quem assiste (`docs/video/FORMATO_CASO_HISTORICO.md`).

## Ordem (não pule)
1. **Tema:** terra ou bem em risco por causa de alguém conhecido (vizinho, irmão, comprador, gerente). No nosso placar, esse grupo rendeu cerca de 8 vezes mais que banco e papel. Cruze com `TESES_RENTAVEIS.md`.
2. **Quadro zero:** desenhe antes do texto. O crime ou o resultado já acontecendo, duas pessoas grandes, contradição que se entende sem som.
3. **A pergunta que se repete:** uma frase de até 4 palavras que cabe em 3 ou 4 rodadas ("Assina aqui?"). Opcional.
4. **O que piora a cada rodada:** algo que se vê sumindo, quebrando ou crescendo, com placar de ícones no alto.
5. **O segredo:** o que nós vemos e a vítima não vê, claro até os 6 s.
6. **A virada:** o Dr. Pelicioni quebra a rodada com uma frase da lei. Sem ele, não se resolve.
7. **O fim:** a mesma pergunta cai em quem tentou enganar. Corta na resposta, em até 3 s. Sem despedida, sem "me segue" falado: o aviso de procurar advogado vai escrito na tela, durante a última graça.
8. **Só então** escreva as falas e rode a conferência.

## Medidas
| Item | Alvo |
|---|---|
| Duração | 25 a 40 s em cena falada pelos personagens; história narrada pode ir a 75 a 105 s (no Zelva a duração não separou fortes de fracos). O conferidor só mede o primeiro tipo |
| 1ª frase | entendida de uma vez, sem limite de palavras |
| 2ª pessoa fala | até 3 s |
| Narrador | até um terço das palavras |
| Pergunta repetida | 3 vezes ou mais, a última com outra pessoa |
| Problema novo | nenhum trecho de mais de 6 s sem ele |
| Fala da lei | até 12 palavras; condição e artigo na tela ou na legenda |
| Depois da resposta | até 3 s |

`python3 tools/video/conferir_roteiro.py roteiro.json` mede tudo isso.

## O que não fazer (erros nossos já vistos)
- Abrir com personagem pequeno, parado ou ainda entrando em cena (espantalho, pausa v1).
- Narrador explicando a situação antes de algo acontecer.
- Lista de requisitos no meio. Um requisito vira obstáculo ou vai para a legenda.
- Fechar com 8 a 10 s de recado do advogado: é onde a história já acabou.
- Reaproveitar a embalagem de um vídeo que deu certo trocando só o tema.
- Gancho forte com meio parado: o J74 e o J67 têm ótimos ganchos e caíram.

## Limites que continuam
Proteger o produtor; graça só em quem engana; lei lida na fonte; Dr. Pelicioni nunca engana ninguém nem promete resultado; teste de compreensão por leitor de fora. Copie o mecanismo da Jenny, nunca a cena.

## Entrega ao editor
Quadro zero desenhado, roteiro em tabela com tempo, resultado da conferência e o que ficou fora do alvo. Depois de postado, a distribuição (visualizações na mesma idade) decide se a regra fica; não pedir retenção a ele.
