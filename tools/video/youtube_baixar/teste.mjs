// Testes sem rede: npm test  (ou: node --test teste.mjs)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Falha, ffprobe, idDoVideo, limpa } from './comum.mjs';
import { SITES, abrirNavegador, baixarMidia, dadosPublicos, lerArgs, linkPeloSite, noDominio, opcaoDoSite, pareceMp4, pedeVerificacao, porSites, problemasDoArquivo } from './por_sites.mjs';

const ID = '5WxDZ2YpBJ0';
const tmp = () => fs.mkdtempSync(path.join(os.tmpdir(), 'yt-sites-'));
const temFfmpeg = spawnSync('ffmpeg', ['-version']).status === 0;
const tipo = (t) => (e) => e instanceof Falha && e.tipo === t;
const resposta = (partes, h = {}, status = 200) => async () => new Response(partes && new ReadableStream({ start(c) { for (const p of partes) c.enqueue(Buffer.from(p)); c.close(); } }), { status, headers: h });
const CABECA = Buffer.from('\0\0\0\x18ftypisom\0\0\0\0', 'latin1');

test('idDoVideo aceita os links do YouTube e recusa o resto', () => {
  for (const u of [ID, `https://www.youtube.com/watch?v=${ID}&t=3`, `https://youtu.be/${ID}?si=x`, `https://www.youtube.com/shorts/${ID}`, `https://m.youtube.com/shorts/${ID}?feature=share`])
    assert.equal(idDoVideo(u), ID, u);
  for (const u of ['', 'curto', 'https://vimeo.com/1', `https://falso.com/watch?v=${ID}`, `https://notyoutu.be/${ID}`, 'https://www.youtube.com/@canal']) assert.equal(idDoVideo(u), null, u);
});

test('limpa tira caracteres de caminho e usa a reserva quando não sobra nada', () => {
  assert.equal(limpa('a/b: "c"?', ID), 'a b c');
  assert.equal(limpa('???', ID), ID);
});

test('opcaoDoSite pega a maior altura que não passa do pedido', () => {
  const [loader, notube] = SITES;
  assert.equal(opcaoDoSite(loader, 1080), '1080');
  assert.equal(opcaoDoSite(loader, 4320), '4k');
  assert.equal(opcaoDoSite(notube, 1080), 'mp4hd');
  assert.equal(opcaoDoSite(notube, 480), 'mp4'); // o notube não vai abaixo disso
});

test('a ordem alterna o servidor que converte', () => assert.notEqual(SITES[0].servidor, SITES[1].servidor));

test('noDominio exige https e o domínio exato ou subdomínio', () => {
  assert.ok(noDominio('https://pam1.savenow.to/x', ['savenow.to']));
  for (const u of ['http://savenow.to/x', 'https://savenow.to.mau.com/', 'https://malsavenow.to/', 'javascript:1', 'lixo']) assert.equal(noDominio(u, ['savenow.to']), false, u);
});

test('pedeVerificacao distingue o pedido do site do desafio dentro de anúncio', () => {
  const d = ['loader.to'], turnstile = 'https://challenges.cloudflare.com/cdn-cgi/x/turnstile/f/av0';
  const q = (pais, visivel = true) => ({ quadros: [{ url: turnstile, pais, visivel }] });
  assert.equal(pedeVerificacao(q(['https://en.loader.to/4/']), d), true);
  assert.equal(pedeVerificacao(q(['https://app.tinyadz.com/bot-detection', 'https://en.loader.to/4/']), d), false);
  assert.equal(pedeVerificacao(q(['https://en.loader.to/4/'], false), d), false);
  assert.equal(pedeVerificacao({ titulo: 'Just a moment...' }, d), true);
  assert.equal(pedeVerificacao({ texto: 'Are you a real human?.. Please, solve the challenge above' }, d), true);
  assert.equal(pedeVerificacao({ titulo: 'Loader.to', texto: 'URL Format Download' }, d), false);
});

