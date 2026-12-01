"""Experimento das big ideas, vídeo 1 (par PC: outro ponto de vista + catálogo), em formato longo, com profundidade da
lição "Quem é Jesus Cristo?". "Os 7 sinais de Jesus contados por quem recebeu" (Evangelho de João).
Versão 3 (01/12/2026): abre com uma cena (pedido do editor: "começa o vídeo sempre por uma cena interessante"), sem a
sequência de perguntas; mantém os loops abertos e fechados (metas L20 a L26 do padrão matemático).
Citações: NTLH, lidas no BibleGateway em 01/12/2026 e conferidas por conferir_ntlh.py.
Trechos da lição: conteudo/discipulado/quem-e-jesus/aluno.md."""
import json, os
B = []
def b(rodada, marcas, narr='', cit=(), pausa=0.6, imagem='', abre=(), fecha=()):
    B.append(dict(rodada=rodada, marcas=list(marcas), narr=narr, cit=[list(c) for c in cit], pausa=pausa, imagem=imagem,
                  abre=list(abre), fecha=list(fecha)))
LOOPS = {
    'lazaro':   dict(tipo='gancho', pergunta='O que saiu daquele túmulo, e por que isso levou Jesus à morte?'),
    'primeiro': dict(tipo='gancho', pergunta='Um casamento sem vinho: o que isso tem a ver com tudo?'),
    'oitavo':   dict(tipo='gancho', pergunta='Que oitavo sinal é esse, maior que todos?'),
    'joao':     dict(tipo='gancho', pergunta='Por que João escolheu justamente esses sinais?'),
    'multidao': dict(tipo='medio',  pergunta='O dia seguinte ao milagre dos pães: o que aconteceu?'),
    'hora':     dict(tipo='longo',  pergunta='"Ainda não chegou a minha hora." Que hora é essa?'),
    'oficial':  dict(tipo='micro',  pergunta='Jesus nem foi até a casa. O menino ia viver?'),
    'tanque':   dict(tipo='micro',  pergunta='Por que, em 38 anos, ele nunca entrou no tanque?'),
    'lanche':   dict(tipo='micro',  pergunta='O que cinco pães fazem com cinco mil pessoas?'),
    'lago':     dict(tipo='micro',  pergunta='Quem vem andando em cima da água, de noite?'),
    'culpa':    dict(tipo='micro',  pergunta='De quem era a culpa da cegueira?'),
    'pedra':    dict(tipo='micro',  pergunta='Quatro dias, e já cheirava mal. Ainda dava?'),
    'expulso':  dict(tipo='micro',  pergunta='Expulso e sozinho: quem iria atrás dele?'),
    'perigoso': dict(tipo='medio',  pergunta='Por que o sétimo sinal seria o mais perigoso?'),
    'esperou':  dict(tipo='micro',  pergunta='Por que Jesus esperou dois dias?'),
    'tome':     dict(tipo='micro',  pergunta='Tomé só ia crer vendo. Ele viu?'),
    'fazer':    dict(tipo='micro',  pergunta='E o que eu faço com isso?'),
}
# ---------- abertura em cena (no meio da ação, no túmulo de Lázaro; a cena volta inteira na 7ª rodada)
b(None, ['gancho', 'cena'], '', [('João 11:39', 'Tirem a pedra!', 'jesus'), ('João 11:39', 'Senhor, ele está cheirando mal, pois já faz quatro dias que foi sepultado!', 'marta')], pausa=0.4,
  imagem='Abre no túmulo de pedra, fim de tarde. Jesus diante da pedra; Marta segura o braço dele. Homens hesitam com as mãos na pedra.', abre=['lazaro'])
b(None, ['gancho', 'cena'], 'A pedra rola.', [('João 11:43', 'Lázaro, venha para fora!', 'jesus')], pausa=1.6,
  imagem='A pedra rola; a boca do túmulo, escura. Algo se mexe lá dentro. Corte seco para o preto.')
