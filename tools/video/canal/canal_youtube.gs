/**
 * Canal do YouTube <-> Claude. Roda na conta do dono do canal (Google Apps Script), de 10 em 10 minutos.
 * 1) Lê os números de cada vídeo (retenção, tráfego, buscas, comentários) e grava "dados.json".
 * 2) Atende aos pedidos que o Claude deixa na pasta: publicar, editar, ler. Grava "situacao.json".
 * Não há senha nem chave aqui. Nunca apaga vídeo. Só publica com a aprovação do editor escrita no pedido.
 * Instalação: docs/video/canal/LIGAR_CANAL.md. Rode "ligar" uma vez.
 */
var PASTA = 'YouTube do canal';
var ORIGEM = /^https:\/\/raw\.githubusercontent\.com\/meruvash\/arcvalion_gospel\/[0-9a-f]{40}\/[^?#]+$/i; // endereço que não muda de conteúdo
var YT = 'https://www.googleapis.com/youtube/v3/', SUBIR = 'https://www.googleapis.com/upload/youtube/v3/';
var NUMEROS = 'https://youtubeanalytics.googleapis.com/v2/reports?';
var PEDACO = 16 * 1024 * 1024; // múltiplo de 256 KB; o Google aceita até 50 MB por chamada
var TEMPO = 240000;            // o Google corta o programa em 6 minutos
var RESUMO = 'views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained';
var CURVAS = 'audienceWatchRatio,relativeRetentionPerformance,startedWatching,stoppedWatching,totalSegmentImpressions';

function ligar() {
  var c = canal_();
  prop_().setProperty('canal', c.id);
  prop_().deleteProperty('lido');
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('ciclo').timeBased().everyMinutes(10).create();
  pasta_();
  Logger.log('LIGADO. Canal: ' + c.snippet.title + '. Se nao for o canal certo, rode "desligar" e avise.');
  ciclo();
}

function desligar() {
  ScriptApp.getProjectTriggers().forEach(function (t) { ScriptApp.deleteTrigger(t); });
  Logger.log('Desligado. Nada mais sera lido nem publicado.');
}

function ciclo() {
  var trava = LockService.getScriptLock();
  if (!trava.tryLock(1000)) return;
  try {
    var fim = Date.now() + TEMPO;
    pedidos_(fim);
    if (Date.now() < fim - 60000 && precisaLer_()) lerTudo_(fim);
  } finally { trava.releaseLock(); }
}

// uma vez por dia, depois das 6 h de Brasilia; ou logo, se foi ligado agora ou se houve pedido de leitura
function precisaLer_() {
  var lido = prop_().getProperty('lido');
  return !lido || (lido !== dia_() && new Date().getUTCHours() >= 9);
}

/* ---------- pedidos ---------- */

function pedidos_(fim) {
  var arqs = [], it = pasta_().getFiles();
  while (it.hasNext()) { var f = it.next(); if (/^pedido-.*\.json$/.test(f.getName()) && !f.isTrashed()) arqs.push(f); }
  arqs.sort(function (a, b) { return a.getName() < b.getName() ? -1 : 1; });
  var tudo = {}, mudou = false;
  arqs.forEach(function (a) {
    var chave = 'p:' + a.getId(), e = JSON.parse(prop_().getProperty(chave) || '{}'), antes = JSON.stringify(e);
    if (e.etapa !== 'pronto' && e.etapa !== 'parado' && Date.now() < fim) {
      try {
        var p = JSON.parse(a.getBlob().getDataAsString('UTF-8'));
        var salvar = function () { prop_().setProperty(chave, JSON.stringify(e)); };
        ({ publicar: publicar_, editar: editar_, ler: pedirLeitura_ }[p.tipo] || function () { parar_('tipo de pedido desconhecido'); })(p, e, salvar, fim);
        e.erro = ''; e.falhas = 0;
      } catch (x) {
        e.erro = String(x.message || x).slice(0, 400);
        e.falhas = (e.falhas || 0) + 1;
        if (x.parar || e.falhas >= 5) e.etapa = 'parado';
      }
      e.quando = new Date().toISOString();
      prop_().setProperty(chave, JSON.stringify(e));
      mudou = mudou || JSON.stringify(e) !== antes;
    }
    var limpo = {}; Object.keys(e).forEach(function (k) { if (k !== 'sessao') limpo[k] = e[k]; });
    tudo[a.getName()] = limpo;
  });
  if (mudou) gravar_('situacao.json', { gravado: new Date().toISOString(), pedidos: tudo });
}

function pedirLeitura_(p, e) { prop_().deleteProperty('lido'); prop_().deleteProperty('lendo'); e.etapa = 'pronto'; }

/** O vídeo sobe sempre como privado. Só depois de processado e com capa ele é agendado ou aberto. */
function publicar_(p, e, salvar, fim) {
  if (!e.etapa) {
    var teste = p.privacidade === 'private';
    if (!teste && (p.aprovado_por_editor !== true || !p.aprovacao)) parar_('falta a aprovacao do editor');
    if (!p.titulo || p.titulo.length > 100 || /[<>]/.test(p.titulo + p.descricao)) parar_('titulo ou descricao invalidos');
    if (typeof p.para_criancas !== 'boolean' || typeof p.conteudo_ia !== 'boolean') parar_('falta dizer para_criancas e conteudo_ia');
    if (!teste && !p.capa_url) parar_('falta a capa');
    if (p.quando && isNaN(Date.parse(p.quando))) parar_('data invalida');
    if (!(p.bytes > 0)) parar_('falta o tamanho do video');
    [p.video_url].concat(p.capa_url || []).forEach(function (u) { if (!ORIGEM.test(u)) parar_('endereco de arquivo nao permitido'); });
    var ja = prop_().getProperties();
    Object.keys(ja).forEach(function (k) { if (k.indexOf('p:') === 0 && JSON.parse(ja[k]).origem === p.video_url) parar_('este arquivo ja foi enviado; use um pedido de editar'); });
    canalCerto_();
    var r = chamar_('post', SUBIR + 'videos?uploadType=resumable&part=snippet,status,paidProductPlacementDetails', {
      snippet: { title: p.titulo, description: p.descricao || '', tags: p.etiquetas || [], categoryId: String(p.categoria || 27), defaultLanguage: 'pt-BR', defaultAudioLanguage: 'pt-BR' },
      status: status_(p, 'private'), paidProductPlacementDetails: { hasPaidProductPlacement: false }
    }, { 'X-Upload-Content-Length': String(p.bytes), 'X-Upload-Content-Type': 'video/mp4' });
    e.sessao = cab_(r, 'location'); e.pos = 0; e.etapa = 'enviando'; e.origem = p.video_url;
    if (!e.sessao) { e.etapa = ''; e.origem = ''; throw new Error('o YouTube nao abriu o envio'); }
    salvar();
  }
  if (e.etapa === 'enviando') enviar_(p, e, salvar, fim);
  if (e.etapa === 'processando') {
    var v = JSON.parse(chamar_('get', YT + 'videos?part=status,processingDetails&id=' + e.video).getContentText()).items[0];
    if (!v) parar_('o video sumiu do canal');
    if (/failed|rejected|deleted/.test(v.status.uploadStatus)) parar_('o YouTube recusou o video: ' + (v.status.failureReason || v.status.rejectionReason || v.status.uploadStatus));
    var pd = (v.processingDetails || {}).processingStatus;
    if (pd === 'failed' || pd === 'terminated') parar_('o YouTube nao conseguiu processar o video');
    if (pd !== 'succeeded') return;
    e.etapa = 'capa'; salvar();
  }
  if (e.etapa === 'capa') {
    if (p.capa_url) capa_(e.video, p.capa_url);
    e.etapa = 'legenda'; salvar();
  }
  if (e.etapa === 'legenda') { // legenda e playlist nao seguram a publicacao: se falharem, vira aviso
    e.etapa = 'liberar'; salvar();
    if (p.legenda) aviso_(e, 'legenda', function () { legenda_(e.video, p.legenda); });
    if (p.playlist) aviso_(e, 'playlist', function () {
      chamar_('post', YT + 'playlistItems?part=snippet', { snippet: { playlistId: p.playlist, resourceId: { kind: 'youtube#video', videoId: e.video } } });
    });
    salvar();
  }
  if (e.etapa === 'liberar') {
    if (p.privacidade === 'private') { e.etapa = 'pronto'; e.visivel = 'privado'; return; }
    var futuro = p.quando && Date.parse(p.quando) > Date.now() + 60000, s = status_(p, futuro ? 'private' : 'public');
    if (futuro) s.publishAt = new Date(p.quando).toISOString();
    var ok = JSON.parse(chamar_('put', YT + 'videos?part=status', { id: e.video, status: s }).getContentText()).status;
    if (futuro ? !ok.publishAt : ok.privacyStatus !== 'public') throw new Error('o YouTube nao aceitou a publicacao');
    e.visivel = futuro ? 'agendado para ' + p.quando : 'publico';
    e.etapa = p.comentario ? 'comentar' : 'pronto'; salvar();
  }
  if (e.etapa === 'comentar') {
    if (p.quando && Date.now() < Date.parse(p.quando) + 120000) return;
    var a = JSON.parse(chamar_('get', YT + 'videos?part=status&id=' + e.video).getContentText()).items[0];
    if (!a || a.status.privacyStatus !== 'public') return;
    e.etapa = 'pronto'; e.visivel = 'publico'; salvar(); // marca antes: se a resposta se perder, nao comenta duas vezes
    aviso_(e, 'comentario', function () {
      chamar_('post', YT + 'commentThreads?part=snippet', { snippet: { videoId: e.video, topLevelComment: { snippet: { textOriginal: p.comentario } } } });
    });
  }
}

function enviar_(p, e, salvar, fim) {
  // retomada: pergunta ao YouTube ate onde chegou, para nunca subir o mesmo video duas vezes
  if (e.comecou) { if (respostaEnvio_(e, put_(e.sessao, null, 'bytes */' + p.bytes))) return salvar(); }
  while (Date.now() < fim) {
    var ate = Math.min(e.pos + PEDACO, p.bytes) - 1;
    var r = UrlFetchApp.fetch(p.video_url, { headers: { Range: 'bytes=' + e.pos + '-' + ate }, muteHttpExceptions: true });
    var b = r.getBlob();
    if (r.getResponseCode() !== 206 || String(cab_(r, 'content-range')).split('/')[1] !== String(p.bytes)) throw new Error('o arquivo do video nao veio inteiro');
    e.comecou = true; salvar();
    if (respostaEnvio_(e, put_(e.sessao, b, 'bytes ' + e.pos + '-' + ate + '/' + p.bytes))) return salvar();
    salvar();
  }
}

/** true quando o vídeo terminou de subir. */
function respostaEnvio_(e, r) {
  var c = r.getResponseCode();
  if (c === 200 || c === 201) { e.video = JSON.parse(r.getContentText()).id; e.etapa = 'processando'; delete e.sessao; return true; }
  if (c === 308) { var f = /-(\d+)$/.exec(cab_(r, 'range') || ''); e.pos = f ? Number(f[1]) + 1 : 0; return false; }
  if (c === 404 || c === 410) parar_('o envio expirou; conferir no canal se o video subiu antes de pedir de novo');
  throw new Error('envio: ' + c + ' ' + r.getContentText().slice(0, 200));
}

function put_(url, blob, faixa) {
  var o = { method: 'put', headers: { Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), 'Content-Range': faixa }, muteHttpExceptions: true, followRedirects: false, contentType: 'video/mp4', payload: blob || '' };
  return UrlFetchApp.fetch(url, o);
}

