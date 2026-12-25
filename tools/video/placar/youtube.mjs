// visualizações públicas de um canal: node youtube.mjs [@canal] [quantos] -> tipo, visualizações, id, título. Números acima de mil vêm arredondados pelo YouTube.
import {yt,ver,tit,vid,dur} from './lib.mjs'
const [canal='@Dr.Pelicioni',n='15']=process.argv.slice(2); const e=await yt.resolveURL('https://www.youtube.com/'+canal), ch=await yt.getChannel(e.payload.browseId)
console.log(new Date().toISOString(),ch.metadata?.title)
for(const k of['getShorts','getVideos'])try{for(const j of (await ch[k]()).videos.slice(0,+n))console.log(k==='getShorts'?'curto':'longo',ver(j),vid(j),dur(j)||'',tit(j))}catch(x){console.log(k,'sem resposta:',String(x).slice(0,80))}
