#!/usr/bin/env node
// Baixa vídeo PÚBLICO do YouTube por sites públicos de download, abertos num Chromium sem tela (Playwright).
// Decisão do responsável editorial em 24/12/2026. O link do vídeo vai para o site; nenhum outro dado é enviado.
// Vários sites em ordem: se um falhar ou pedir verificação de robô, passa para o próximo.
// Uso: node por_sites.mjs <url ou id> [mais urls...] [--pasta DIR] [--qualidade 1080|1440|2160|max] [--site loader|notube|y2down]
//                         [--duracao SEGUNDOS] [--limite SEGUNDOS] [--pausa SEGUNDOS] [--json]
// Limites fixos: sem login, sem cookies guardados, sem resolver CAPTCHA, sem trocar user-agent, sem aceitar termos,
// sem abrir pop-up nem anúncio, e só aceita arquivo que comece como MP4.
// Saída: 0 verificado · 5 vídeo não é público · 7 nenhum site entregou · 1 outro erro. No lote, 7 se algum item falhar.
import { spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import { Falha, ffprobe, idDoVideo, limpa } from './comum.mjs';

const MAX_BYTES = 4 * 1024 ** 3;
const dormir = (ms) => new Promise(r => setTimeout(r, ms));

// ------------------------------------------------------------------ sites
// dominios: onde a página pode navegar. midia: de onde o arquivo pode vir. servidor: quem converte de fato
// (loader.to e y2down.cc usam o mesmo; por isso o notube fica entre os dois).
const SAVENOW = {
  servidor: 'savenow.to', midia: ['savenow.to'],
  alturas: { 2160: '4k', 1440: '1440', 1080: '1080', 720: '720', 480: '480', 360: '360' },
};
export const SITES = [
  { ...SAVENOW, nome: 'loader', url: 'https://en.loader.to/4/', dominios: ['loader.to'],
    campo: '#link', formato: '#format', botao: '#load', link: 'a[id$="_downloadLink"]' },
  { nome: 'notube', servidor: 'notube.net', url: 'https://notube.net/en/youtube-app-487', dominios: ['notube.net'], midia: ['notube.net'],
    alturas: { 1440: 'mp42k', 1080: 'mp4hd', 720: 'mp4' },
    campo: '#keyword', formato: '#myDropdown', menu: '#fmtBtn', botao: '#submit-button', link: '#downloadButton' },
  { ...SAVENOW, nome: 'y2down', url: 'https://y2down.cc/enir/', dominios: ['y2down.cc'],
    campo: '#download-url', formato: 'select:visible', botao: '#load', link: 'a.dl-card__btn' },
];

/** Opção do site com a maior altura que não passa do pedido (ou a menor que ele tem). */
export function opcaoDoSite(site, alvo) {
  const hs = Object.keys(site.alturas).map(Number).sort((a, b) => b - a);
  return site.alturas[hs.find(h => h <= alvo) ?? hs.at(-1)];
}

export const noDominio = (url, dominios) => {
  try {
    const u = new URL(url);
    return u.protocol === 'https:' && dominios.some(d => u.hostname === d || u.hostname.endsWith('.' + d));
  } catch { return false; }
};

/** MP4 começa com a caixa "ftyp" no byte 4. Qualquer outra coisa (HTML, zip, executável) é recusada. */
export const pareceMp4 = (buf) => buf.length >= 12 && buf.subarray(4, 8).toString('latin1') === 'ftyp';

const RE_DESAFIO = /challenges\.cloudflare\.com|\/recaptcha\/(api2|enterprise)\/(anchor|bframe)|hcaptcha\.com/;
/**
 * O SITE está pedindo verificação de robô? Quadro de desafio dentro de anúncio não conta: loader.to e y2down
 * exibem uma rede de anúncios que carrega o Turnstile para uso dela, e a conversão não depende disso.
 * quadros: [{ url, pais: [url do pai, avô...], visivel }]
 */
export function pedeVerificacao({ titulo = '', texto = '', quadros = [] }, dominios) {
  if (/^just a moment|attention required|verify you are human/i.test(titulo)) return true;
  if (/are you a real human|solve the challenge|verify (that )?you are (a )?human|confirm you.?re not a (ro)?bot/i.test(texto)) return true;
  return quadros.some(q => q.visivel && RE_DESAFIO.test(q.url) && q.pais.every(p => noDominio(p, dominios) || RE_DESAFIO.test(p)));
}

/** Confere o resultado do ffprobe. Devolve a lista de problemas (vazia = aprovado). */
export function problemasDoArquivo(p, duracaoEsperada = 0) {
  if (p.erro) return [`o ffprobe não leu o arquivo (${p.erro})`];
  const l = [];
  if (!p.video) l.push('sem vídeo');
  if (!p.audio) l.push('sem áudio');
  if (!(p.duracao_s > 0)) l.push('sem duração');
  if (p.video && !(p.altura > 0)) l.push('sem resolução');
  const folga = (d) => Math.max(2, d * 0.02);
  if (p.duracao_video_s && p.duracao_audio_s && Math.abs(p.duracao_video_s - p.duracao_audio_s) > folga(p.duracao_s))
    l.push(`vídeo (${p.duracao_video_s.toFixed(1)} s) e áudio (${p.duracao_audio_s.toFixed(1)} s) com durações diferentes`);
  if (duracaoEsperada > 0 && Math.abs(p.duracao_s - duracaoEsperada) > folga(duracaoEsperada))
    l.push(`duração ${p.duracao_s.toFixed(1)} s, esperada ${duracaoEsperada} s`);
  return l;
}

// ------------------------------------------------------------------ navegador
export async function abrirNavegador() {
  const req = createRequire(import.meta.url);
  let pw;
  for (const nome of ['playwright', 'playwright-core']) { try { pw = req(nome); break; } catch { /* tenta o próximo */ } }
  if (!pw) throw new Falha('sem_playwright', 'Playwright não encontrado (na nuvem já vem instalado; em outra máquina, instale-o com o Chromium)', 1);
  const proxy = process.env.HTTPS_PROXY || process.env.https_proxy;
  return pw.chromium.launch(proxy ? { proxy: { server: proxy } } : {});
}

async function estadoDaPagina(p) {
  const quadros = [];
  for (const f of p.frames()) {
    if (!RE_DESAFIO.test(f.url())) continue;
    const pais = [];
    for (let x = f.parentFrame(); x; x = x.parentFrame()) pais.push(x.url());
    const caixa = await f.frameElement().then(e => e.boundingBox()).catch(() => null);
    quadros.push({ url: f.url(), pais, visivel: Boolean(caixa && caixa.width > 1 && caixa.height > 1) });
  }
  return { titulo: await p.title().catch(() => ''), texto: await p.evaluate(() => document.body?.innerText.slice(0, 5000) || '').catch(() => ''), quadros };
}

/** Cola o link no site, pede o MP4 e devolve o endereço do arquivo pronto. */
export async function linkPeloSite(navegador, site, id, alvo, limiteMs) {
  const ctx = await navegador.newContext({ acceptDownloads: false, serviceWorkers: 'block' });
  try {
    const p = await ctx.newPage();
    ctx.on('page', q => { if (q !== p) q.close().catch(() => {}); });
    p.on('dialog', d => d.dismiss().catch(() => {}));
    // Anúncio não pode levar a página para outro endereço ('aborted' cancela sem trocar a página por uma tela de erro).
    await p.route('**/*', (rota) => {
      const r = rota.request();
      return r.isNavigationRequest() && r.frame() === p.mainFrame() && !noDominio(r.url(), site.dominios) ? rota.abort('aborted') : rota.fallback();
    });
    const barrar = async () => {
      if (pedeVerificacao(await estadoDaPagina(p), site.dominios)) throw new Falha('verificacao_robo', 'o site pediu verificação de robô; não é resolvida, passa para o próximo', 7);
    };
    const resp = await p.goto(site.url, { waitUntil: 'domcontentloaded', timeout: 30000 })
      .catch(e => { throw new Falha('site_fora', `não abriu ${new URL(site.url).hostname}: ${e.message.split('\n')[0]}`, 7); });
    await dormir(1500);
    await barrar();
    if (resp && resp.status() >= 400) throw new Falha('site_fora', `${new URL(site.url).hostname} respondeu ${resp.status()}`, 7);
    const opcao = opcaoDoSite(site, alvo);
    try {
      await p.fill(site.campo, `https://www.youtube.com/watch?v=${id}`, { timeout: 10000 });
      if (site.menu) {
        await p.click(site.menu, { timeout: 5000 });
        await p.click(`[role=option][data-value="${opcao}"]`, { timeout: 5000 });
      } else await p.selectOption(site.formato, opcao, { timeout: 5000 });
      await p.click(site.botao, { timeout: 10000 });
    } catch (e) { await barrar(); throw new Falha('layout', `a página mudou ou não respondeu: ${e.message.split('\n')[0]}`, 7); }
    for (const fim = Date.now() + limiteMs; Date.now() < fim;) {
      await dormir(1500);
      const href = await p.$$eval(site.link, es => es.map(e => e.href).find(h => /^https:/.test(h) && !h.endsWith('#')) || '').catch(() => '');
      if (href) {
        if (!noDominio(href, site.midia)) throw new Falha('link_estranho', `o site apontou para um endereço fora da lista: ${new URL(href).hostname}`, 7);
        return href;
      }
      await barrar();
    }
    throw new Falha('tempo', `o site não terminou a conversão em ${Math.round(limiteMs / 1000)} s`, 7);
  } finally { await ctx.close().catch(() => {}); }
}

// ------------------------------------------------------------------ arquivo
/** Baixa em fluxo. Recusa redirecionamento para fora da lista, conteúdo que não é MP4 e transferência cortada ou parada. */
export async function baixarMidia(url, destino, midia, { buscar = fetch, paradaMs = 60000, maxBytes = MAX_BYTES } = {}) {
  const ctl = new AbortController();
  let relogio;
  const vivo = () => { clearTimeout(relogio); relogio = setTimeout(() => ctl.abort(), paradaMs); };
  let fd;
  try {
    vivo();
    let r;
    for (let salto = 0; ; salto++) {
      if (!noDominio(url, midia)) throw new Falha('link_estranho', 'o arquivo foi redirecionado para um endereço fora da lista', 7);
      r = await buscar(url, { redirect: 'manual', signal: ctl.signal });
      const para = r.status >= 300 && r.status < 400 && r.headers.get('location');
      if (!para) break;
      if (salto >= 5) throw new Falha('http', 'redirecionamentos demais', 7);
      url = new URL(para, url).href;
    }
    if (!r.ok || !r.body) throw new Falha('http', `o servidor do arquivo respondeu ${r.status}`, 7);
    const total = r.headers.get('content-encoding') ? 0 : Number(r.headers.get('content-length')) || 0;
    if (total > maxBytes) throw new Falha('tamanho', 'arquivo maior que o limite', 7);
    let n = 0, inicio = Buffer.alloc(0);
    for await (const pedaco of r.body) {
      vivo();
      let b = Buffer.from(pedaco);
      n += b.length;
      if (n > maxBytes) throw new Falha('tamanho', 'arquivo maior que o limite', 7);
      if (fd === undefined) {
        inicio = Buffer.concat([inicio, b]);
        if (inicio.length < 12) continue;
        if (!pareceMp4(inicio)) throw new Falha('nao_e_midia', `o site entregou algo que não é MP4 (${r.headers.get('content-type') || 'sem tipo'}); nada foi gravado`, 7);
        fd = fs.openSync(destino, 'w', 0o600);
        b = inicio;
      }
      fs.writeSync(fd, b);
    }
    if (fd === undefined) throw new Falha('fluxo_vazio', `o site entregou ${n} byte(s)`, 7);
    if (total && n !== total) throw new Falha('cortado', `download cortado (${n} de ${total} bytes)`, 7);
    return n;
  } catch (e) {
    if (e instanceof Falha) throw e;
    if (ctl.signal.aborted) throw new Falha('tempo', `transferência parada por ${paradaMs / 1000} s`, 7);
    throw new Falha('rede', `falha na transferência: ${e.cause?.code || e.message}`, 7);
  } finally { clearTimeout(relogio); if (fd !== undefined) fs.closeSync(fd); }
}

/** oEmbed público do YouTube: dá o título e confirma que o vídeo existe e não é privado, antes de mandar o link a terceiros. */
export async function dadosPublicos(id, buscar = fetch) {
  let r;
  try { r = await buscar(`https://www.youtube.com/oembed?format=json&url=${encodeURIComponent(`https://www.youtube.com/watch?v=${id}`)}`, { signal: AbortSignal.timeout(15000) }); }
  catch (e) { throw new Falha('rede', `não foi possível confirmar que o vídeo é público: ${e.cause?.code || e.message}`, 1); }
  if ([400, 401, 403, 404].includes(r.status)) throw new Falha('indisponivel', `vídeo privado, removido ou inexistente (oEmbed respondeu ${r.status}); o link não foi enviado a nenhum site`, 5);
  if (!r.ok) throw new Falha('rede', `não foi possível confirmar que o vídeo é público (oEmbed respondeu ${r.status})`, 1);
  return { titulo: (await r.json()).title };
}

// ------------------------------------------------------------------ fluxo
/**
 * Tenta os sites em ordem até um arquivo passar na conferência.
 * `etapas` troca as funções de rede nos testes.
 */
export async function porSites(id, { pasta = '.', alvo = 1080, duracao = 0, limiteMs = 300000, sites = SITES, navegador = null, log = () => {}, etapas = {} } = {}) {
  const f = { dadosPublicos, abrirNavegador, linkPeloSite, baixarMidia, ...etapas };
  const { titulo } = await f.dadosPublicos(id);
  fs.mkdirSync(pasta, { recursive: true });
  const nav = navegador || await f.abrirNavegador();
  const tentativas = [];
  try {
    for (const site of sites) {
      const t0 = Date.now(), bruto = path.join(pasta, `.${id}.${site.nome}.baixando`), pronto = `${bruto}.mp4`;
      const seg = () => Number(((Date.now() - t0) / 1000).toFixed(1));
      try {
        log('site_inicio', { site: site.nome });
        const href = await f.linkPeloSite(nav, site, id, alvo, limiteMs);
        const espera_s = seg();
        await f.baixarMidia(href, bruto, site.midia);
        // Regrava só a trilha de vídeo e a de áudio, sem recodificar: o que mais vier no arquivo fica de fora.
        const ff = spawnSync('ffmpeg', ['-v', 'error', '-y', '-protocol_whitelist', 'file', '-f', 'mov', '-i', bruto, '-map', '0:v:0', '-map', '0:a:0', '-map_metadata', '-1', '-map_chapters', '-1', '-c', 'copy', '-movflags', '+faststart', pronto], { encoding: 'utf8' });
        if (ff.status !== 0) throw new Falha('verificacao', `arquivo sem vídeo e áudio utilizáveis: ${(ff.stderr || String(ff.error)).trim().slice(0, 200)}`, 7);
        const p = ffprobe(pronto), ruins = problemasDoArquivo(p, duracao);
        if (ruins.length) throw new Falha('verificacao', `arquivo reprovado: ${ruins.join('; ')}`, 7);
        const arquivo = path.join(pasta, `${limpa(titulo, id)} [${id}] (${Math.min(...p.video.match(/\d+x\d+$/)[0].split("x"))}p).mp4`);
        fs.renameSync(pronto, arquivo);
        const { duracao_video_s, duracao_audio_s, ...resumo } = p;
        const res = { arquivo, ...resumo, site: site.nome, segundos: seg(), espera_s, duracao_conferida: duracao > 0, tentativas };
        log('site_ok', { site: site.nome, segundos: res.segundos });
        return res;
      } catch (e) {
        const x = e instanceof Falha ? e : new Falha('inesperado', String(e.message || e).split('\n')[0], 7);
        tentativas.push({ site: site.nome, tipo: x.tipo, motivo: x.message, segundos: seg() });
        log('site_falha', tentativas.at(-1));
      } finally { for (const a of [bruto, pronto]) fs.rmSync(a, { force: true }); }
    }
  } finally { if (!navegador) await nav.close().catch(() => {}); }
  throw new Falha('sites', `nenhum site entregou o vídeo (${tentativas.map(t => `${t.site}: ${t.motivo}`).join(' | ')})`, 7, { tentativas });
}

export function lerArgs(argv) {
  const o = { pasta: process.cwd(), qualidade: '1080', site: null, duracao: 0, limite: 300, pausa: 20, json: false, entradas: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i], nome = a.slice(2);
    if (a === '--json') o.json = true;
    else if (a.startsWith('--')) {
      if (!(nome in o) || nome === 'entradas') throw new Falha('uso', `opção desconhecida: ${a}`, 1);
      if (argv[i + 1] === undefined) throw new Falha('uso', `falta o valor de ${a}`, 1);
      o[nome] = argv[++i];
    } else o.entradas.push(a);
  }
  for (const n of ['duracao', 'limite', 'pausa']) if (!((o[n] = Number(o[n])) >= 0)) throw new Falha('uso', `--${n} precisa ser um número`, 1);
  o.alvo = o.qualidade === 'max' ? 4320 : parseInt(o.qualidade, 10) || 1080;
  o.sites = o.site ? SITES.filter(s => s.nome === o.site) : SITES;
  if (!o.sites.length) throw new Falha('uso', `site desconhecido: ${o.site} (use ${SITES.map(s => s.nome).join(', ')})`, 1);
  if (!o.entradas.length) throw new Falha('uso', 'uso: node por_sites.mjs <url> [mais urls...] [--pasta DIR] [--qualidade 1080|max] [--site NOME] [--pausa 20] [--json]', 1);
  return o;
}

async function principal() {
  const o = lerArgs(process.argv.slice(2));
  if (process.env.HTTPS_PROXY || process.env.https_proxy) {
    const { EnvHttpProxyAgent, setGlobalDispatcher } = await import('undici');
    setGlobalDispatcher(new EnvHttpProxyAgent());
  }
  const log = (evento, d) => console.error(`[${evento}]`, JSON.stringify(d));
  const itens = [], nav = await abrirNavegador();
  try {
    for (const [i, url] of o.entradas.entries()) {
      if (i) await dormir(o.pausa * 1000);
      try {
        const id = idDoVideo(url);
        if (!id) throw new Falha('url_invalida', `não reconheci um vídeo do YouTube em: ${url}`, 1);
        itens.push({ ok: true, motor: 'sites', ...await porSites(id, { pasta: o.pasta, alvo: o.alvo, duracao: o.duracao, limiteMs: o.limite * 1000, sites: o.sites, navegador: nav, log }) });
      } catch (e) {
        const codigo = e.codigo ?? 1;
        itens.push({ ok: false, codigo, url, falhas: [{ motor: 'sites', tipo: e.tipo || 'inesperado', mensagem: e.message, codigo, ...e.extra }] });
      }
      const r = itens.at(-1);
      if (!o.json) console.log(r.ok ? `VERIFICADO: ${r.arquivo} · ${r.video} + ${r.audio} · ${r.duracao_s.toFixed(1)} s · ${(r.bytes / 1e6).toFixed(1)} MB · ${r.site}` : `NÃO BAIXADO (código ${r.codigo}): ${r.falhas[0].mensagem}`);
    }
  } finally { await nav.close().catch(() => {}); }
  // Um vídeo: mesmo formato do baixar.mjs. Vários: { ok, itens }.
  if (o.json) console.log(JSON.stringify(itens.length === 1 ? itens[0] : { ok: itens.every(i => i.ok), itens }));
  return itens.length === 1 ? itens[0].codigo ?? 0 : itens.every(i => i.ok) ? 0 : 7;
}

if (process.argv[1] && import.meta.url === pathToFileURL(fs.realpathSync(process.argv[1])).href)
  principal().then(c => process.exit(c), e => { console.error(e.message); process.exit(e.codigo ?? 1); });