b(None, ['gancho', 'promessa'], 'Esse foi o sétimo sinal. E foi ele que levou Jesus à morte. O Evangelho de João conta sete, cada um visto por quem recebeu. E um oitavo, maior que todos. Para entender, é preciso voltar ao primeiro: um casamento sem vinho.', pausa=0.8,
  imagem='Sete potes de pedra se acendem um a um; o oitavo fica escuro. Título: "OS 7 SINAIS".', abre=['oitavo', 'primeiro', 'joao'])
# ---------- 1 Caná (planta o loop longo da "hora")
b(1, ['rodada_inicio'], 'Primeiro sinal: um casamento em Caná.', [('João 2:3', 'O vinho acabou.', 'maria'), ('João 2:4', 'Ainda não chegou a minha hora.', 'jesus')],
  imagem='Festa de casamento; potes vazios; Maria fala baixo com Jesus.', abre=['hora'])
b(1, ['re_gancho'], 'Guarde essa palavra: hora. Ela vai voltar.', pausa=0.5, imagem='Close de uma ampulheta na mesa da festa.')
b(1, ['vitoria_aparente'], 'Mesmo assim, Jesus mandou fazer uma coisa estranha.', [('João 2:7', 'Encham de água estes potes.', 'jesus')], pausa=0.3, imagem='Empregados enchendo seis potes de pedra.')
b(1, ['virada'], '', [('João 2:9', 'Então o dirigente da festa provou a água, e a água tinha virado vinho. Ele não sabia de onde tinha vindo aquele vinho, mas os empregados sabiam.', 'narrador')],
  imagem='O dirigente prova o vinho; os empregados se entreolham, sorrindo.')
b(1, ['re_gancho'], 'Quem viu primeiro foram os empregados, os que carregaram a água.', pausa=0.4,
  imagem='Close dos empregados, sorrindo.', fecha=['primeiro'])
# ---------- 2 o oficial
b(2, ['rodada_inicio'], 'Segundo sinal: um pai.', [('João 4:48', 'Vocês só creem quando veem grandes milagres!', 'jesus'), ('João 4:49', 'Senhor, venha depressa, antes que o meu filho morra!', 'oficial')],
  imagem='Um oficial de roupa rica, ajoelhado na estrada.')
b(2, ['virada'], 'Jesus não foi com ele. Só disse uma frase.', [('João 4:50', 'Volte para casa! O seu filho vai viver!', 'jesus')], pausa=0.3,
  imagem='O oficial volta pela estrada sem Jesus, olhando para trás.', abre=['oficial'])
b(2, ['re_gancho'], 'Na volta, ele pergunta a hora em que o menino melhorou.', [('João 4:52', 'Ontem, à uma da tarde, a febre passou.', 'empregado')], pausa=0.4,
  imagem='O pai abraça o filho curado.', fecha=['oficial'])
# ---------- 3 Betesda
b(3, ['rodada_inicio'], 'Terceiro sinal: um doente havia trinta e oito anos, ao lado de um tanque. Por que nunca entrou?', [('João 5:6', 'Você quer ficar curado?', 'jesus')],
  imagem='Tanque de Betesda com colunas; muitos doentes deitados.', abre=['tanque'])
b(3, ['vitoria_aparente'], '', [('João 5:7', 'Senhor, eu não tenho ninguém para me pôr no tanque quando a água se mexe.', 'paralitico')],
  imagem='O homem deitado, sozinho.', fecha=['tanque'])
b(3, ['virada'], '', [('João 5:8', 'Levante-se, pegue a sua cama e ande!', 'jesus')], imagem='O homem se levanta com a esteira debaixo do braço.')
b(3, ['re_gancho'], 'Ninguém em trinta e oito anos. Até Jesus.', pausa=0.4, imagem='Uma multidão subindo um monte.')
# ---------- 4 os pães
b(4, ['rodada_inicio'], 'Quarto sinal: cinco mil pessoas com fome, e o lanche de um menino.', [('João 6:9', 'Está aqui um menino que tem cinco pães de cevada e dois peixinhos. Mas o que é isso para tanta gente?', 'andre')],
  imagem='Um menino estende uma cesta pequena.', abre=['lanche'])
