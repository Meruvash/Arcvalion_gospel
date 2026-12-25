// node canais.mjs ID ID... -> can.json: todos os Shorts dos canais, com visualizações. O 1º quadro exato de cada um: https://i.ytimg.com/vi/ID/frame0.jpg
import {yt} from './lib.mjs'
import fs from 'fs'
const views=s=>{const m=String(s).match(/([\d.,]+)\s*(mil|mi|milhão|milhões|bi)?\s*(?:de\s+)?visualiza/i);if(!m)return 0;const n=parseFloat(m[1].replace(/\./g,'').replace(',','.')),u=(m[2]||'').toLowerCase();return Math.round(n*(u==='mil'?1e3:u.startsWith('mi')?1e6:1))}
const ids=process.argv.slice(2)   // um vídeo qualquer de cada canal
const C={}
await Promise.all(ids.map(async id=>{try{const r=await yt.actions.execute('/next',{videoId:id});const s=JSON.stringify(r.data);const c=s.match(/"videoOwnerRenderer".*?"browseId":"(UC[\w-]{22})"/)?.[1]||s.match(/"browseId":"(UC[\w-]{22})"/)?.[1];if(!c||C[c])return;C[c]={de:id};const ch=await yt.getChannel(c);let p=await ch.getShorts();const L=[];for(let k=0;k<3;k++){for(const j of p.videos){const t=j.accessibility_text||'',i=JSON.stringify(j).match(/"(?:videoId|video_id)":"([\w-]{11})"/)?.[1]||(j.entity_id||'').match(/([\w-]{11})$/)?.[1];L.push({id:i,n:views(t)||views((j.overlay_metadata?.secondary_text?.text||'')+' visualiza'),t:t.slice(0,80)})}if(!p.has_continuation)break;p=await p.getContinuation()}C[c]={de:id,nome:ch.metadata?.title,L}}catch(e){console.log(id,String(e).slice(0,120))}}))
fs.writeFileSync('can.json',JSON.stringify(C));for(const c in C){const x=C[c];if(!x.L)continue;const a=x.L.map(v=>v.n).filter(Boolean).sort((a,b)=>b-a);console.log(c,x.nome,'n',a.length,'max',a[0],'med',a[a.length>>1],'min',a.at(-1))}
