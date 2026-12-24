from analise import *
R="/home/user/Arcvalion_gospel/docs/video/pesquisa-jenny/dados/"; H="2026-12-24"
c=pd.DataFrame(C); c["url"]="https://www.youtube.com/shorts/"+c.id; c["coleta"]=H; c=c.rename(columns={"ordem":"ordem_do_mais_novo","views":"visualizacoes"})
s=pd.DataFrame(json.load(open("S.json")))[["ordem","id","titulo","views","ref","outlier","ad","brilho","saturacao","contraste","cor","bordas"]].round(3).rename(columns={"ref":"mediana_30_vizinhos"})
b=["cod","id","titulo","ordem","views","outlier","grupo","ad"]
nar=D[b+[v for v in D if v in "categoria formato pergunta_central desejo obstaculo resultado novidade incerteza lacuna complexidade facilidade familiaridade originalidade contraste_ideia restricao conflito emocao visual objetivo tendencia compartilhavel personagem inicio_fala dur_fala palavras wpm palavras_frase fk causal mas_pct fim_gancho foreshadow objetivo_t primeiro_obstaculo reviravolta climax payoff payoff_pct depois_payoff n_obstaculos_t obstaculos_t_min n_viradas_t viradas_t_min n_promessas promessas_abertas tempo_promessa historia_b n_historia_b_t infos_s perguntas surpresas tem_transcricao".split()]].round(3)
vis=D[b+[v for v in D if v.startswith("q1_") or v in("cenarios","brilho","saturacao","contraste","cor","bordas")]].round(3)
rp=pd.DataFrame(json.load(open("reposts.json"))); cf=pd.read_csv("confiabilidade.csv").round(3); e=E.round(4); m=pd.read_csv("matriz_correlacao.csv")
T=dict(censo=c,historias=s,narrativa=nar,visual=vis,repostagens=rp,estatistica=e,confiabilidade=cf,correlacao=m)
for k,v in T.items(): v.to_csv(R+k+".csv",index=False)
with pd.ExcelWriter("out/pesquisa-jenny-hoyos.xlsx") as w:
    for k,v in T.items():
        v.to_excel(w,sheet_name=k,index=False); h=w.sheets[k]; h.freeze_panes="A2"; h.auto_filter.ref=h.dimensions
        for i,col in enumerate(v.columns): h.column_dimensions[__import__("openpyxl").utils.get_column_letter(i+1)].width=min(44,max(10,len(str(col))+2,int(v[col].astype(str).str.len().quantile(.8))+2))
print({k:v.shape for k,v in T.items()}); print("ação incomum no 1º quadro",D.q1_acao_incomum.mean().round(2),"foreshadow",D[D.tem_transcricao].foreshadow_pct.notna().mean().round(2),"objeto do título",D.q1_objeto_do_titulo.mean().round(2),"historia_b",D[D.tem_transcricao].historia_b.mean().round(2)); print("intervalo entre obstáculos s",(60/D.obstaculos_t_min.replace(0,np.nan)).describe().round(1).to_dict())