test('problemasDoArquivo cobra vídeo, áudio, resolução e duração', () => {
  const ok = { video: 'h264 1080x1920', altura: 1920, audio: 'aac', duracao_s: 60, duracao_video_s: 60, duracao_audio_s: 60.1 };
  assert.deepEqual(problemasDoArquivo(ok, 61), []);
  assert.match(problemasDoArquivo({ ...ok, audio: null }).join(), /sem áudio/);
  assert.match(problemasDoArquivo({ ...ok, video: null }).join(), /sem vídeo/);
  assert.match(problemasDoArquivo({ ...ok, altura: 0 }).join(), /sem resolução/);
  assert.match(problemasDoArquivo(ok, 120).join(), /esperada 120/);
  assert.match(problemasDoArquivo({ ...ok, duracao_video_s: 20 }).join(), /diferentes/);
  assert.match(problemasDoArquivo({ erro: 'x' }).join(), /não leu/);
});

test('baixarMidia grava o MP4, mesmo com o cabeçalho partido em pedaços', async () => {
  const f = path.join(tmp(), 'a');
  assert.equal(await baixarMidia('https://s.savenow.to/a', f, ['savenow.to'], { buscar: resposta([CABECA.subarray(0, 5), CABECA.subarray(5), 'dados'], { 'content-length': '21' }) }), 21);
  assert.equal(fs.statSync(f).size, 21);
  assert.ok(pareceMp4(fs.readFileSync(f)));
});

test('baixarMidia recusa o que não é MP4, vazio, cortado, grande, com erro ou de outro endereço', async () => {
  const caso = async (t, url, buscar, extra = {}) => {
    const f = path.join(tmp(), 'a');
    await assert.rejects(baixarMidia(url, f, ['savenow.to'], { buscar, ...extra }), tipo(t), t);
    return f;
  };
  const u = 'https://s.savenow.to/a';
  assert.equal(fs.existsSync(await caso('nao_e_midia', u, resposta(['MZ programa executavel'], { 'content-type': 'video/mp4' }))), false);
  await caso('nao_e_midia', u, resposta(['<!doctype html><html>']));
  await caso('fluxo_vazio', u, resposta([]));
  await caso('cortado', u, resposta([CABECA], { 'content-length': '999' }));
  await caso('tamanho', u, resposta([CABECA, 'x'.repeat(50)]), { maxBytes: 30 });
  await caso('http', u, resposta(null, {}, 404));
  await caso('link_estranho', 'https://outro.com/a', resposta([CABECA]));
  await caso('link_estranho', u, resposta(null, { location: 'https://outro.com/a' }, 302));
});

test('dadosPublicos barra vídeo privado e não confunde queda do YouTube com vídeo privado', async () => {
  assert.equal((await dadosPublicos(ID, async () => Response.json({ title: 'T' }))).titulo, 'T');
  await assert.rejects(dadosPublicos(ID, resposta(null, {}, 401)), (e) => e.tipo === 'indisponivel' && e.codigo === 5);
  await assert.rejects(dadosPublicos(ID, resposta(null, {}, 500)), (e) => e.tipo === 'rede' && e.codigo === 1);
});

test('lerArgs lê o lote e recusa opção, valor e site inválidos', () => {
  const o = lerArgs(['a', 'b', '--pausa', '5', '--qualidade', 'max', '--site', 'notube', '--json']);
  assert.deepEqual([o.entradas, o.pausa, o.alvo, o.sites.map(s => s.nome), o.json], [['a', 'b'], 5, 4320, ['notube'], true]);
  for (const a of [[], ['a', '--nada', '1'], ['a', '--site', 'xis'], ['a', '--pausa', 'x'], ['a', '--pasta']]) assert.throws(() => lerArgs(a), tipo('uso'));
});

const video = (destino, audio = true) => {
  const r = spawnSync('ffmpeg', ['-y', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc=size=108x192:rate=10:duration=2', ...(audio ? ['-f', 'lavfi', '-i', 'sine=duration=2', '-c:a', 'aac'] : []), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-f', 'mp4', destino], { encoding: 'utf8' });
  assert.equal(r.status, 0, r.stderr);
};
const etapas = (extra) => ({ dadosPublicos: async () => ({ titulo: 'Curto' }), abrirNavegador: async () => ({ close: async () => {} }), linkPeloSite: async (n, s) => s.nome, ...extra });

