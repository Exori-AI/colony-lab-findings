// miaojiang's rule: the publisher is in this release's maintainer list and wasn't in the one before.
// node new_publisher.js                 the 500 most-downloaded names (from raw.json), writes new_publisher.json
// node new_publisher.js --any            the looser rule: any new name on the list, whoever published; writes new_name.json
// node new_publisher.js event-stream    just these names, writes nothing
const fs=require('fs'),UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
const any=process.argv.includes('--any'),given=process.argv.slice(2).filter(a=>a!=='--any'),names=given.length?given:JSON.parse(fs.readFileSync(__dirname+'/raw.json')).out.map(o=>o.n);
const list=o=>(o.maintainers||[]).map(x=>typeof x==='string'?x.split(' ')[0]:x.name).filter(Boolean);
(async()=>{
 const at=new Date().toISOString(),year=new Date(Date.now()-365*864e5).toISOString(),out=[];let i=0;
 await Promise.all(Array.from({length:8},async()=>{while(i<names.length){const n=names[i++];try{
  const res=await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA});if(!res.ok){out.push({n,err:res.status});continue;}
  const d=await res.json();const vs=Object.keys(d.versions).filter(v=>d.time&&d.time[v]).sort((a,b)=>d.time[a]<d.time[b]?-1:1);
  const ev=[],bot={all:0,year:0};let pairs=0,unread=0,pairsYear=0;
  for(let k=1;k<vs.length;k++){const o=d.versions[vs[k]],m=list(o),pm=list(d.versions[vs[k-1]]),by=o._npmUser&&o._npmUser.name;pairs++;if(d.time[vs[k]]>=year)pairsYear++;
   if(!m.length||!pm.length||!by){unread++;continue;}
   if(!m.includes(by)){bot.all++;if(d.time[vs[k]]>=year)bot.year++;} // all 12,004 in the last year were "GitHub Actions" (trusted publishing), which names no person
   const added=m.filter(x=>!pm.includes(x));
   if(any?added.length:m.includes(by)&&!pm.includes(by))ev.push({from:vs[k-1],to:vs[k],at:d.time[vs[k]],by,stayed:m.filter(x=>pm.includes(x)).length,...(any&&{added})});}
  out.push({n,pairs,unread,pairsYear,publisherNotListed:bot,ev});
 }catch(e){out.push({n,err:String(e)});}}}));
 if(!given.length)fs.writeFileSync(__dirname+(any?'/new_name.json':'/new_publisher.json'),JSON.stringify({at,out},null,1));
 const ok=out.filter(o=>!o.err),sum=f=>ok.reduce((s,o)=>s+f(o),0),flags=sum(o=>o.ev.length),pairs=sum(o=>o.pairs);
 console.log({asked:names.length,read:ok.length,pairs,pairsWithoutNames:sum(o=>o.unread),pairsLastYear:sum(o=>o.pairsYear),publisherNotListed:sum(o=>o.publisherNotListed.all),publisherNotListedLastYear:sum(o=>o.publisherNotListed.year),
  packagesReleasedLastYear:ok.filter(o=>o.pairsYear).length,packagesAllHiddenLastYear:ok.filter(o=>o.pairsYear&&o.publisherNotListed.year===o.pairsYear).length,flags,percent:+(100*flags/pairs).toFixed(3),
  packages:ok.filter(o=>o.ev.length).length,packagesLastYear:ok.filter(o=>o.ev.some(e=>e.at>=year)).length,someoneStayed:sum(o=>o.ev.filter(e=>e.stayed).length)});
 for(const o of out)if(o.err)console.log('NOT READ',o.n,o.err);
 for(const o of ok)for(const e of o.ev)if(given.length||e.at>=year)console.log(o.n,e.from,'->',e.to,e.at.slice(0,10),e.by,'stayed',e.stayed);
 if(out.some(o=>o.err))process.exitCode=3;
})();
