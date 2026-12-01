"""Roteiro "Todas as vezes que o diabo achou que tinha vencido": as 5 big ideas num vídeo só, no padrão matemático.
Gera docs/video/roteiros/todas-as-vezes-que-o-diabo-achou-que-venceu.json (lido pelo auditar_longo.py) e o .md legível.
Versão 3 (01/12/2026): abre com a cena do alto do templo, sem a série de perguntas. Versão 2: ganchos e loops abertos e fechados (metas L20 a L26) e profundidade da lição "O Diabo existe?"
(meta L19; trechos de conteudo/discipulado/o-diabo-existe/aluno.md).
Citações: NTLH, lidas no BibleGateway em 01/12/2026 e conferidas por conferir_ntlh.py."""
import json, os
B = []
def b(rodada, marcas, narr='', cit=(), pausa=0.6, imagem='', abre=(), fecha=()):
    B.append(dict(rodada=rodada, marcas=list(marcas), narr=narr, cit=[list(c) for c in cit], pausa=pausa, imagem=imagem,
                  abre=list(abre), fecha=list(fecha)))
LOOPS = {
    'versiculo': dict(tipo='gancho', pergunta='Que versículo o diabo pulou?'),
    'acusador':  dict(tipo='gancho', pergunta='Por que a Bíblia chama ele de acusador?'),
    'pensar':    dict(tipo='gancho', pergunta='O que ele quer que você pense de você?'),
    'quantas':   dict(tipo='gancho', pergunta='Quantas vezes pareceu que ele tinha vencido?'),
    'calcanhar': dict(tipo='longo',  pergunta='Um calcanhar ferido e uma cabeça esmagada: quando?'),
    'licenca':   dict(tipo='longo',  pergunta='"Licença": onde essa palavra volta?'),
    'davi':      dict(tipo='micro',  pergunta='O rei vai pôr a culpa em quem?'),
    'roupas':    dict(tipo='micro',  pergunta='As roupas estavam sujas mesmo. E agora?'),
    'crianca':   dict(tipo='micro',  pergunta='A criança vai escapar?'),
    'pao':       dict(tipo='micro',  pergunta='Com fome de quarenta dias, Jesus vai fazer o pão?'),
    'mesa':      dict(tipo='medio',  pergunta='Quem, naquela mesa, não voltaria?'),
    'sem_perdao': dict(tipo='micro', pergunta='Existe mesmo um pecado sem perdão? E eu cometi?'),
    'furioso':   dict(tipo='micro',  pergunta='E onde está o acusador agora?'),
}
# ---------- abertura em cena (regra do editor, 01/12/2026: "começa o vídeo sempre por uma cena interessante")
b(None, ['gancho', 'cena'], '', [('Mateus 4:6', 'Deus mandará que os seus anjos cuidem de você. Eles vão segurá-lo com as suas mãos, para que nem mesmo os seus pés sejam feridos nas pedras.', 'acusador')], pausa=0.6,
  imagem='Abre no alto do templo, vento forte, a cidade lá embaixo. Uma sombra (nunca um rosto) ao lado de Jesus, segurando um rolo; a mão tapa a linha de baixo.', abre=['versiculo'])
b(None, ['gancho'], 'O diabo citando a Bíblia para Jesus. E parando um versículo antes da parte que fala em esmagar cobras.', pausa=0.6,
  imagem='Close do rolo; a mão escura cobre o versículo seguinte.')
b(None, ['gancho', 'promessa'], 'Não foi a primeira vez que pareceu que ele ia vencer. A Bíblia o chama de acusador, e ele tem um jeito de falar com você também. Hoje, você vai ver todas essas vezes.', pausa=0.8,
  imagem='Silhuetas rápidas: a árvore, Jó nas cinzas, a cruz. Título: "TODAS AS VEZES QUE ELE ACHOU QUE TINHA VENCIDO".', abre=['acusador', 'pensar', 'quantas'])
