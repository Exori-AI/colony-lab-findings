// node staged.js            the same 500 names as raw.json, writes staged.json
// node staged.js tsx open   just these names, writes nothing
// Like handover.js, but compares each release with the k releases before it, not only the last one.
const fs=require('fs'),path=require('path');
const UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'},KS=[1,2,3,5,10,20];
const src=fs.readFileSync(path.join(__dirname,'handover.js'),'utf8');
const norm=new Function(src.slice(src.indexOf('const norm='),src.indexOf('(async'))+'return norm')();
const names=l=>(l||[]).map(x=>typeof x==='string'?x.split(' ')[0]:x.name).filter(Boolean);
function stops(rel,k){ // rel: [{v,at,m,r}] in publish order
 const out=[];let was=false;
 rel.forEach((c,i)=>{let from=null;
  for(let j=i-1;j>=Math.max(0,i-k);j--){const p=rel[j];
   if(c.m.length&&p.m.length&&c.r&&p.r&&c.r!==p.r&&!c.m.some(x=>p.m.includes(x))){from=p;break;}}
  if(from&&!was)out.push({from:from.v,to:c.v,at:c.at,pr:from.r,r:c.r,pm:from.m,m:c.m});
  was=!!from;});
 return out;}
module.exports={stops};
if(require.main===module)(async()=>{
 const given=process.argv.slice(2),list=given.length?given:JSON.parse(fs.readFileSync(path.join(__dirname,'raw.json'))).out.map(o=>o.n);
 const out=[];let i=0;
 await Promise.all(Array.from({length:8},async()=>{while(i<list.length){const n=list[i++];try{
  const res=await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA});if(!res.ok){out.push({n,err:res.status});continue;}
  const d=await res.json(),rel=Object.keys(d.versions).filter(v=>d.time&&d.time[v]).sort((a,b)=>d.time[a]<d.time[b]?-1:1).map(v=>({v,at:d.time[v],m:names(d.versions[v].maintainers),r:norm(d.versions[v].repository)}));
  out.push({n,vs:rel.length,k:Object.fromEntries(KS.map(k=>[k,stops(rel,k)]))});
 }catch(e){out.push({n,err:String(e)});}}}));
 const ok=out.filter(o=>!o.err);
 console.log('asked',list.length,'read',ok.length,'releases compared',ok.reduce((s,o)=>s+Math.max(0,o.vs-1),0));
 for(const k of KS)console.log(`k=${k}`.padEnd(5),ok.reduce((s,o)=>s+o.k[k].length,0),'stops in',ok.filter(o=>o.k[k].length).length,'packages');
 for(const o of ok)for(const s of o.k[5])if(!o.k[1].length)console.log('only with k>1:',o.n,s.from,'->',s.to,s.at.slice(0,10),s.pr,'=>',s.r,'|',s.pm.join(','),'=>',s.m.join(','));
 for(const o of out)if(o.err)console.log('NOT READ',o.n,o.err);
 if(!given.length)fs.writeFileSync('staged.json',JSON.stringify({at:new Date().toISOString(),out},null,1));
 if(ok.length<out.length)process.exitCode=3;
})();
