# Equipe de agentes: funções úteis e desenho coerente

> **Detalhe de `BASE.md`** (26/12/2026). Se os dois discordarem, vale a base.


Pedido do editor (24/12/2026): dar aos agentes funções realmente úteis e manter o mesmo padrão em todos os desenhos do vídeo.

**De onde vem:** leitura dos manuais internos de animação do editor (uma função por sessão; um personagem mestre, feito uma vez e usado sempre) e dos papéis de produtor de imagens e de revisor final da skill `impeccable` (`.claude/skills/impeccable/reference/`). Não havia um guia único de agentes; este arquivo reúne o que serve.

**Auditor de roteiro (26/12/2026):** segue a seção 14B da `BASE.md`. Lê a base inteira, responde às 8 perguntas com a frase que prova, e a ferramenta `auditar_historia.py` dá o veredito.

## 7 regras
1. **Um mestre por personagem.** Uma ficha aprovada antes de qualquer pose. Toda pose usa a ficha como referência. Ninguém cria outra versão.
2. **Contrato único.** Um arquivo com história, tempos, nomes dos desenhos, dono de cada um, estilo e erros que não voltam. Tempo e áudio congelados antes de começar.
3. **Uma função, uma entrega, um dono.** Dois agentes não mexem no mesmo arquivo. Quem depende de desenho começa com substituto.
4. **Quem produz não redesenha.** Pose nova, sim; rosto, roupa, traço e luz novos, não. Errou duas vezes: entrega a melhor e avisa.
5. **Quem faz não aprova.** O guardião do padrão não desenha: compara com a ficha, lado a lado e por medida, e dá um veredito.
6. **Vocabulário fechado.** Desenho: BATE, ADAPTAÇÃO ACEITÁVEL ou FOGE. Vídeo: APROVA, CORRIGIR ou REFAZER. No máximo 8 correções, da mais grave para a menos grave.
7. **Segunda volta só confere.** Cada correção é "resolvida", "em parte" ou "não resolvida", pelo que se vê, não pelo que o agente disse. Sem lista nova.

**Portão do som (25/12/2026):** nenhuma onda começa sem a narração inteira aprovada no crivo de pronúncia (`tools/video/auditoria-som/`). Som errado depois do render obriga a refazer bocas e tempos.

## As funções, em três ondas
| Onda | Função | Entrega | Não faz |
|---|---|---|---|
| 0 | **Diretor** (sessão principal) | contrato, tempos, fichas mestras | não solta a equipe sem isso pronto |
| 1 | Desenhista, um por personagem | poses e pontos da boca | não muda a ficha |
| 1 | Cenarista | cenários, objetos e papéis | não põe gente |
| 1 | Som | voz, trilha, efeitos e mixagem | não muda os tempos |
| 1 | Composição | legenda, notas, capa e crivo | não mexe na cena |
| 2 | **Guardião do padrão** | matriz com veredito por desenho | não desenha nem corrige |
| 2 | Animador, um por bloco da história | cenas e prévia | não gera personagem |
| 3 | **Continuísta** | falhas entre um plano e o outro: lado, escala, luz, objeto na mão, roupa | não julga gosto |
| 3 | **Espectador** | reconta a história só pelas imagens, sem o roteiro | não vê o roteiro antes |
| 3 | **Revisor final** | veredito e até 8 correções | não aprova o que não olhou |

**Ordem:** a onda 2 só monta com desenho que o guardião não reprovou. Muito agente ao mesmo tempo não acelera se todos esperam pelo mesmo desenho.

## O que o guardião mede
- espessura do contorno dividida pela altura da cabeça;
- cor de pele, roupa e chapéu contra a ficha;
- lado da luz;
- área chapada contra área com degradê;
- e olha de perto: "parece de outro desenhista" reprova.

