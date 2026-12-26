/**
 * Retenção do YouTube -> planilha no Google Drive.
 * Roda na conta do dono do canal, pelo Google Apps Script. Só lê; não muda nada no canal.
 * Não há senha nem chave aqui. A planilha fica privada, na conta de quem rodou.
 *
 * Serviços a ligar (botão + em "Serviços"): YouTube Data API v3 e YouTube Analytics API.
 * Rode a função "atualizar". Para repetir sozinho todo dia, rode uma vez "ligarAutomatico".
 */
var NOME = 'Retencao YouTube';
var CURVAS = ['audienceWatchRatio', 'relativeRetentionPerformance', 'startedWatching', 'stoppedWatching', 'totalSegmentImpressions'];
var RESUMO = ['views', 'engagedViews', 'averageViewDuration', 'averageViewPercentage', 'likes', 'comments', 'shares', 'subscribersGained'];
var CABECALHO = ['video', 'titulo', 'publicado', 'segundos', 'lido_em'].concat(RESUMO, CURVAS, ['erro']);

function atualizar() {
  var inicio = Date.now(), hoje = dia_(new Date());
  var aba = planilha_().getSheets()[0];
  if (aba.getLastRow() === 0) aba.appendRow(CABECALHO);
  var linhas = {};
  aba.getDataRange().getValues().slice(1).forEach(function (l, i) {
    linhas[l[0]] = { linha: i + 2, lido: String(l[4]) };
  });
  var canal = YouTube.Channels.list('snippet,contentDetails', { mine: true }).items[0];
  Logger.log('Canal: ' + canal.snippet.title);
  var feitos = 0, faltam = 0;
  videos_(canal.contentDetails.relatedPlaylists.uploads).forEach(function (v) {
    var antes = linhas[v.id];
    if (antes && antes.lido === hoje) return;
    if (Date.now() - inicio > 280000) { faltam++; return; } // o Google corta em 6 minutos
    var l = [v.id, v.titulo, v.publicado, v.segundos, hoje].concat(numeros_(v, hoje));
    if (antes) aba.getRange(antes.linha, 1, 1, l.length).setValues([l]); else aba.appendRow(l);
    feitos++;
  });
  Logger.log(feitos + ' videos lidos, ' + faltam + ' ficaram para a proxima vez. Planilha: ' + planilha_().getUrl());
}

function ligarAutomatico() {
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('atualizar').timeBased().everyDays(1).atHour(6).create();
  atualizar();
}

function numeros_(v, hoje) {
  var erros = [], base = { ids: 'channel==MINE', startDate: v.publicado, endDate: hoje, filters: 'video==' + v.id };
  var pedir = function (metricas, dimensao) {
    var p = { metrics: metricas.join(',') };
    Object.keys(base).forEach(function (k) { p[k] = base[k]; });
    if (dimensao) p.dimensions = dimensao;
    try { return YouTubeAnalytics.Reports.query(p).rows || []; } catch (e) { erros.push(e.message); return []; }
  };
  var r = pedir(RESUMO)[0] || RESUMO.map(function () { return ''; });
  var c = pedir(CURVAS, 'elapsedVideoTimeRatio');
  if (!c.length) c = pedir(CURVAS.slice(0, 2), 'elapsedVideoTimeRatio'); // se o Google recusar as cinco juntas, ficam as duas principais
  // cada curva vira uma celula com 100 numeros separados por ;
  var curvas = CURVAS.map(function (_, k) {
    return c.length && c[0].length > k + 1 ? 'c:' + c.map(function (l) { return Math.round(l[k + 1] * 10000) / 10000; }).join(';') : '';
  });
  return r.concat(curvas, [erros.join(' | ')]);
}

function videos_(lista) {
  var saida = [], pagina;
  do {
    var p = YouTube.PlaylistItems.list('contentDetails', { playlistId: lista, maxResults: 50, pageToken: pagina });
    var ids = p.items.map(function (i) { return i.contentDetails.videoId; });
    if (ids.length) YouTube.Videos.list('snippet,contentDetails,status', { id: ids.join(',') }).items.forEach(function (v) {
      if (v.status.privacyStatus === 'public') saida.push({
        id: v.id, titulo: v.snippet.title, publicado: v.snippet.publishedAt.slice(0, 10), segundos: segundos_(v.contentDetails.duration)
      });
    });
    pagina = p.nextPageToken;
  } while (pagina);
  return saida;
}

function segundos_(iso) {
  var m = /P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/.exec(iso) || [];
  return (+m[1] || 0) * 86400 + (+m[2] || 0) * 3600 + (+m[3] || 0) * 60 + (+m[4] || 0);
}

function dia_(d) { return d.toISOString().slice(0, 10); }

function planilha_() {
  var prop = PropertiesService.getScriptProperties(), id = prop.getProperty('planilha');
  if (id) return SpreadsheetApp.openById(id);
  var p = SpreadsheetApp.create(NOME);
  p.getSheets()[0].getRange('A:Z').setNumberFormat('@'); // texto puro: datas e curvas ficam como foram lidas
  prop.setProperty('planilha', p.getId());
  return p;
}
