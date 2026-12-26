# Ligar a retenção do YouTube ao Claude (26/12/2026)
Pedido do editor: "Tem que existir alguma API, algum sistema que faz isso. Ninguém perde tempo mandando foto pra IA, não."

**Como funciona:** o YouTube tem uma API oficial de retenção, que só responde ao dono do canal. Um programa pequeno roda na conta Google do editor, grava a planilha privada "Retencao YouTube", e o Claude lê a planilha pelo conector do Google Drive, que já está ligado. Sem senha, sem chave e de graça. Ele só lê: não posta nem muda nada no canal.

**Conta certa:** usar a mesma conta Google que está ligada ao Drive no Claude e que é dona do canal. Se forem contas diferentes, compartilhar a planilha com a do Drive.

## Passo a passo (uma vez só, no computador)
1. Abrir https://script.google.com e clicar em **Novo projeto**.
2. Apagar o que estiver na tela e colar o conteúdo de `tools/video/canal/retencao_youtube.gs`.
3. À esquerda, em **Serviços**, clicar no **+** e adicionar **YouTube Data API v3**. Repetir com **YouTube Analytics API**.
4. No alto, escolher a função **ligarAutomatico** e clicar em **Executar**.
5. O Google pede autorização. Escolher a conta e **o canal**. Como o programa é do próprio editor, aparece o aviso "app não verificado": Avançado, depois acessar o projeto.
6. Embaixo aparece o nome do canal e o endereço da planilha. Avisar no chat: "pronto".

Depois disso, ele se atualiza sozinho todo dia, perto das 6 h.

## O que vem
Por vídeo: visualizações, quantas foram de verdade além do 1º quadro, tempo médio, porcentagem média e cinco curvas de 100 pontos. As que importam:
| Curva | O que mostra |
|---|---|
| `audienceWatchRatio` | quantos ainda estão assistindo em cada ponto |
| `stoppedWatching` | **onde as pessoas foram embora** |
| `relativeRetentionPerformance` | nós contra os vídeos do YouTube com a mesma duração; 0,5 é o meio |

Leitura: `python3 tools/video/canal/ler_retencao.py planilha.csv respostas.json`.

## Limites
- Os dados demoram de 48 a 72 h. Vídeo com poucas visualizações pode vir sem curva.
- São 100 pontos por vídeo, não segundo a segundo. Em um vídeo de 60 s, cada ponto vale 0,6 s.
- É só YouTube. O Instagram não oferece curva por esse caminho.
- Testado com respostas simuladas; a primeira execução de verdade é a do editor.

Fontes, lidas em 26/12/2026: [métricas](https://developers.google.com/youtube/analytics/metrics), [relatórios](https://developers.google.com/youtube/analytics/channel_reports), [Apps Script](https://developers.google.com/apps-script/advanced/youtube-analytics).

**Outros caminhos vistos:** Metricool, vidIQ e Windsor.ai têm conector oficial. Não achei confirmação de que entreguem a curva por vídeo.