b(4, ['virada'], '', [('João 6:11', 'E todos comeram à vontade.', 'narrador')], imagem='Cestos cheios passando de mão em mão.', fecha=['lanche'])
b(4, ['re_gancho'], 'E a multidão quis mais do que pão. No dia seguinte, ia acontecer o contrário.', [('João 6:15', 'Jesus ficou sabendo que queriam levá-lo à força para o fazerem rei; então voltou sozinho para o monte.', 'narrador')],
  imagem='A multidão tenta levantar Jesus nos ombros; ele se afasta.', abre=['multidao'])
# ---------- 5 sobre as águas e a multidão que vai embora (fecha o loop do gancho)
b(5, ['rodada_inicio'], 'Quinto sinal, na mesma noite. Os discípulos estão no meio do lago, e alguém vem andando em cima da água.', [('João 6:19', 'E ficaram com muito medo.', 'narrador')],
  imagem='Barco no lago escuro; uma silhueta caminhando sobre as ondas.', abre=['lago'])
b(5, [], '', [('João 6:20', 'Não tenham medo, sou eu!', 'jesus')], imagem='Close de Jesus estendendo a mão.', fecha=['lago'])
b(5, ['vitoria_aparente'], 'No dia seguinte, a multidão voltou atrás de pão. E Jesus disse a verdade.', [('João 6:26', 'vocês estão me procurando porque comeram os pães e ficaram satisfeitos e não porque entenderam os meus milagres.', 'jesus'), ('João 6:35', 'Eu sou o pão da vida.', 'jesus'), ('João 6:66', 'Por causa disso muitos seguidores de Jesus o abandonaram e não o acompanhavam mais.', 'narrador')], pausa=1.0,
  imagem='A multidão dá as costas e desce o monte; poucos ficam.', fecha=['multidao'])
b(5, ['licao', 'virada'], 'Queriam um Jesus que desse pão. Um mestre se admira à distância; não se adora, nem se obedece. Jesus perguntou aos doze:', [('João 6:67', 'Será que vocês também querem ir embora?', 'jesus'), ('João 6:68', 'Quem é que nós vamos seguir? O senhor tem as palavras que dão vida eterna!', 'pedro')],
  imagem='Os doze ao redor de Jesus no monte vazio.')
b(5, ['re_gancho'], 'O sexto sinal custou caro a quem recebeu.', pausa=0.6, imagem='Um cego sentado à beira do caminho.')
# ---------- 6 o cego (pilar; segredo do meio)
b(6, ['rodada_inicio'], 'Sexto sinal: um cego de nascença. Os discípulos queriam um culpado. Quem tinha pecado?', [('João 9:2', 'Foi por causa dos pecados dele ou por causa dos pecados dos pais dele?', 'discipulo'), ('João 9:3', 'É cego para que o poder de Deus se mostre nele.', 'jesus')],
  imagem='O cego, os discípulos apontando.', abre=['culpa'], fecha=['culpa'])
b(6, [], 'Jesus fez lama, passou nos olhos dele e o mandou ao tanque de Siloé.', [('João 9:7', 'O cego foi, lavou o rosto e voltou vendo.', 'narrador')], imagem='O homem com o rosto molhado, vendo a luz pela primeira vez.')
b(6, ['vitoria_aparente'], 'Mas os líderes não aceitaram, e o interrogaram duas vezes. Ele respondeu:', [('João 9:25', 'De uma coisa eu sei: eu era cego e agora vejo!', 'cego'), ('João 9:34', 'Você nasceu cheio de pecado e é você que quer nos ensinar? E o expulsaram da sinagoga.', 'fariseu')],
  imagem='O homem jogado para fora da porta da sinagoga.')
b(6, ['riso'], 'O único que enxergava na sala era o que tinha nascido cego. Agora, expulso e sozinho: quem iria atrás dele?', pausa=0.6,
  imagem='Os líderes de olhos fechados, braços cruzados; o homem sozinho na rua.', abre=['expulso'])
