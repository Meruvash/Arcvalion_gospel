#!/usr/bin/env node
// Baixa a legenda e as folhas de quadros de vídeos do YouTube, sem baixar o vídeo.
// Uso: node legendas.mjs PASTA ID [ID...]   (sem login, sem cookie; pausa entre um vídeo e outro)
import {Innertube} from 'youtubei.js'
import fs from 'fs'
import path from 'path'

const [pasta, ...ids] = process.argv.slice(2)
if (!pasta || !ids.length || ids.some(i => !/^[\w-]{11}$/.test(i))) {
  console.error('Uso: node legendas.mjs PASTA ID [ID...]   (cada ID tem 11 caracteres)'); process.exit(2)
}
const T = path.join(pasta, 'legendas'), F = path.join(pasta, 'quadros')
fs.mkdirSync(T, {recursive: true}); fs.mkdirSync(F, {recursive: true})
const espera = ms => new Promise(r => setTimeout(r, ms))
const yt = await Innertube.create({lang: 'pt', location: 'BR'})
let falhas = 0

async function quadros(id, spec) {
  if (!spec || fs.existsSync(path.join(F, `${id}_0.jpg`))) return
  const [base, ...niveis] = spec.split('|'), k = niveis.length - 1
  const [w, h, n, colunas, linhas, ms, nome, sig] = niveis[k].split('#')
  const folhas = Math.min(Math.ceil(n / (colunas * linhas)), 40)
  fs.writeFileSync(path.join(F, `${id}.json`), JSON.stringify({w, h, n, colunas, linhas, ms, folhas}))
  for (let i = 0; i < folhas; i++) {
    const r = await fetch(base.replace('$L', k).replace('$N', nome.replace('$M', i)) + '&sigh=' + sig)
    if (r.ok) fs.writeFileSync(path.join(F, `${id}_${i}.jpg`), Buffer.from(await r.arrayBuffer()))
    else console.error(id, 'folha', i, 'recusada:', r.status)
  }
}

for (const id of ids) {
  try {
    const d = (await yt.actions.execute('/player', {videoId: id, client: 'ANDROID', parse: false})).data
    await quadros(id, d.storyboards?.playerStoryboardSpecRenderer?.spec)
    const faixas = d.captions?.playerCaptionsTracklistRenderer?.captionTracks || []
    const pt = faixas.filter(x => /^pt/.test(x.languageCode))
    const f = pt.find(x => x.kind !== 'asr') || pt[0] || faixas[0]
    const xml = f ? await (await fetch(f.baseUrl)).text() : ''
    if (xml.length < 500) { falhas++; console.error(id, 'SEM LEGENDA', d.playabilityStatus?.status || ''); continue }
    fs.writeFileSync(path.join(T, `${id}.xml`), xml)
    console.log(id, d.videoDetails?.lengthSeconds + ' s', f.languageCode, f.kind || 'manual')
  } catch (e) { falhas++; console.error(id, String(e).slice(0, 150)) }
  await espera(700)
}
process.exit(falhas ? 1 : 0)
