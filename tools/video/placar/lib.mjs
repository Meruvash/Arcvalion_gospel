// lê páginas públicas do YouTube, sem login e sem chave (biblioteca youtubei.js já instalada em ../youtube_baixar)
import {createRequire} from 'module'; import {pathToFileURL} from 'url'
const r=createRequire(new URL('../youtube_baixar/x.js',import.meta.url)); const {Innertube}=await import(pathToFileURL(r.resolve('youtubei.js')).href)
export const yt=await Innertube.create({lang:'pt',location:'BR',retrieve_player:false})
const parte=j=>{const p=(j.metadata?.metadata?.metadata_rows||[]).flatMap(r=>r.metadata_parts||[]).map(p=>p.text?.text||'');return p.find(x=>/^[\d.,]+\s*(mil|mi|bi)?$/i.test(x.replace(/\u00a0/g,' ')))}
export const quando=j=>(j.metadata?.metadata?.metadata_rows||[]).flatMap(r=>r.metadata_parts||[]).map(p=>p.text?.text||'').find(x=>/^há/.test(x))
export const ver=j=>{const q=parte(j);if(q)j={x:q+' visualiza'};const t=JSON.stringify(j).replace(/\u00a0/g,' ');const m=t.match(/([\d.,]+) ?(mil|mi|bi)?(?: de)? visualiza/i);if(!m)return null;return m[2]?Math.round(parseFloat(m[1].replace(',','.'))*{mil:1e3,mi:1e6,bi:1e9}[m[2]]):parseInt(m[1].replace(/[.,]/g,''))}
export const tit=j=>j.title?.text||j.metadata?.title?.text||(j.accessibility_text||'').replace(/, [\d.,]+.*$/,'')
export const vid=j=>j.video_id||j.content_id||(j.entity_id||'').replace('shorts-shelf-item-','')
export const dur=j=>(JSON.stringify(j).match(/"text":"((?:\d+:)?\d+:\d\d)"/)||[])[1]