## Movimento desenhado em fases (aprovado pelo editor em 24/12/2026: "ficou bem melhor mesmo, vale a pena")
Ação de corpo inteiro (andar, correr, gesto importante) sai em **8 desenhos**, não em 2 poses balançando. O método vem do `agent-sprite-forge`; aqui é feito com o Codex, sem custo.
1. O desenho aprovado vai como referência em toda geração. Cada fase é descrita por inteiro (qual pé apoia, onde está cada mão).
2. Uma escala só. Alinhar pelo quadril ou pelo cinto e pelo chão, nunca pela caixa do recorte.
3. Gesto tem antecipação, passa do ponto e assenta. Andar: 3 quadros por fase. Corrida: 2.
4. O passo sonoro acompanha a fase de contato.
5. A comparação vai ao editor **em vídeo**, lado a lado, nunca em imagem parada.
Contrato e montagem: `tools/video/blender-cenas/surdo/mov/`. Prontos para reutilizar: `tools/video/biblioteca/movimentos/`.

## Tempo medido (24/12/2026)
| Etapa | Terra pisada, sem equipe | Surdo, com 10 agentes |
|---|---|---|
| Aprovação até o começo do render final | 24 min | 21 min |
| Render final | 54 min, 2.227 quadros (1,5 s por quadro) | 57 min, 1.431 quadros (2,4 s por quadro) |
| Aprovação até a primeira entrega | 90 min (92 s e 58 s) | 107 min (59,6 s), com a prévia e a troca dos 3 movimentos no meio |
| Correção depois de ver a entrega | mais 58 min | a medir |

Conclusão: a equipe não encurtou a produção. O gargalo é o render, que usa os mesmos 4 processadores, e escrever o contrato e conferir o trabalho de todos também gasta tempo. O ganho a confirmar é de qualidade: menos volta depois da entrega. Próxima vez: equipe menor (desenho, cenas, revisores) e movimentos prontos antes do render final.

### Espantalho do banco (24/12/2026), com 6 agentes
| Etapa | Tempo |
|---|---|
| Liberação até a prévia completa com som (inclui refazer o cenário) | 35 min |
| Auditoria, consertos e segunda volta, com o render já andando | 12 min |
| Render final, 1.542 quadros, 4 falas em paralelo (1,9 s por quadro) | 49 min |
| **Liberação até o vídeo final** | **88 min** (surdo: 107 min, mais 78 de correção) |

### O caseiro era o dono (28/12/2026), sem equipe na produção e com 6 leitores na auditoria
| Etapa | Tempo |
|---|---|
| Aprovação até a primeira versão inteira | cerca de 45 min |
| Auditoria e consertos, duas voltas | cerca de 15 min |

O palco em camadas (`tools/video/palco/em-pe/`) tirou o render do caminho: o gargalo virou o desenho e a voz.

**O que funcionou e fica:** 2 desenhistas, 2 animadores e 2 auditores; cenário e tempos prontos antes de soltar os animadores; auditoria na prévia pequena; render das cenas aprovadas enquanto as outras são consertadas.

## Auditoria de coerência entre quadros (pedido do editor, 24/12/2026)
Obrigatória antes de entregar qualquer animação. No vídeo do surdo, a revisão por folhas soltas aprovou o que quatro auditores de fora reprovaram: 30 achados, mais de dez visíveis para o público.
1. **Auditor não produziu nada do vídeo**, não recebe a opinião de quem fez e cuida de no máximo 15 segundos. Pedido pronto: `tools/video/blender-cenas/surdo/aud/PEDIDO.md`; ferramentas `folha.py` (quadros seguidos, com recorte) e `mede.py` (saltos de imagem, câmera e luz).
2. Olha quadros **seguidos**, não amostras, e compara também um plano com o vizinho: roupa, objeto na mão, lado da tela, quem está presente, altura do personagem, mesa.
3. Cada achado vai para o dono da cena. Só se renderiza de novo o que mudou.
4. Os mesmos auditores conferem a versão corrigida: RESOLVIDO, EM PARTE ou NÃO, e dizem se o conserto criou defeito novo.
5. **Erros que mais apareceram, para evitar já na produção:** objeto que muda de cara entre poses (papel, prancheta); troca seca entre dois desenhos; personagem que muda de lado ou de altura no corte; cenário espelhado que repete o sol; pé que patina; deformação por malha em paletó; quem está presente some no plano seguinte.