/** Muda título, descrição, etiquetas, capa ou visibilidade de um vídeo que já está no canal. */
function editar_(p, e) {
  if (p.aprovado_por_editor !== true || !p.aprovacao) parar_('falta a aprovacao do editor');
  canalCerto_();
  if (p.titulo || p.descricao !== undefined || p.etiquetas) {
    var s = JSON.parse(chamar_('get', YT + 'videos?part=snippet&id=' + p.video).getContentText()).items[0].snippet;
    e.antes = { titulo: s.title, descricao: s.description.slice(0, 3000) }; // para poder voltar atras
    var novo = { title: p.titulo || s.title, description: p.descricao === undefined ? s.description : p.descricao, tags: p.etiquetas || s.tags || [], categoryId: s.categoryId };
    if (s.defaultLanguage) novo.defaultLanguage = s.defaultLanguage;
    if (s.defaultAudioLanguage) novo.defaultAudioLanguage = s.defaultAudioLanguage;
    chamar_('put', YT + 'videos?part=snippet', { id: p.video, snippet: novo });
  }
  if (p.capa_url) { if (!ORIGEM.test(p.capa_url)) parar_('endereco de arquivo nao permitido'); capa_(p.video, p.capa_url); }
  if (p.privacidade) {
    if (typeof p.conteudo_ia !== 'boolean' || typeof p.para_criancas !== 'boolean') parar_('falta dizer para_criancas e conteudo_ia');
    chamar_('put', YT + 'videos?part=status', { id: p.video, status: status_(p, p.privacidade) });
  }
  e.video = p.video; e.etapa = 'pronto';
}

