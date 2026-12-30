import re
S=open('../dono/capas.py').read().split('# 1. ele chama')[0].replace('from planos import _cel','')
exec(S)
q=Q("porta",1.1,.5,.4,bx=.35); raios(q,(120,225,255),(60,175,250),.5,.35,k=.35)
q.c(contorno("ab_1"),.605,.83,.52); q.c("la_vende",.27,.90,.64); txt(q,"VENDO",.115,250,(255,255,255),(36,86,170),-3); txt(q,"SUA VACA!",.90,300,(255,226,40),(200,28,28),-3); salva(q,"capa-1-vendo")
q=Q("curm",1.1,.5,.4); raios(q,(150,120,30),(90,60,14),.5,.45,k=.60); q.c(contorno("la_onca"),.5,1.02,.72); q.c("pata",.5,.255,.15); txt(q,"QUE ONÇA",.09,230,(255,255,255),None,-3); txt(q,"É ESSA?",.90,320,(255,226,40),(200,28,28),-3); salva(q,"capa-2-onca")
