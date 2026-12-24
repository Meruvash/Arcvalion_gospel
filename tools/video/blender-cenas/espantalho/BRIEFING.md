# CONTRATO: "E se o gerente do banco jurasse que choveu?" (espantalho do banco)
Vídeo vertical 1080x1920, 24 qps, 1542 quadros (64,25 s). Desenho animado: recortes a nanquim sobre cenário em guache, montados no Blender. Pasta de trabalho, só ela: /tmp/claude-0/s/635884587547/scratchpad/espantalho (W; dê `cd` nela em todo comando). A pasta ../surdo é do vídeo anterior: só leitura, serve de exemplo (cena_a.py, cena_c.py, cena_d.py).
Áudio e tempos CONGELADOS em `tempo.json` (por fala: quem, texto, ini, n quadros, fala_s) e `falas_t.json` (segundo de cada palavra). Ninguém muda tempo.json, base.py, comum.py, campo.py, r.sh, bocas.py.

## História (o número é o da fala)
1 NARR: E se a seca levasse a sua safra, e o gerente do banco jurasse que choveu? | 2 PROD: Perdi tudo na seca! Preciso de mais prazo: alongar a dívida. | 3 GER: Que seca? Choveu. | 4 PROD: Choveu onde? | 5 GER: Foi uma chuva discreta. | 6 NARR: Dar prazo cortava o bônus do gerente. O produtor levou foto: negado. E a dívida vencia sexta. | 7 NARR: De noite, o gerente foi procurar safra escondida (+0,5 s: a luz da casa acende, ele congela) | 8 PROD: Ué. Eu não tenho espantalho. | 9 GER: Tem, sim. | 10 DR: Choveu aqui? | 11 GER: Muito! | 12 DR: Quando? | 13 GER: Agora há pouco! (depois 2,4 s SEM FALA: devagar, tira um regador de trás e se molha) | 15 DR: E a safra, cadê? | 16 GER: A chuva levou! | 17 DR: Então a safra se perdeu. E a agrônoma já mediu a lavoura. | 18 GER: Mas quem decide sou eu! | 19 DR: Não é, não. O STJ já decidiu: alongar a dívida rural é direito do produtor, não favor do banco. | 20 GER: Qualquer produtor? | 21 DR: O que prova a perda e mostra que consegue pagar no prazo novo. | 22 NARR: E o prazo novo saiu antes de sexta. | 23 DR (para a câmera): Perdeu a safra? Faz o laudo, pede o alongamento por escrito antes de vencer e procura um advogado. | 24 GER: Socorro! Tá chovendo! | 25 PROD: É uma chuva discreta. (não existe fala 14)

## Fichas mestras (o rosto e a roupa NÃO mudam)
- Gerente `img/f_ge.png`: baixinho gorducho, nariz pequeno, cabelo ralo penteado por cima, terno azul-marinho, gravata vermelha, crachá branco EM BRANCO.
- Gerente espantalho `img/f_es.png` (já recortado em tx/f_es.png): o mesmo homem preso na cruz de madeira, chapéu de palha, palha saindo da gola e das mangas, remendo amarelo na barriga, manga esquerda enganchada na ponta da travessa.
- Produtor `img/f_do.png`: velho, bigode branco, chapéu de palha, camisa xadrez roxa, jeans.
- Dr. Pelicioni `img/f_dr.png`: óculos, barba, paletó marrom xadrez, colete, gravata azul. O rosto não pode mudar nada.
- Agrônoma `img/f_ag.png`: rabo de cavalo cacheado, boné bege, colete, camisa cáqui, prancheta.
- Alturas na cena (m): gerente 1,62; espantalho 1,75 até a ponta do pau; produtor 1,75; Dr. 1,80; agrônoma 1,68.
- Guarda-chuva: SEMPRE o mesmo, vermelho-vivo, cabo curvo de madeira.

## Estilo
Personagem e objeto: cartum 2D a nanquim, contorno preto forte, cor chapada, luz quente pela esquerda. Cenário: guache rico, SEM contorno preto. Cores vivas.
NÃO podem voltar: imagem parada ou chapada; câmera girando em volta de recorte de corpo inteiro; objeto ou mato atravessando ou tapando o personagem; personagem cortado voando; cenário vazio; mão ou rosto deformado; figura colada sem sombra; objeto que muda de cara entre poses; troca seca entre dois desenhos; personagem que troca de lado ou de altura no corte; roupa que não combina com a profissão; alguém presente que some no plano seguinte. Todo movimento tem função. Um movimento importante por vez.