function status_(p, visivel) {
  return { privacyStatus: visivel, selfDeclaredMadeForKids: p.para_criancas, containsSyntheticMedia: p.conteudo_ia, embeddable: true, license: 'youtube', publicStatsViewable: true };
}

function capa_(video, url) {
  var r = UrlFetchApp.fetch(url, { muteHttpExceptions: true });
  if (r.getResponseCode() !== 200) throw new Error('a capa nao veio');
  chamar_('post', SUBIR + 'thumbnails/set?uploadType=media&videoId=' + video, r.getBlob().setContentType(/\.png$/i.test(url) ? 'image/png' : 'image/jpeg'));
}

function legenda_(video, srt) {
  var l = '=====limite' + Date.now(), meta = JSON.stringify({ snippet: { videoId: video, language: 'pt-BR', name: '', isDraft: false } });
  var corpo = '--' + l + '\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n' + meta + '\r\n--' + l + '\r\nContent-Type: application/octet-stream\r\n\r\n' + srt + '\r\n--' + l + '--';
  chamar_('post', SUBIR + 'captions?uploadType=multipart&part=snippet', Utilities.newBlob(corpo).setContentType('multipart/related; boundary="' + l + '"'));
}

/* ---------- leitura ---------- */

function lerTudo_(fim) {
  var hoje = dia_(), d = prop_().getProperty('dados') === '1' ? lerArquivo_('dados.json') || {} : {};
  var c = canal_(), novo = prop_().getProperty('lendo') !== hoje;
  d.videos = d.videos || {};
  if (novo) {
    d.canal = { nome: c.snippet.title, inscritos: c.statistics.subscriberCount, views: c.statistics.viewCount, videos: c.statistics.videoCount };
    var de = { startDate: antes_(90), endDate: hoje };
    d.publico = tabela_(de, 'viewerPercentage', 'ageGroup,gender');
    d.aparelhos = tabela_(de, 'views,estimatedMinutesWatched', 'deviceType');
    d.dias = tabela_(de, 'views,engagedViews,estimatedMinutesWatched,subscribersGained', 'day');
    Object.keys(d.videos).forEach(function (k) { d.videos[k].lido = ''; });
    prop_().setProperty('lendo', hoje);
  }
  var faltam = 0, cota = { legendas: 12 }; // cada legenda custa 250 das 10.000 unidades do dia; o resto fica para publicar
  videos_(c.contentDetails.relatedPlaylists.uploads).forEach(function (v) {
    var x = d.videos[v.id] || {};
    if (x.lido === hoje) return;
    if (Date.now() > fim) { faltam++; return; }
    d.videos[v.id] = video_(v, x, hoje, cota);
  });
  d.gravado = new Date().toISOString();
  gravar_('dados.json', d);
  prop_().setProperty('dados', '1');
  if (!faltam) { prop_().setProperty('lido', hoje); prop_().deleteProperty('lendo'); }
  Logger.log(Object.keys(d.videos).length + ' videos na leitura, ' + faltam + ' ficaram para daqui a 10 minutos.');
}

