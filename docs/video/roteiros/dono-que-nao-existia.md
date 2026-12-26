# "O homem que vendeu um pedaço do Pará e nunca existiu" (25/12/2026: aguarda o editor, nada produzido)
**Guardado em 26/12/2026, fora da produção:** não protege o produtor nem mostra o especialista resolvendo.
Caso histórico (`FORMATO_CASO_HISTORICO.md`). Cerca de 58 s, uma voz só. **Versão 4**, no padrão de `PADRAO_PISO.md`, depois de dois leitores de fora.

![Quatro quadros de estilo](img/dono-que-nao-existia-folha.jpg)

| s | Cor | Narração | O que aparece |
|---|---|---|---|
| 0 | laranja | Este homem vendeu, no Pará, terras quase do tamanho de Portugal. | O terno vazio entrega a escritura; o comprador sorri e paga |
| 4 | laranja | E ninguém nunca viu o rosto dele. | Chegamos perto: entre a gola e o chapéu, só céu |
| 6,5 | verde | O nome dele é Carlos Medeiros. Tem fazendas em 83 municípios. | Vista de cima: a sombra do chapéu cobre o Pará, município por município |
| 11 | verde | Madeireiro compra. Fazendeiro compra. | Duas mãos agarram pedaços do mapa |
| 14 | ocre | Na hora de assinar, o Carlos não aparece. Manda outro no lugar. | Cadeira vazia enorme; um sujeito suado assina |
| 18,5 | ocre | Na hora de falar com o juiz, o Carlos não aparece. Manda advogado. | A mesma cadeira, vazia, maior; o juiz olha para nós |
| 23 | cinza | Um dia, investigadores procuram os antigos donos de uma floresta derrubada. | A investigadora, pequena, num mar de tocos |
| 27,5 | azul | Carlos Medeiros. | Noite, luminária: o dedo para no nome |
| 29 | azul | Procuram os donos de outra terra. Carlos Medeiros. | Segunda pasta bate na mesa |
| 32 | azul | Mais uma. Carlos Medeiros. | Terceira pasta; ela arregala os olhos |
| 34,5 | branco | A polícia sai atrás dele. Nem os advogados dele sabem onde ele está. | Corredor branco; porta aberta, quarto vazio |
| 39,5 | vermelho | Porque o Carlos nunca existiu. | Silêncio de um segundo. O terno desaba; atrás, quatro sombras que o seguravam |
| 43 | vermelho | Mas tinha CPF. Tinha identidade. Tinha endereço. | Cada documento cai com a foto em branco |
| 46 | vermelho | Uma quadrilha inventou o Carlos para vender terra do governo. | As quatro sombras repartem o dinheiro |
| 50 | cinza | Quem comprou descobre que não é dono de nada. | O comprador da 1ª cena; a escritura vira pó na mão dele |
| 53,5 | laranja | E o Carlos nunca foi preso. | Algema fechada em volta de uma manga vazia |
| 55,5 | laranja | Não dá para prender quem não nasceu. | A manga escorrega e cai. O chapéu sai voando pelo céu laranja. Corta |

**Título:** O homem que vendeu um pedaço do Pará e nunca existiu
**Descrição:** Caso real. Fontes: Incra e ((o))eco. Eu sou Wan Anderson Pelicioni, advogado (OAB/__ nº ____). Eu narro e assino; os desenhos são ilustração.
**Comentário fixado (escrito por ele):** O que entregou o Carlos foi a lista de quem já tinha sido dono daquela terra. Na sua região já apareceu dono de papel?

## De onde vem cada fato
- **Incra, "Retratos de Grilagem"** (acervo.socioambiental.org, t1d00122.pdf): imóveis em 83 municípios, cerca de 9 milhões de hectares "vendidas por Carlos Medeiros a dezenas de terceiros"; "jamais foi localizado, nem mesmo pela polícia ou por seus próprios advogados"; "pessoa fictícia"; terras públicas; a quadrilha. Portugal tem cerca de 9,2 milhões de hectares, por isso "quase".
- **((o))eco, "O latifundiário fantasma", 10/09/2007** (oeco.org.br/reportagens/2060-oeco_24013): CPF, identidade e endereço; madeireiros e pecuaristas; procuradores; o juiz; a mata na região de Santarém; o nome nas cadeias de donos; a retirada dos títulos.
- **Divergência:** ((o))eco fala em 12 milhões de hectares. Usamos o número menor, do Incra.
- **Não sabemos** como está o caso hoje. O texto não afirma. Não citar nome de pessoa viva; Carlos Medeiros é nome inventado, e pode haver gente com o mesmo nome.

## Conferência
| Item | Resultado |
|---|---|
| Regra 1, tema que se vê | sim: terra |
| Regra 2, 1ª frase sem termo de lei | sim |
| Parece conselho ou explicação da lei? | não, no `checar_persona.py` e para o leitor de fora ("soa como reportagem ou caso policial") |
| Opcionais usados | pergunta que volta ("E o Carlos?"), contradição na 1ª imagem, última frase que muda o sentido |

**Régua do piso (`conferir_piso.py`):** 8 de 8 no texto; a parte de imagem só se mede no vídeo pronto.

**Leitores simulados (IA, não público):**
- Versão 1: travou no processo sumido de 1981 (saiu), achou "procurador" ambíguo (virou "manda outro no lugar") e pediu quem estava por trás (entrou).
- Versão 3: sairia em "chegam a uma mata na região de Santarém", porque a história do Carlos parava. O trecho caiu de 11 para 5 segundos. "Perdem até o papel" não se entendia; virou "descobre que não é dono de nada". Mandaria para quem está comprando terra.
- **A versão 4 não passou por leitor novo.**

**Ponto fraco:** os dois desconfiaram cedo de que o Carlos não existia. A surpresa agora vem depois da revelação: ele tinha CPF, identidade e endereço.