## Desenhos (tx/NOME.png)
**DESENHO A (gerente)**, ref img/f_ge.png ou img/f_es.png:
- ge_guarda: corpo inteiro, debochado, segurando o guarda-chuva vermelho ABERTO sobre a cabeça; guarda-chuva inteiro na imagem. FALA (3, 5) e fala 1.
- ge_cofre: cintura pra cima, abraçando um saco de dinheiro sem texto, sorriso guloso.
- ge_carimbo: cintura, braço descendo um carimbo grande de madeira.
- ge_ponta_0 a ge_ponta_3: corpo inteiro de perfil 3/4 indo para a DIREITA na ponta dos pés, lanterna na mão, 4 fases do passo (mesma escala, mesma tela).
- ge_congela: corpo inteiro de frente, braços abertos em T, olhos arregalados, lanterna caindo da mão, manga enganchada na ponta de uma cruz de madeira velha atrás dele.
- f_es é a pose da FALA 9, 11, 13 (já existe: só fazer os pontos da boca).
- es_rega_1 a es_rega_5 (mesma tela e escala do f_es; só o braço da ESQUERDA da imagem muda; o outro fica enganchado): 1 braço some atrás das costas, olhos para o lado; 2 traz um regador de lata cinza-azulado para a frente; 3 regador erguido acima do chapéu; 4 água caindo no chapéu e no rosto, olhos fechados; 5 terno molhado pingando, regador na mão abaixada, sorriso amarelo.
- es_molhado: = fase 5 com cara de orgulho. FALA (16).
- es_brada: molhado, sobrancelha brava, peito estufado, braço solto apontando para si. FALA (18).
- es_medo: molhado, olhos grandes, ombros encolhidos. FALA (17 reação e 20).
- es_chuva: encharcado, chapéu murcho, apavorado, olhando para cima. FALA (24).
**DESENHO B (os outros)**:
- do_seca: produtor da cintura pra cima, mostrando na mão um pé de milho seco, aflito. FALA (2).
- do_onde: cintura, olhando para o céu com a mão na testa e a outra aberta, desconfiado. FALA (4).
- do_foto: cintura, estendendo uma FOTO de papel em branco (retângulo branco com margem) com as duas mãos.
- do_ue: corpo inteiro, coçando a cabeça por baixo do chapéu, intrigado, virado para a DIREITA. FALA (8).
- do_entrega: cintura, entregando com as duas mãos uma pasta parda aberta com folhas em branco, firme e orgulhoso (21).
- do_gchuva: corpo inteiro, andando para a DIREITA, seco e contente debaixo do guarda-chuva vermelho (ref também tx/ge_guarda.png quando existir), sorriso de canto. FALA (25).
- ag_mede: agrônoma agachada, corpo inteiro, medindo um pé de milho seco com trena.
- ag_laudo: cintura, segurando de frente uma prancheta com folha EM BRANCO bem visível, séria.
- dr_olha: Dr. corpo inteiro, de 3/4 virado para a DIREITA, mãos nas costas, olhando calmo um pouco para cima. FALA (10, 12, 15, 17).
- dr_dedo: Dr. da cintura pra cima, 3/4 para a DIREITA, indicador erguido com calma. FALA (19).
- dr_abre: Dr. da cintura pra cima, 3/4 para a DIREITA, palma aberta apontando para o lado. FALA (21).
- dr_final: Dr. da cintura pra cima, de FRENTE para a câmera, uma mão no bolso, outra aberta. FALA (23).
**DIRETOR**: cenários w_seca, w_secanoite, w_chaoseco, w_agencia; objetos n_milhoseco, n_mesabanco; papéis p_foto (foto da lavoura seca), p_foto_n (a mesma com NEGADO), p_laudo, p_prazo (NOVO PRAZO), p_cal_qua, p_cal_qui, p_cal_sex (folhinhas); c_gotona, c_chuva; som, legenda, capa.