function video_(v, x, hoje, cota) {
  var f = 'video==' + v.id, per = { startDate: v.publicado, endDate: hoje, filters: f };
  var y = { titulo: v.titulo, publicado: v.publicado, publicado_em: v.publicado_em, segundos: v.segundos, lido: hoje };
  y.resumo = tabela_(per, RESUMO);
  y.curva = tabela_(per, CURVAS, 'elapsedVideoTimeRatio');
  if (y.curva.erro) y.curva = tabela_(per, 'audienceWatchRatio,relativeRetentionPerformance', 'elapsedVideoTimeRatio');
  y.trafego = tabela_(per, 'views,engagedViews,estimatedMinutesWatched', 'insightTrafficSourceType');
  y.inscritos = tabela_(per, 'views,averageViewPercentage', 'subscribedStatus');
  y.dias = tabela_({ startDate: v.publicado > antes_(60) ? v.publicado : antes_(60), endDate: hoje, filters: f }, 'views,engagedViews,averageViewPercentage', 'day');
  y.buscas = tabela_({ startDate: v.publicado, endDate: hoje, filters: f + ';insightTrafficSourceType==YT_SEARCH', maxResults: 25, sort: '-views' }, 'views', 'insightTrafficSourceDetail');
  y.comentarios = tentar_(function () { // sem o nome de quem comentou
    return (JSON.parse(chamar_('get', YT + 'commentThreads?part=snippet&maxResults=50&order=relevance&textFormat=plainText&videoId=' + v.id).getContentText()).items || []).map(function (i) {
      var s = i.snippet.topLevelComment.snippet; return { texto: s.textDisplay.slice(0, 400), curtidas: s.likeCount };
    });
  });
  // a fala, com o tempo, para saber a frase em que a pessoa saiu; baixa uma vez so
  y.legenda = typeof x.legenda === 'string' ? x.legenda : tentar_(function () {
    if (cota.legendas-- <= 0) return { erro: 'fica para amanha' };
    var l = JSON.parse(chamar_('get', YT + 'captions?part=snippet&videoId=' + v.id).getContentText()).items.filter(function (i) { return /^pt/i.test(i.snippet.language); });
    l.sort(function (a, b) { return (a.snippet.trackKind === 'asr') - (b.snippet.trackKind === 'asr'); });
    return l.length ? chamar_('get', YT + 'captions/' + l[0].id + '?tfmt=srt').getContentText().slice(0, 60000) : { erro: 'sem legenda ainda' };
  });
  return y;
}