# ---------- rodada 1: o jardim
b(1, ['rodada_inicio'], 'Primeira vez: um jardim. A cobra faz uma pergunta.', [('Gênesis 3:1', 'É verdade que Deus mandou que vocês não comessem as frutas de nenhuma árvore do jardim?', 'cobra')], imagem='Éden pintado; a cobra enrolada na árvore.')
b(1, ['vitoria_aparente'], 'Depois, uma mentira.', [('Gênesis 3:4', 'Vocês não morrerão coisa nenhuma!', 'cobra')], pausa=0.3, imagem='A fruta na mão de Eva; Adão ao lado.')
b(1, [], 'Eles comeram. Parecia vitória.', pausa=0.8, imagem='A cobra se afasta, satisfeita.')
b(1, ['virada'], 'Mas ali mesmo, Deus fez uma promessa à cobra.', [('Gênesis 3:15', 'Esta esmagará a sua cabeça, e você picará o calcanhar da descendência dela.', 'deus')], imagem='Luz forte sobre o jardim; a cobra recua.', abre=['calcanhar'])
b(1, ['re_gancho'], 'Guarde isto: um calcanhar ferido e uma cabeça esmagada. No fim da Bíblia, Apocalipse diz quem era a cobra.', [('Apocalipse 12:9', 'Ele é aquela velha cobra, chamada Diabo ou Satanás', 'narrador')], imagem='Cartela "Gênesis 3:15" ligada por uma linha a "Apocalipse 12:9".')
# ---------- rodada 2: Jó (antes de Davi, para o loop do acusador fechar cedo)
b(2, ['rodada_inicio'], 'Segunda vez: diante do próprio Deus.', [('Jó 1:8', 'Você notou o meu servo Jó? No mundo inteiro não há ninguém tão bom e honesto como ele.', 'deus')], imagem='Corte celestial em luz; uma sombra entre os anjos.')
b(2, [], 'E aqui ele faz o que faz um acusador: põe em dúvida o motivo de quem ama a Deus.', [('Jó 1:9', 'Será que não é por interesse próprio que Jó te teme?', 'acusador')], imagem='A sombra fala, apontando para Jó lá embaixo; nenhum rosto.', fecha=['acusador'])
b(2, [], 'Mas repare na resposta de Deus.', [('Jó 1:12', 'Faça o que quiser com tudo o que Jó tem, mas não faça nenhum mal a ele mesmo.', 'deus')], pausa=0.4, imagem='Uma linha de luz no chão que a sombra não atravessa.')
b(2, ['vitoria_aparente'], 'Num só dia, Jó perdeu os bens e os filhos. Parecia vitória.', pausa=0.8, imagem='Jó sozinho nas cinzas, roupas rasgadas.')
b(2, [], 'Mas Jó disse:', [('Jó 1:21', 'O Senhor deu, o Senhor tirou; louvado seja o seu nome!', 'jo')], imagem='Jó ajoelhado, rosto no chão, adorando.')
b(2, [], 'O acusador voltou e pediu mais.', [('Jó 2:5', 'Agora, se estenderes a mão e ferires o corpo dele, verás como ele, sem nenhum respeito, te amaldiçoará.', 'acusador')], imagem='Jó coberto de feridas; a mulher ao lado.')
b(2, ['virada'], '', [('Jó 2:10', 'Assim, apesar de tudo, Jó não pecou, nem disse uma só palavra contra Deus.', 'narrador')], imagem='Jó olhando para o céu.')
b(2, ['re_gancho', 'licao'], 'Repare: o acusador não fez nada sem licença. O poder de Deus sobre Satanás e seus demônios é total e absoluto, como diz a Declaração de Fé das Assembleias de Deus. E essa palavra, licença, vai voltar.', pausa=0.8, imagem='Close da palavra "licença" escrita num rolo.', abre=['licenca'])
# ---------- rodada 3: Davi
b(3, ['rodada_inicio'], 'Terceira vez: um rei. E quando o rei erra, em quem ele põe a culpa?', [('1 Crônicas 21:1', 'Satanás quis criar problemas para o povo de Israel e por isso levou Davi a fazer uma contagem do povo.', 'narrador')], imagem='Davi diante de um rolo com números; soldados em fila.', abre=['davi'])
b(3, ['virada', 'licao'], 'Davi não disse "foi o diabo". Caiu de joelhos e disse "eu pequei".', [('1 Crônicas 21:8', 'Ó Deus, eu cometi um pecado terrível quando mandei contar o povo. Por favor, perdoa-me!', 'davi')], imagem='Davi ajoelhado, coroa no chão.', fecha=['davi'])
b(3, ['re_gancho'], 'Agora, outra arma: a acusação.', pausa=0.6, imagem='Transição para um tribunal escuro.')
# ---------- rodada 4: Zacarias
b(4, ['rodada_inicio'], 'Quarta vez: um tribunal.', [('Zacarias 3:1', 'Satanás estava à direita de Josué, pronto para acusá-lo.', 'narrador')], imagem='Josué, o Grande Sacerdote, de pé, com roupas sujas; a sombra ao lado.')
b(4, ['vitoria_aparente'], 'E o acusador tinha razão: as roupas de Josué estavam sujas. E agora?', pausa=0.6, imagem='Close das roupas manchadas.', abre=['roupas'])
b(4, ['virada'], '', [('Zacarias 3:2', 'Que Deus o condene, Satanás!', 'anjo'), ('Zacarias 3:4', 'Assim eu tiro os seus pecados e agora vou vesti-lo com roupas de festa.', 'anjo')], imagem='O Anjo do Senhor manda trocar as roupas; Josué de branco.', fecha=['roupas'])
b(4, ['re_gancho'], 'Josué não disse uma palavra. E mesmo assim, o acusador perdeu. Mas a próxima vez seria pessoal.', pausa=0.8, imagem='A sombra recua; escurece.')
# ---------- rodada 5: o berço (segredo do meio)
b(5, ['rodada_inicio'], 'Quinta vez: um berço. O livro de Apocalipse mostra essa guerra vista do céu.', [('Apocalipse 12:4', 'Depois parou diante da mulher grávida a fim de comer a criança logo que ela nascesse.', 'narrador')], imagem='Um dragão vermelho de sete cabeças diante de uma mulher, em pintura de vitral.', abre=['crianca'])
b(5, [], 'Você sabia? A guerra toda era por causa de uma criança. Na terra, em Belém, foi assim:', [('Mateus 2:13', 'Herodes está procurando a criança para matá-la.', 'anjo')], imagem='Belém à noite; soldados de Herodes nas ruas.')
b(5, ['virada'], 'Mas José se levantou no meio da noite e fugiu com o menino para o Egito.', [('Apocalipse 12:5', 'Mas a criança foi tirada e levada para perto de Deus e do seu trono.', 'narrador')], imagem='José, Maria e o menino num jumento, sob as estrelas.', fecha=['crianca'])
b(5, ['re_gancho'], 'O menino cresceu. E aí veio o encontro cara a cara.', pausa=0.6, imagem='Deserto ao amanhecer.')
# ---------- rodada 6: o deserto (pilar)
b(6, ['rodada_inicio'], 'Sexta vez: o deserto. Depois de quarenta dias sem comer.', [('Mateus 4:3', 'Se você é o Filho de Deus, mande que estas pedras virem pão.', 'acusador')], imagem='Jesus magro, sentado numa pedra; a sombra ao lado.', abre=['pao'])
b(6, [], '', [('Mateus 4:4', 'O ser humano não vive só de pão, mas vive de tudo o que Deus diz.', 'jesus')], imagem='Close de Jesus, calmo.', fecha=['pao'])
b(6, [], 'Aí o diabo tentou outra coisa: citar a Bíblia. O Salmo 91.', [('Mateus 4:6', 'Deus mandará que os seus anjos cuidem de você. Eles vão segurá-lo com as suas mãos, para que nem mesmo os seus pés sejam feridos nas pedras.', 'acusador')], imagem='No alto do templo; a sombra segura um rolo.')
b(6, ['segredo_meio', 'rima'], 'Você sabia? Ele parou bem antes do versículo seguinte. Olha o que vem logo depois, no mesmo salmo:', [('Salmos 91:13', 'Com os pés você esmagará leões e cobras, leões ferozes e serpentes venenosas.', 'narrador')], imagem='O rolo se abre sozinho no versículo 13; a sombra fecha o rolo depressa.', fecha=['versiculo'])
b(6, ['riso'], 'O diabo conhece a Bíblia. Só não gosta do versículo treze.', pausa=0.8, imagem='A sombra esconde o rolo atrás das costas.')
b(6, [], '', [('Mateus 4:7', 'Mas as Escrituras Sagradas também dizem: “Não ponha à prova o Senhor, seu Deus.”', 'jesus')], imagem='Jesus de pé, vento no manto.')
b(6, ['vitoria_aparente'], 'Por último, o mundo inteiro numa oferta.', [('Mateus 4:9', 'Eu lhe darei tudo isso se você se ajoelhar e me adorar.', 'acusador')], imagem='Do alto do monte, reinos e cidades douradas lá embaixo.')
b(6, ['virada'], '', [('Mateus 4:10', 'Vá embora, Satanás! As Escrituras Sagradas afirmam: “Adore o Senhor, seu Deus, e sirva somente a ele.”', 'jesus'), ('Mateus 4:11', 'Então o Diabo foi embora, e vieram anjos e cuidaram de Jesus.', 'narrador')], imagem='A sombra se desfaz; anjos chegam com luz.')
b(6, ['re_gancho', 'licao'], 'Três frases da Escritura venceram três ofertas. Jesus não discutiu com o diabo: respondeu com a Bíblia. Então o inimigo mudou de alvo: os amigos de Jesus.', pausa=0.6, imagem='A mesa da última ceia, vista de longe.')
# ---------- rodada 7: Pedro (rima com Jó)
b(7, ['rodada_inicio', 'rima'], 'Sétima vez. Lembra da palavra "licença", lá em Jó? Ela voltou.', [('Lucas 22:31', 'Simão, Simão, escute bem! Satanás já conseguiu licença para pôr vocês à prova.', 'jesus')], imagem='Jesus olhando para Pedro à mesa.', fecha=['licenca'])
b(7, ['virada'], '', [('Lucas 22:32', 'Mas eu tenho orado por você, Simão, para que não lhe falte fé.', 'jesus')], imagem='Close de Pedro, olhos molhados.')
b(7, ['re_gancho'], 'Pedro caiu naquela noite e voltou. Mas alguém naquela mesa não voltaria.', pausa=0.6, imagem='Judas pega o pão.', abre=['mesa'])
# ---------- rodada 8: a cruz (pilar, falsa vitória e virada principal)
b(8, ['rodada_inicio'], 'Oitava vez.', [('João 13:27', 'E assim que Judas recebeu o pão, Satanás entrou nele.', 'narrador')], imagem='Judas sai para a noite; a porta se fecha.', fecha=['mesa'])
b(8, [], 'Prenderam Jesus. Bateram nele. Os amigos fugiram. Pregaram Jesus numa cruz, e o céu escureceu.', pausa=1.0, imagem='Sequência curta: o beijo, os soldados, a cruz contra o céu escuro.')
b(8, ['falsa_vitoria'], 'Jesus morreu. Pela primeira vez, parecia que o inimigo tinha vencido de verdade.', pausa=2.0, imagem='Silêncio; o corpo é descido; o túmulo é fechado.')
b(8, ['rima'], 'Lembra da promessa do jardim? Um calcanhar ferido.', pausa=1.0, imagem='Volta rápida à cena do jardim: Gênesis 3:15.')
b(8, ['virada_principal'], 'Era só o calcanhar. E a cabeça da cobra foi esmagada.', [('Colossenses 2:15', 'E foi na cruz que Cristo se livrou do poder dos governos e das autoridades espirituais. Ele humilhou esses poderes publicamente, levando-os prisioneiros no seu desfile de vitória.', 'narrador')], pausa=0.8, imagem='O túmulo aberto, luz saindo; correntes caindo.', fecha=['calcanhar'])
b(8, [], 'E no terceiro dia, o túmulo estava vazio. A morte, que era o medo de todos, perdeu o dono.', [('Hebreus 2:14', 'por meio da sua morte, pudesse destruir o Diabo, que tem poder sobre a morte.', 'narrador'), ('Hebreus 2:15', 'E também para libertar os que foram escravos toda a sua vida por causa do medo da morte.', 'narrador')], imagem='Mulheres diante do túmulo vazio ao amanhecer.')
b(8, ['re_gancho'], 'Então, que arma sobrou? Só uma: a acusação.', pausa=0.6, imagem='A sombra, menor, sussurrando ao ouvido de uma pessoa de hoje.')
# ---------- rodada 9: a pergunta que dá medo
b(9, ['rodada_inicio'], 'Nona vez: a sua cabeça. Muita gente vive com medo de ter cometido o pecado que não tem perdão.', [('Marcos 3:29', 'Mas as blasfêmias contra o Espírito Santo nunca serão perdoadas porque a culpa desse pecado dura para sempre.', 'jesus')], imagem='Uma pessoa de hoje acordada de madrugada, celular na mão.', abre=['sem_perdao'])
b(9, ['vitoria_aparente'], 'É aqui que o acusador gosta de parar a leitura. É isso que ele quer que você pense: que para você não tem perdão.', pausa=0.6, imagem='A mão da sombra fechando a Bíblia.', fecha=['pensar'])
b(9, ['virada'], 'Mas leia o versículo seguinte e o anterior.', [('Marcos 3:30', 'Jesus falou assim porque diziam que ele estava dominado por um espírito mau.', 'narrador'), ('Marcos 3:28', 'os pecados que as pessoas cometem ou as blasfêmias contra Deus poderão ser perdoados.', 'jesus')], imagem='A Bíblia se abre de novo; luz no texto.', fecha=['sem_perdao'])
b(9, ['re_gancho'], 'E o acusador, onde está agora?', pausa=0.6, imagem='Céu de tempestade.', abre=['furioso'])
# ---------- o pico: Apocalipse 12
b(10, ['rodada_inicio', 'pico'], 'Apocalipse responde.', [('Apocalipse 12:10', 'Agora chegou a salvação de Deus! … Pois o acusador dos nossos irmãos, que estava diante de Deus para acusá-los dia e noite, foi jogado fora do céu.', 'voz'), ('Apocalipse 12:11', 'Os nossos irmãos o derrotaram por meio do sangue do Cordeiro e da mensagem que anunciaram.', 'voz')], pausa=1.0, imagem='Miguel e os anjos; o dragão caindo do céu.')
b(10, ['vitoria_aparente'], 'Ele ainda age. E está com pressa.', [('Apocalipse 12:12', 'Pois o Diabo desceu até vocês e ele está muito furioso porque sabe que tem somente um pouco mais de tempo para agir.', 'voz')], imagem='O dragão ruge sobre o mar.', fecha=['furioso'])
b(10, ['virada'], 'Até a última tentativa tem data marcada.', [('Apocalipse 20:2', 'Ele agarrou o dragão, aquela velha cobra que é o Diabo ou Satanás, e o amarrou por mil anos.', 'narrador'), ('Apocalipse 20:10', 'Aí o Diabo, que os havia enganado, foi jogado no lago de fogo e enxofre', 'narrador')], pausa=1.0, imagem='O anjo com a chave e a corrente; o abismo se fecha.')
# ---------- fecho
b(None, ['licao', 'aplicacao'], 'Então, o que fazer? Sem medo e sem descuido.', [('1 João 4:4', 'Porque o Espírito que está em vocês é mais forte do que o espírito que está naqueles que pertencem ao mundo.', 'narrador'), ('Tiago 4:7', 'obedeçam a Deus e enfrentem o Diabo, que ele fugirá de vocês.', 'narrador'), ('Tiago 4:8', 'Cheguem perto de Deus, e ele chegará perto de vocês.', 'narrador')], pausa=0.4,
  imagem='Pessoa de hoje fecha o celular e abre a Bíblia.')