b(6, ['virada', 're_gancho', 'segredo_meio'], 'E aí vem o detalhe que quase ninguém percebe:', [('João 9:35', 'Jesus ficou sabendo que tinham expulsado o homem da sinagoga. Foi procurá-lo', 'narrador'), ('João 9:38', 'Eu creio, Senhor!', 'cego')],
  imagem='Jesus encontra o homem na rua; ele se ajoelha.', fecha=['expulso'])
b(6, ['re_gancho'], 'E chegamos ao túmulo do começo do vídeo. O sétimo sinal seria o maior de todos. E o mais perigoso.', pausa=0.6, imagem='Uma casa em Betânia; mulheres de luto.', abre=['perigoso'])
# ---------- 7 Lázaro (pilar)
b(7, ['rodada_inicio'], 'Sétimo sinal: Lázaro, o amigo de Jesus, estava doente. E Jesus esperou. Por quê?', [('João 11:6', 'Porém quando soube que Lázaro estava doente, ainda ficou dois dias onde estava.', 'narrador')],
  imagem='Jesus parado; um mensageiro esperando resposta.', abre=['esperou'])
b(7, [], 'Ele explicou:', [('João 11:15', 'eu estou alegre por não ter estado lá com ele, pois assim vocês vão crer.', 'jesus')],
  imagem='Jesus e os discípulos na estrada para Betânia.', fecha=['esperou'])
b(7, ['vitoria_aparente'], 'Quando chegou, Lázaro estava sepultado havia quatro dias.', [('João 11:21', 'Se o senhor estivesse aqui, o meu irmão não teria morrido!', 'marta'), ('João 11:25', 'Eu sou a ressurreição e a vida. Quem crê em mim, ainda que morra, viverá', 'jesus')],
  imagem='Marta diante de Jesus, olhos vermelhos.')
b(7, [], 'Jesus mandou abrir o túmulo. Depois de quatro dias, ainda dava?', [('João 11:39', 'Senhor, ele está cheirando mal, pois já faz quatro dias que foi sepultado!', 'marta')], pausa=0.4,
  imagem='A pedra do túmulo; Marta segura o braço de um homem.', abre=['pedra'])
b(7, ['licao'], 'E então, o versículo mais curto da Bíblia.', [('João 11:35', 'Jesus chorou.', 'narrador')], pausa=1.2, imagem='Close de Jesus chorando diante do túmulo.')
b(7, ['re_gancho'], 'Jesus sentiu fome, cansaço e sede, e chorou diante do túmulo de um amigo. Não era Deus fingindo ser homem.', pausa=0.6, imagem='A multidão olhando Jesus.')
b(7, ['virada'], '', [('João 11:41', 'Então tiraram a pedra.', 'narrador'), ('João 11:43', 'Lázaro, venha para fora!', 'jesus'), ('João 11:44', 'E o morto saiu.', 'narrador')], pausa=1.0, imagem='Lázaro sai do túmulo enfaixado.', fecha=['pedra'])
b(7, ['re_gancho'], 'E aqui está o perigo: esse milagre decidiu a morte de Jesus.', [('João 11:53', 'Então, daquele dia em diante, os líderes judeus fizeram planos para matar Jesus.', 'narrador')],
  imagem='Os líderes reunidos à luz de lamparinas.', fecha=['perigoso', 'lazaro'])
# ---------- 8 a hora, a cruz e o oitavo sinal
b(8, ['rodada_inicio', 'rima'], 'Lembra da hora que ainda não tinha chegado, lá em Caná?', [('João 13:1', 'Jesus sabia que tinha chegado a hora de deixar este mundo e ir para o Pai.', 'narrador')],
  imagem='Volta rápida à ampulheta de Caná, agora sem areia em cima.', fecha=['hora'])
b(8, ['falsa_vitoria'], 'Ele deu vida a Lázaro, e isso custou a vida dele.', [('João 19:30', 'Tudo está completado! Então baixou a cabeça e morreu.', 'jesus')], pausa=1.0, imagem='A cruz contra o céu escuro.')
b(8, [], 'Sete sinais. E agora, um túmulo fechado. Parecia o fim. Sexta-feira. Sábado. O silêncio mais longo da história.', pausa=3.5,
  imagem='A pedra rolando e fechando o túmulo.')