/** Consulta de números: {colunas: [...], linhas: [[...]]} ou {erro}. */
function tabela_(periodo, metricas, dimensoes) {
  return tentar_(function () {
    var q = { ids: 'channel==MINE', metrics: metricas };
    Object.keys(periodo).forEach(function (k) { q[k] = periodo[k]; });
    if (dimensoes) q.dimensions = dimensoes;
    var r = JSON.parse(chamar_('get', NUMEROS + Object.keys(q).map(function (k) { return k + '=' + encodeURIComponent(q[k]); }).join('&')).getContentText());
    return { colunas: r.columnHeaders.map(function (c) { return c.name; }), linhas: (r.rows || []).map(function (l) {
      return l.map(function (n) { return typeof n === 'number' ? Math.round(n * 10000) / 10000 : n; });
    }) };
  });
}

function videos_(lista) {
  var saida = [], pagina = '';
  do {
    var p = JSON.parse(chamar_('get', YT + 'playlistItems?part=contentDetails&maxResults=50&playlistId=' + lista + (pagina ? '&pageToken=' + pagina : '')).getContentText());
    var ids = p.items.map(function (i) { return i.contentDetails.videoId; });
    if (ids.length) JSON.parse(chamar_('get', YT + 'videos?part=snippet,contentDetails,status&id=' + ids.join(',')).getContentText()).items.forEach(function (v) {
      if (v.status.privacyStatus === 'public') saida.push({ id: v.id, titulo: v.snippet.title, publicado: v.snippet.publishedAt.slice(0, 10), publicado_em: v.snippet.publishedAt, segundos: segundos_(v.contentDetails.duration) });
    });
    pagina = p.nextPageToken;
  } while (pagina);
  return saida;
}