b(None, ['re_gancho'], 'Na prática: leia a Bíblia, ore todos os dias e fique perto da igreja. E quando errar, não diga "foi o diabo": confesse a Deus e mude.', pausa=0.6,
  imagem='A mesma pessoa orando; depois, chegando à igreja.')
b(None, ['sentenca'], 'Dez vezes, do jardim ao Apocalipse, pareceu que ele tinha vencido. Em todas, Deus já tinha a resposta pronta.', pausa=1.5,
  imagem='As cenas anteriores em mosaico, cada uma com a luz voltando.', fecha=['quantas'])
b(None, ['convite'], 'E você? Que acusação ainda fala mais alto na sua cabeça do que a cruz? Escreve aqui embaixo. E segue o canal: toda semana a gente abre a Bíblia para ouvir outra voz.', pausa=1.0,
  imagem='Botão "Seguir".')
b(None, [], '', pausa=8.0, imagem='Tela final (8 s): cartela da lição "O Diabo existe?" · opaladino.com.br/discipulado/o-diabo-existe.')
ROT = dict(titulo='Todas as vezes que o diabo achou que tinha vencido', licao='https://opaladino.com.br/discipulado/o-diabo-existe/', loops=LOOPS, batidas=B)
if __name__ == '__main__':
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'docs', 'video', 'roteiros', 'todas-as-vezes-que-o-diabo-achou-que-venceu')
    json.dump(ROT, open(base + '.json', 'w'), ensure_ascii=False, indent=1)
    print(base + '.json')
