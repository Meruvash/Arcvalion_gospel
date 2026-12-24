"""Demonstração do gerador: 100 premissas "E se...?" do agro. Notas de 0 a 2 (julgamento, não medida): O obstáculos que a ideia gera sozinha, P personagem
próximo com papel, C 1º quadro claro sem som, F fácil para uma criança, N novidade, D dor provada, B briga justa.
Pesos de O, P, C, F, N = correlação medida na amostra (0,40; 0,33; 0,23; 0,25; 0,26). D e B são filtros locais (SISTEMA_IDEIAS.md) e entram com o menor peso, 0,23, por falta de medida."""
I = """a terra escrevesse no chão o nome do dono de verdade|2222222
a porteira só abrisse pra quem ajudou na roça|2222122
todo negócio de boca aparecesse escrito no céu|2221211
a cerca andasse sozinha pro lugar certo|2222211
a casa do pai só abrisse com todos os irmãos juntos|2222222
cada mentira sobre a terra fizesse ela encolher um palmo|2222212
o seu pai voltasse por um dia pra dividir a herança|2222121
a enxada só funcionasse na mão de quem é dono|2122211
a fazenda escolhesse o próprio herdeiro|2222222
quem vendesse a terra esquecesse a infância nela|2221212
a matrícula falasse na frente de todo mundo|2122211
o vizinho sentisse no corpo cada palmo que ele avança|2222211
a sua assinatura valesse por dez anos de trabalho|1112211
o gado voltasse sozinho pro dono verdadeiro|1222111
toda dívida virasse uma pedra dentro de casa|2122211
o rio devolvesse a terra que levou|1112211
você achasse petróleo no quintal|1122111
você achasse ouro na sua terra|1122010
o contrato mudasse de cor quando alguém mente|1121211
a terra parasse de dar pra quem maltrata peão|2222112
o testamento gritasse o que foi escondido|2222211
o caseiro acordasse dono de tudo por um dia|2222122
você trocasse de lugar com o seu caseiro por um mês|2222112
o irmão que foi embora sentisse o cansaço do que ficou|2222212
a mesa do almoço só servisse quem fez as pazes|2222212
a escritura envelhecesse no lugar de quem trabalha|1112200
cada pé de café desse uma lembrança da família|1221200
o carro de boi levasse você ao dia em que a briga começou|2221211
a cerca mostrasse quem mudou ela de lugar|1122111
o comprador visse tudo que a terra esconde|2112111
o tanque secasse quando dois irmãos brigam|2222212
a chuva só caísse na terra de quem cumpre a palavra|2222212
o cavalo só obedecesse o dono de verdade|1222111
a foto da família apagasse quem vendeu a parte dele|2222222
a sede da fazenda ficasse invisível pra quem quer vender|2222212
o sino tocasse toda vez que alguém assina sem ler|1121211
você pudesse apagar uma dívida por dia|2011121
ninguém nunca pudesse tomar a sua terra|1112120
todo arrendatário visse a safra que vai colher|1011110
o banco tivesse que plantar pra cobrar|2122221
o juiz morasse um mês na terra que vai julgar|2122211
a terra cobrasse aluguel de quem não planta|2111112
a sua sombra marcasse o tamanho da sua terra|2022210
a cada hora de sol você ganhasse um metro|2022110
a sua terra ficasse do tamanho da sua palavra|2122212
o poço contasse quem bebeu escondido|1122200
o espantalho testemunhasse na Justiça|2122211
o cachorro da fazenda pudesse depor|2222211
o boi contasse quem roubou|1122110
a árvore da divisa pudesse falar|1122211
o muro caísse toda vez que o vizinho mente|2222111
a chave da casa derretesse na mão do irmão errado|2222211
a herança chegasse antes, com o pai vivo|2222122
cada filho herdasse só o que lembrasse do pai|2222222
a fazenda valesse o que você fez por ela|2112212
o inventário tivesse um relógio que comesse a terra|2122221
um irmão pudesse congelar a briga da família|1221100
a mãe pudesse ouvir o que os filhos falam da casa|2222121
a sogra virasse dona da fazenda por um dia|2222111
o genro tivesse que provar que ama a terra|2222111
você herdasse a dívida e o segredo do avô|2221112
o caminhão da mudança não conseguisse sair da porteira|2222211
a placa de vende-se voltasse sempre pro galpão|2122211
o seu nome sumisse da escritura quando você esquece a terra|2222211
o cartório fechasse pra sempre amanhã|1111111
todo mundo tivesse que devolver a terra do bisavô|2221102
os mortos cobrassem os contratos de boca|2221211
o vaqueiro mais velho fosse o juiz da região|1222111
o drone mostrasse a divisa do tempo do seu avô|1122111
a semente só nascesse se a terra fosse sua|2122211
a safra saísse com a cara de quem plantou|1222200
o milho crescesse conforme o que você paga ao peão|2222111
a cerca elétrica pegasse só em quem mente|1222100
a nota promissória chorasse|1111200
o celeiro guardasse as brigas da família|2221200
a estrada fechasse sozinha pra quem fechou a do vizinho|2222211
a servidão escolhesse quem passa|1111111
a água do rio perguntasse de quem é|1111211
o embargo aparecesse pintado no pasto|1122221
a multa seguisse o culpado em vez da terra|2121121
quem desmatou ouvisse a mata toda noite|2212111
a sua terra lembrasse todos os donos dela|2222211
a casa do peão ficasse no nome de quem dormiu nela|2222122
o usucapião contasse só dia de trabalho|1101112
todo grileiro fosse encolhendo|2022211
o título falso pegasse fogo na mão|1022201
o corretor só pudesse falar a verdade|2222111
a terra tivesse botão de devolver|1022111
você pudesse voltar ao dia da venda|2212112
o irmão mais novo ficasse mais velho que todos|1222200
a parte de cada herdeiro sumisse se ele não visitasse|2222222
o almoço de domingo decidisse a herança|2222112
a cadeira do pai escolhesse quem senta|2222212
o trator só ligasse com os irmãos abraçados|2222212
a chuva apagasse toda cerca uma vez por ano|2222212
o vizinho virasse seu irmão por contrato|2222212
a Justiça durasse só um dia|1111120
a sua fazenda coubesse numa mala|1022210
a terra fizesse aniversário e pedisse presente|1122200
todo dono tivesse que dormir uma noite na terra que comprou|2212111""".split("\n")
W = dict(zip("OPCFNDB", (.40, .33, .23, .25, .26, .23, .23)))
L = []
for l in I:
    t, n = l.rsplit("|", 1); n = list(map(int, n)); L.append((100 * sum(w * x for w, x in zip(W.values(), n)) / (2 * sum(W.values())), "E se " + t + "?", n, n[0] >= 1 and n[2] == 2))
L.sort(key=lambda x: (-x[3], -x[0]))
print("# 100 premissas do agro (demonstração do gerador, 24/12/2026)\n\nNotas são julgamento nosso, com pesos tirados da amostra. Servem para ordenar, não para prever. Eliminada = 1º quadro não se entende sozinho.\n\n| # | Premissa | Nota | O | P | C | F | N | D | B | |\n|---|---|---|---|---|---|---|---|---|---|---|")
for i, (s, t, n, ok) in enumerate(L, 1): print(f"| {i} | {t} | {s:.0f} | " + " | ".join(map(str, n)) + f" | {'' if ok else 'eliminada'} |")