/* ---------- miudezas ---------- */

function chamar_(metodo, url, corpo, cabecalhos) {
  var h = { Authorization: 'Bearer ' + ScriptApp.getOAuthToken() };
  Object.keys(cabecalhos || {}).forEach(function (k) { h[k] = cabecalhos[k]; });
  var o = { method: metodo, headers: h, muteHttpExceptions: true };
  if (corpo) { if (typeof corpo.getBytes === 'function') { o.payload = corpo; o.contentType = corpo.getContentType(); } else { o.payload = JSON.stringify(corpo); o.contentType = 'application/json; charset=UTF-8'; } }
  var r = UrlFetchApp.fetch(url, o), c = r.getResponseCode();
  if (c < 200 || c > 299) {
    var m = r.getContentText(); try { m = JSON.parse(m).error.message; } catch (x) { }
    throw new Error(c + ': ' + String(m).slice(0, 300));
  }
  return r;
}

function canal_() {
  var i = JSON.parse(chamar_('get', YT + 'channels?part=snippet,contentDetails,statistics&mine=true').getContentText()).items;
  if (!i || !i.length) throw new Error('Esta conta nao tem canal. Rode de novo e escolha o canal na tela do Google.');
  return i[0];
}

function canalCerto_() { if (canal_().id !== prop_().getProperty('canal')) parar_('o canal mudou desde que o programa foi ligado'); }

function pasta_() {
  // so na raiz do proprio Drive: pasta de mesmo nome compartilhada por outra pessoa nao vale
  var it = DriveApp.getRootFolder().getFoldersByName(PASTA);
  while (it.hasNext()) { var p = it.next(); if (!p.isTrashed()) return p; }
  return DriveApp.createFolder(PASTA);
}

function arquivo_(nome) {
  var it = pasta_().getFilesByName(nome);
  while (it.hasNext()) { var a = it.next(); if (!a.isTrashed()) return a; }
  return null;
}

function gravar_(nome, obj) {
  var a = arquivo_(nome), t = JSON.stringify(obj);
  if (a) a.setContent(t); else pasta_().createFile(nome, t, 'application/json');
}

function lerArquivo_(nome) { var a = arquivo_(nome); return a ? JSON.parse(a.getBlob().getDataAsString('UTF-8')) : null; }
function cab_(r, nome) { var h = r.getAllHeaders(), k = Object.keys(h).filter(function (x) { return x.toLowerCase() === nome; })[0]; return k ? h[k] : ''; }
function parar_(m) { var x = new Error(m); x.parar = true; throw x; }
function tentar_(f) { try { return f(); } catch (x) { return { erro: String(x.message || x) }; } }
function aviso_(e, nome, f) { var r = tentar_(f); if (r && r.erro) (e.avisos = e.avisos || []).push(nome + ': ' + r.erro); }
function prop_() { return PropertiesService.getScriptProperties(); }
function dia_() { return new Date().toISOString().slice(0, 10); }
function antes_(n) { return new Date(Date.now() - n * 86400000).toISOString().slice(0, 10); }
function segundos_(iso) {
  var m = /P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/.exec(iso) || [];
  return (+m[1] || 0) * 86400 + (+m[2] || 0) * 3600 + (+m[3] || 0) * 60 + (+m[4] || 0);
}