b(8, ['rima', 're_gancho'], 'Mas lá no começo, depois de Caná, pediram uma prova a Jesus. Ele tinha respondido:', [('João 2:19', 'Derrubem este Templo, e eu o construirei de novo em três dias!', 'jesus')],
  imagem='Volta rápida à cena do Templo, no capítulo 2.')
b(8, ['virada_principal'], 'O oitavo sinal.', [('João 20:1', 'Domingo bem cedo, quando ainda estava escuro, Maria Madalena foi até o túmulo e viu que a pedra que tapava a entrada tinha sido tirada.', 'narrador'), ('João 20:15', 'Mulher, por que você está chorando? Quem é que você está procurando?', 'jesus'), ('João 20:16', 'Maria!', 'jesus')], pausa=1.0,
  imagem='O túmulo aberto ao amanhecer; Maria se vira.', fecha=['oitavo'])
b(8, ['re_gancho'], 'Mas faltava um. Tomé não estava lá, e avisou:', [('João 20:25', 'Se eu não vir o sinal dos pregos nas mãos dele, e não tocar ali com o meu dedo, e também se não puser a minha mão no lado dele, não vou crer!', 'tome')], pausa=0.4,
  imagem='Tomé de braços cruzados, de costas para os outros.', abre=['tome'])
b(8, ['pico', 'licao'], 'Oito dias depois, Jesus apareceu de novo.', [('João 20:27', 'Veja as minhas mãos e ponha o seu dedo nelas. Estenda a mão e ponha no meu lado. Pare de duvidar e creia!', 'jesus'), ('João 20:28', 'Meu Senhor e meu Deus!', 'tome'), ('João 20:29', 'Felizes são os que não viram, mas assim mesmo creram!', 'jesus')], pausa=1.0,
  imagem='Tomé de joelhos diante de Jesus.', fecha=['tome'])
b(8, ['licao'], 'Repare: Tomé chamou Jesus de Deus, e Jesus aceitou. Os primeiros cristãos já o adoravam como Deus. Por isso não dá para ficar no meio do caminho. Um homem que fosse apenas homem e dissesse o tipo de coisa que Jesus disse não seria um grande mestre de moral.', pausa=0.6,
  imagem='Cartela: C. S. Lewis, "Cristianismo Puro e Simples".')
# ---------- fecho
b(None, ['aplicacao', 're_gancho'], 'Então, o que fazer com isso? Comece pela fonte: leia o Evangelho de Marcos, como quem lê a biografia de alguém que vai encontrar em breve. Converse com ele com as suas palavras: ele conhece a fome, o cansaço e a traição por dentro. E faça o que João escreveu: alguns creram nele e o receberam.', pausa=0.6,
  imagem='Uma pessoa de hoje abrindo a Bíblia em Marcos.', abre=['fazer'], fecha=['fazer'])
b(None, ['sentenca'], 'E por que esses sinais? O próprio João responde.', [('João 20:31', 'Mas estes foram escritos para que vocês creiam que Jesus é o Messias, o Filho de Deus. E para que, crendo, tenham vida por meio dele.', 'narrador')], pausa=2.0,
  imagem='Os oito potes de pedra acesos.', fecha=['joao'])
b(None, ['convite'], 'Os empregados de Caná viram primeiro, porque estavam perto. Fica perto: segue o canal para a próxima história. E responde aqui embaixo: quem você diz que Jesus é?', pausa=1.0,
  imagem='Botão "Seguir"; os empregados de Caná sorrindo.')
b(None, [], '', pausa=11.0, imagem='Tela final (11 s): cartela da lição "Quem é Jesus Cristo?" · opaladino.com.br/discipulado/quem-e-jesus.')
ROT = dict(titulo='Os 7 sinais de Jesus contados por quem recebeu', par='PC', licao='https://opaladino.com.br/discipulado/quem-e-jesus/', loops=LOOPS, batidas=B)
if __name__ == '__main__':
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'docs', 'video', 'roteiros', 'os-7-sinais-de-jesus')
    json.dump(ROT, open(base + '.json', 'w'), ensure_ascii=False, indent=1); print(base + '.json')
