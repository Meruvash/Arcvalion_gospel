// Google de mentira para testar tools/video/canal/canal_youtube.gs sem tocar em canal nenhum.
const fs = require('fs'), vm = require('vm'), path = require('path'), assert = require('assert');
const FONTE = fs.readFileSync(path.join(__dirname, '../tools/video/canal/canal_youtube.gs'), 'utf8');
const URLV = 'https://raw.githubusercontent.com/meruvash/arcvalion_gospel/' + 'a'.repeat(40) + '/x/v.mp4';
const MB = 1048576, TOTAL = 40 * MB;
const PEDIDO = { tipo: 'publicar', aprovado_por_editor: true, aprovacao: 'pode postar', titulo: 'T', descricao: 'D', video_url: URLV, capa_url: URLV.replace('v.mp4', 'c.jpg'), bytes: TOTAL, para_criancas: false, conteudo_ia: true };

function mundo(opc = {}) {
  const props = {}, arqs = [], log = [], yt = { videos: {}, pos: 0, criados: 0, comentarios: 0, sessoes: 0 };
  let relogio = Date.parse('2026-12-28T12:00:00Z');
  const blob = (t, tipo, n) => ({ getDataAsString: () => t, getBytes: () => t, getContentType: () => tipo, setContentType(x) { tipo = x; return this; }, n });
  const arq = (nome, t) => { const a = { getId: () => nome, getName: () => nome, isTrashed: () => false, getBlob: () => blob(a.t), setContent(x) { a.t = x; }, t }; arqs.push(a); return a; };
  const it = l => ({ hasNext: () => l.length > 0, next: () => l.shift() });
  const pasta = { isTrashed: () => false, getFiles: () => it([...arqs]), getFilesByName: n => it(arqs.filter(a => a.getName() === n)), createFile: arq };
  const resp = (c, corpo, h = {}, n) => ({ getResponseCode: () => c, getContentText: () => typeof corpo === 'string' ? corpo : JSON.stringify(corpo), getAllHeaders: () => h, getBlob: () => blob('', 'x', n) });
  const terminou = () => { if (!yt.id) { yt.id = 'V' + (++yt.criados); yt.videos[yt.id] = { status: { ...yt.meta.status, uploadStatus: 'uploaded' }, processa: 0 }; } return resp(200, { id: yt.id }); };
  const fetch = (url, o = {}) => {
    const m = (o.method || 'get').toLowerCase(), q = new URL(url), j = () => JSON.parse(o.payload);
    log.push(m + ' ' + q.pathname); relogio += 500;
    if (url === URLV) { const [a, b] = o.headers.Range.slice(6).split('-').map(Number); relogio += opc.lento || 0; return resp(206, '', { 'Content-Range': `bytes ${a}-${b}/${TOTAL}` }, b - a + 1); }
    if (q.host === 'raw.githubusercontent.com') return resp(200, '');
    if (url === 'https://sessao') {
      const f = o.headers['Content-Range'];
      if (opc.expira) return resp(404, '');
      if (f.startsWith('bytes */')) return yt.pos === TOTAL ? terminou() : resp(308, '', yt.pos ? { Range: 'bytes=0-' + (yt.pos - 1) } : {});
      const [, a, b] = /bytes (\d+)-(\d+)/.exec(f).map(Number);
      assert.equal(a, yt.pos); assert.equal(o.payload.n, b - a + 1); yt.pos = b + 1;
      if (opc.perde === yt.pos) { opc.perde = 0; throw new Error('conexao caiu'); }
      return yt.pos === TOTAL ? terminou() : resp(308, '', { range: 'bytes=0-' + b });
    }
    if (q.pathname.endsWith('/channels')) return resp(200, { items: [{ id: opc.outro ? 'OUTRO' : 'CANAL', snippet: { title: 'Canal' }, statistics: {}, contentDetails: { relatedPlaylists: { uploads: 'UU' } } }] });
    if (q.pathname.endsWith('/upload/youtube/v3/videos')) { yt.meta = j(); yt.pos = 0; yt.id = ''; yt.sessoes++; return resp(200, '', { Location: 'https://sessao' }); }
    if (q.pathname.endsWith('/thumbnails/set')) { if (opc.capaRuim) return resp(403, { error: { message: 'capa recusada' } }); yt.capa = (yt.capa || 0) + 1; return resp(200, {}); }
    if (q.pathname.endsWith('/commentThreads') && m === 'post') { yt.comentarios++; return resp(200, {}); }
    if (q.pathname.endsWith('/commentThreads')) return resp(200, { items: [{ snippet: { topLevelComment: { snippet: { textDisplay: 'bom', likeCount: 1, authorDisplayName: 'Fulano' } } } }] });
    if (q.pathname.endsWith('/playlistItems')) return resp(200, { items: [{ contentDetails: { videoId: 'A' } }] });
    if (q.pathname.endsWith('/captions')) return resp(200, { items: [{ id: 'L', snippet: { language: 'pt', trackKind: 'asr' } }] });
    if (q.pathname.endsWith('/captions/L')) return resp(200, '1\n00:00:00,000 --> 00:00:02,000\noi');
    if (q.pathname.endsWith('/videos') && m === 'put') { const b = j(), v = yt.videos[b.id]; if (b.status) v.status = { ...v.status, ...b.status }; if (b.snippet) v.snippet = b.snippet; return resp(200, { status: v.status }); }
    if (q.pathname.endsWith('/videos')) {
      const id = q.searchParams.get('id');
      if (id === 'A') return resp(200, { items: [{ id, snippet: { title: 'Antigo', description: 'velha', categoryId: '27', publishedAt: '2026-12-01T10:00:00Z' }, contentDetails: { duration: 'PT1M' }, status: { privacyStatus: 'public' } }] });
      const v = yt.videos[id]; v.processa++;
      return resp(200, { items: [{ id, status: v.status, processingDetails: { processingStatus: v.processa > 1 ? 'succeeded' : 'processing' } }] });
    }
    if (q.host === 'youtubeanalytics.googleapis.com') return resp(200, { columnHeaders: [{ name: 'x' }], rows: [[0.123456]] });
    throw new Error('chamada inesperada: ' + url);
  };
  class D extends Date { constructor(...a) { a.length ? super(...a) : super(relogio); } static now() { return relogio; } }
  const P = { getProperty: k => k in props ? props[k] : null, setProperty: (k, v) => { props[k] = String(v); }, deleteProperty: k => { delete props[k]; }, getProperties: () => ({ ...props }) };
  const gat = { timeBased: () => gat, everyMinutes: () => gat, create: () => gat };
  const c = vm.createContext({ Date: D, JSON, Math, String, Number, Object, Error, encodeURIComponent, isNaN,
    Logger: { log() { } }, PropertiesService: { getScriptProperties: () => P }, LockService: { getScriptLock: () => ({ tryLock: () => true, releaseLock() { } }) },
    ScriptApp: { getOAuthToken: () => 't', getProjectTriggers: () => [], newTrigger: () => gat, deleteTrigger() { } },
    DriveApp: { getRootFolder: () => ({ getFoldersByName: () => it([pasta]) }) }, UrlFetchApp: { fetch }, Utilities: { newBlob: t => blob(t, '') } });
  vm.runInContext(FONTE, c);
  c.ligar();
  return { c, yt, log, arq, props, passa: min => { relogio += min * 60000; }, ler: n => JSON.parse(arqs.find(a => a.getName() === n).t), est(n = 'pedido-1.json') { return this.ler('situacao.json').pedidos[n]; }, rodar(n) { while (n--) { c.ciclo(); relogio += 600000; } } };
}
const casos = {
  'publica completo, uma vez so'() {
    const m = mundo(); m.arq('pedido-1.json', JSON.stringify({ ...PEDIDO, comentario: 'E voce?' })); m.rodar(1);
    assert.equal(m.yt.videos.V1.status.privacyStatus, 'private'); m.rodar(4);
    assert.equal(m.yt.videos.V1.status.privacyStatus, 'public'); assert.equal(m.yt.videos.V1.status.containsSyntheticMedia, true);
    assert.deepEqual([m.yt.criados, m.yt.capa, m.yt.comentarios, m.est().etapa], [1, 1, 1, 'pronto']); assert(!('sessao' in m.est()));
  },
  'agenda e so comenta depois de no ar'() {
    const m = mundo(); m.arq('pedido-1.json', JSON.stringify({ ...PEDIDO, comentario: 'x', quando: '2026-12-28T15:00:00-03:00' })); m.rodar(3);
    assert.equal(m.yt.videos.V1.status.publishAt, '2026-12-28T18:00:00.000Z'); assert.equal(m.yt.videos.V1.status.privacyStatus, 'private'); assert.equal(m.yt.comentarios, 0);
    m.passa(400); m.yt.videos.V1.status.privacyStatus = 'public'; m.rodar(2); assert.equal(m.yt.comentarios, 1); assert.equal(m.est().etapa, 'pronto');
  },
  'conexao cai no ultimo pedaco: nao duplica'() { const m = mundo({ perde: TOTAL }); m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.rodar(5); assert.deepEqual([m.yt.criados, m.yt.sessoes, m.est().etapa], [1, 1, 'pronto']); },
  'conexao cai no meio: retoma'() { const m = mundo({ perde: 16 * MB }); m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.rodar(5); assert.deepEqual([m.yt.criados, m.est().etapa], [1, 'pronto']); },
  'acaba o tempo: continua na proxima'() { const m = mundo({ lento: 130000 }); m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.rodar(6); assert.deepEqual([m.yt.criados, m.yt.sessoes, m.est().etapa], [1, 1, 'pronto']); },
  'envio expirado para e nao recomeca'() { const m = mundo({ expira: true }); m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.rodar(3); assert.deepEqual([m.yt.sessoes, m.est().etapa], [1, 'parado']); },
  'capa recusada: nada vai ao ar'() { const m = mundo({ capaRuim: true }); m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.rodar(9); assert.equal(m.yt.videos.V1.status.privacyStatus, 'private'); assert.equal(m.est().etapa, 'parado'); },
  'sem aprovacao, sem capa, endereco de fora ou outro canal: nao envia'() {
    for (const d of [{ aprovado_por_editor: false }, { aprovacao: '' }, { capa_url: '' }, { video_url: 'https://exemplo.com/v.mp4' }, { video_url: URLV.replace('a'.repeat(40), 'main') }, { conteudo_ia: undefined }]) {
      const m = mundo(); m.arq('pedido-1.json', JSON.stringify({ ...PEDIDO, ...d })); m.rodar(2); assert.equal(m.yt.sessoes, 0, JSON.stringify(d)); assert.equal(m.est().etapa, 'parado');
    }
    const o = {}, m = mundo(o); o.outro = true; m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.rodar(1); assert.equal(m.yt.sessoes, 0);
  },
  'teste privado dispensa aprovacao e fica privado'() { const m = mundo(); m.arq('pedido-1.json', JSON.stringify({ ...PEDIDO, aprovado_por_editor: false, privacidade: 'private' })); m.rodar(5); assert.equal(m.yt.videos.V1.status.privacyStatus, 'private'); assert.equal(m.est().visivel, 'privado'); },
  'mesmo arquivo pedido duas vezes: so um video'() { const m = mundo(); m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.arq('pedido-2.json', JSON.stringify(PEDIDO)); m.rodar(5); assert.equal(m.yt.criados, 1); assert.equal(m.est('pedido-2.json').etapa, 'parado'); },
  'pedido estragado nao trava os outros'() { const m = mundo(); m.arq('pedido-0.json', '{'); m.arq('pedido-1.json', JSON.stringify(PEDIDO)); m.rodar(6); assert.equal(m.est('pedido-0.json').etapa, 'parado'); assert.equal(m.est().etapa, 'pronto'); },
  'editar guarda o texto antigo'() { const m = mundo(); m.yt.videos.A = { status: {} }; m.arq('pedido-1.json', JSON.stringify({ tipo: 'editar', aprovado_por_editor: true, aprovacao: 'ok', video: 'A', titulo: 'Novo' })); m.rodar(1); assert.equal(m.yt.videos.A.snippet.title, 'Novo'); assert.equal(m.yt.videos.A.snippet.description, 'velha'); assert.equal(m.est().antes.titulo, 'Antigo'); },
  'le uma vez por dia, sem nome de quem comentou'() {
    const m = mundo(), d = m.ler('dados.json'); assert.equal(d.videos.A.segundos, 60); assert.match(d.videos.A.legenda, /oi/); assert(!JSON.stringify(d).includes('Fulano')); assert.equal(d.videos.A.curva.linhas[0][0], 0.1235);
    const n = m.log.length; m.rodar(3); assert.equal(m.log.length, n); m.passa(1440); m.rodar(1); assert(m.log.length > n); assert.equal(m.log.filter(l => l.endsWith('/captions/L')).length, 1);
  },
};
for (const [n, f] of Object.entries(casos)) { try { f(); } catch (e) { console.error('FALHOU: ' + n + '\n' + e.stack); process.exitCode = 1; } }
if (!process.exitCode) console.log(Object.keys(casos).length + ' casos OK');