test('porSites troca de site quando um falha e quando o arquivo é reprovado', { skip: !temFfmpeg }, async () => {
  const pasta = tmp();
  const r = await porSites(ID, { pasta, duracao: 2, etapas: etapas({
    linkPeloSite: async (n, s) => { if (s.nome === 'loader') throw new Falha('verificacao_robo', 'pediu', 7); return s.nome; },
    baixarMidia: async (href, destino) => video(destino, href !== 'notube'),
  }) });
  assert.equal(r.site, 'y2down');
  assert.deepEqual(r.tentativas.map(t => [t.site, t.tipo]), [['loader', 'verificacao_robo'], ['notube', 'verificacao']]);
  assert.deepEqual([r.video, r.altura, r.audio, r.duracao_conferida], ['h264 108x192', 192, 'aac', true]);
  assert.equal(path.basename(r.arquivo), `Curto [${ID}] (108p).mp4`);
  assert.ok(ffprobe(r.arquivo).ok);
  assert.deepEqual(fs.readdirSync(pasta), [path.basename(r.arquivo)]); // não sobra temporário
});

test('porSites diz o motivo de cada site quando nenhum entrega, e não procura site se o vídeo é privado', async () => {
  await assert.rejects(porSites(ID, { pasta: tmp(), etapas: etapas({ linkPeloSite: async () => { throw new Falha('tempo', 'demorou', 7); } }) }),
    (e) => e.codigo === 7 && e.extra.tentativas.length === SITES.length && /notube: demorou/.test(e.message));
  let abriu = false;
  await assert.rejects(porSites(ID, { pasta: tmp(), etapas: etapas({ dadosPublicos: async () => { throw new Falha('indisponivel', 'x', 5); }, abrirNavegador: async () => { abriu = true; } }) }), tipo('indisponivel'));
  assert.equal(abriu, false);
});

test('linkPeloSite preenche a página, ignora pop-up e desvio, e para em verificação de robô', async (t) => {
  let real;
  try { real = await abrirNavegador(); } catch { return t.skip('sem Playwright ou Chromium'); }
  t.after(() => real.close());
  // Páginas de mentira, servidas pelo próprio teste: nada sai para a rede.
  const falso = (html) => ({ newContext: async (o) => {
    const c = await real.newContext(o);
    await c.route('**/*', r => r.fulfill({ contentType: 'text/html', body: r.request().url().startsWith('https://en.loader.to/') ? html : '<p>anúncio</p>' }));
    return c;
  } });
  const pagina = (aoClicar) => `<input id=link><select id=format><option value=mp3>mp3<option value=1080>1080</select><button id=load onclick="${aoClicar}">ok</button><div id=r></div>`;
  const loader = SITES[0];
  const pronto = (href) => `window.open('https://anuncio.com');location.href='https://anuncio.com/desvio';r.innerHTML='<a id=x_downloadLink href=${href}'+encodeURIComponent(link.value+' '+format.value)+'>b</a>'`;
  assert.equal(await linkPeloSite(falso(pagina(pronto('https://p.savenow.to/f?'))), loader, ID, 1080, 8000), `https://p.savenow.to/f?${encodeURIComponent(`https://www.youtube.com/watch?v=${ID} 1080`)}`);
  await assert.rejects(linkPeloSite(falso(pagina(pronto('https://mau.com/f?'))), loader, ID, 1080, 8000), tipo('link_estranho'));
  await assert.rejects(linkPeloSite(falso(pagina("r.innerText='Are you a real human?'")), loader, ID, 1080, 8000), tipo('verificacao_robo'));
  await assert.rejects(linkPeloSite(falso('<title>Just a moment...</title>'), loader, ID, 1080, 8000), tipo('verificacao_robo'));
  await assert.rejects(linkPeloSite(falso(pagina('')), loader, ID, 1080, 2000), tipo('tempo'));
});

test('baixar.mjs conhece o motor sites e recusa motor inexistente', () => {
  const aqui = path.dirname(fileURLToPath(import.meta.url));
  const r = spawnSync(process.execPath, [path.join(aqui, 'baixar.mjs'), ID, '--motor', 'xis', '--pasta', tmp()], { encoding: 'utf8', env: { PATH: process.env.PATH } });
  assert.equal(r.status, 1);
  assert.match(r.stderr, /use auto, cobalt, youtubejs ou sites/);
});
