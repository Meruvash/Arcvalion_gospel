// Funções usadas pelo baixar.mjs e pelo por_sites.mjs.
import { spawnSync } from 'node:child_process';

export class Falha extends Error { constructor(tipo, msg, codigo, extra = {}) { super(msg); this.tipo = tipo; this.codigo = codigo; this.extra = extra; } }

export const idDoVideo = (u) => {
  const valido = (id) => (/^[\w-]{11}$/.test(id || '') ? id : null);
  if (valido(u)) return u;
  let x;
  try { x = new URL(u); } catch { return null; }
  const host = x.hostname.replace(/^(www|m|music)\./, '');
  if (host === 'youtu.be') return valido(x.pathname.slice(1).split('/')[0]);
  if (host !== 'youtube.com' && host !== 'youtube-nocookie.com') return null;
  if (x.searchParams.get('v')) return valido(x.searchParams.get('v'));
  return valido((x.pathname.match(/^\/(?:shorts|embed|live|v)\/([^/]+)/) || [])[1]);
};

export const limpa = (s, reserva) => (s || reserva).replace(/[\\/:*?"<>|\n\r]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 150) || reserva;

export function ffprobe(arq) {
  // O arquivo vem de terceiros: só o protocolo file, para o contêiner não conseguir puxar nada da rede.
  const r = spawnSync('ffprobe', ['-v', 'error', '-protocol_whitelist', 'file', '-show_entries', 'format=duration,size:stream=codec_type,codec_name,width,height,duration', '-of', 'json', arq], { encoding: 'utf8' });
  if (r.status !== 0) return { ok: false, erro: (r.stderr || '').trim().slice(0, 300) };
  const j = JSON.parse(r.stdout);
  const v = j.streams.find(s => s.codec_type === 'video'), a = j.streams.find(s => s.codec_type === 'audio');
  const dur = parseFloat(j.format?.duration || '0');
  return { ok: Boolean(v && a && dur > 0), video: v ? `${v.codec_name} ${v.width}x${v.height}` : null, altura: v?.height || 0, audio: a?.codec_name || null, duracao_s: dur, bytes: Number(j.format?.size || 0),
    duracao_video_s: Number(v?.duration) || null, duracao_audio_s: Number(a?.duration) || null };
}