## Cenas
Campo único: `exec(open("campo.py").read())` depois do comum.py dá `campo(hora)` ("dia", "noite", "chuva"): cenário, chão rachado, milho seco e casa SEMPRE iguais. Posições fixas do confronto (falas 8 a 25): espantalho em x=+0.55, y=0.6; Dr. em x=-0.60, y=0.1; produtor à esquerda e atrás do Dr. (x=-1.35, y=0.9); agrônoma atrás, medindo, entre os dois (x=-0.15, y=3.0). Quem fala em primeiro plano olha para o outro.
- **CENAS A** (cena_a.py): falas 1 a 9, 22, 24, 25. **CENAS B** (cena_b.py): falas 10 a 21 e 23.
- 1: produtor pequeno no meio da lavoura morta; a câmera acha o gerente de guarda-chuva aberto no sol. 5: o guarda-chuva solta poeira. 6: três ideias, um plano cada: saco de dinheiro escorrega dos braços (bônus); foto e carimbo NEGADO; folhinha QUARTA vira e SEXTA ameaça. 7: lanterna na lavoura; a janela acende; ele congela. 8: de manhã, produtor e espantalho no mesmo quadro. 22: folhinha QUINTA e carimbo NOVO PRAZO. 24: trovão e chuva de verdade, ele preso. 25: o produtor passa seco com o guarda-chuva; o gerente encharcado atrás.
- 13: a pausa do regador é a piada principal: um plano só, câmera quase parada, fase por fase, sem pressa. 17: no "agrônoma" aparece ela com o laudo; o espantalho percebe o que falou. 21: o produtor entrega a pasta.

## Ferramentas
- Desenho (Codex pela conta do ChatGPT, já logado; NUNCA chave de API): `./genk.sh NOME "prompt em inglês" img/REF1.png ...` em fundo verde (sem nada verde no desenho). 1 a 2 min cada; no máximo 3 suas ao mesmo tempo, em segundo plano com log. Refazer: apague img/NOME.png. `python3 corta.py NOME` recorta para tx/NOME.png. Poses que se revezam (es_rega_*, ge_ponta_*) têm de sair na MESMA tela e escala: alinhe pelo pau da cruz ou pelo quadril e grave no mesmo tamanho.
- Boca: quem FALA é desenhado de BOCA FECHADA. Grave `pontos_A.json` ou `pontos_B.json` = {"nome": [[canto esq x,y],[canto dir x,y],[meio do lábio x,y],[[olho cx,cy,meia_largura],...]]} em pixels de tx/NOME.png; confira com `python3 bocas.py NOME` (grava f.jpg: copie logo para outro nome) e gere com `python3 bocas.py tudo NOME`.
- Cena: 1ª linha `exec(open("comum.py").read())`, `@pl(fala,t0,t1)` por plano (segundos dentro da fala; t1=9 = até o fim), última linha `principal()`. `Fala(nome,altura,pos,fala,t0)` mexe a boca. Desenho que falta entra com substituto e a linha FALTA: monte com ele e refaça depois.
- Prévia: `./r.sh cena_X.py am_X t5 t6` (5 quadros por plano, pequena) ou sem t (todos). Folha: `python3 folha.py am_X folha_X.jpg`. Para refazer, apague os PNG da fala em am_X. São 4 núcleos para todos: nunca faça o render final.
- Legenda ocupa y de 1440 a 1650 px; nota de lei, y de 90 a 330: sem rosto e sem texto aí. Rosto entre y 380 e 1100.

## Regras
Só os SEUS arquivos. Nada de git, nada fora de W, nada de serviço pago, nada de Higgsfield, nenhum nome nem dado pessoal em prompt. Só pare processos que você iniciou. Comando de até 100 s; o que demora vai em segundo plano. OLHE com a ferramenta Read tudo o que fez: 5 dedos, rosto igual à ficha, sem corte, sem sobra verde. Refaça até 2 vezes. Relatório final de até 150 palavras: o que ficou pronto, o que não ficou bom.

## Adendo do diretor (cenário pronto)
- `campo.py` está pronto e testado (veja `folha_t.jpg` e o uso em `cena_teste.py`): `L=campo("dia"|"noite"|"chuva")`; por quadro, `venta(L,q)`; chuva: `ch=chuva()` e `cai(ch,q)`. Não mude o arquivo; se faltar algo, faça na sua cena.
- Tom dos personagens: dia (1,1,1); noite tom=(.58,.60,.95); chuva tom=(.74,.78,.92).
- Janela da casa na noite: a pintura já tem a janela acesa; para a virada, cubra-a com um retângulo escuro até a hora do acender e some um clarão quente.
- Referência de plano aberto: cam(V(-.1,-4.6,1.3),V(0,.5,1.05),36). Planos de fala: do peito para cima, rosto grande.
