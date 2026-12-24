const {execSync}=require('child_process'),fs=require('fs');
const UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
// node handover.js            the 500 most-downloaded names, writes raw.json
// node handover.js 50         the first 50
// node handover.js tsx open   just these names, writes nothing
const args=process.argv.slice(2),given=args.filter(a=>!/^\d+$/.test(a)),N=+args[0]||500;
const norm=r=>{let u=r&&(typeof r==='string'?r:r.url);if(!u||typeof u!=='string')return null;
 u=u.toLowerCase().trim().replace(/^git\+/,'').replace(/#.*$/,'').replace(/\/tree\/.*$/,'').replace(/^github:/,'github.com/').replace(/^[a-z]+:\/\//,'').replace(/^[^@\/]+@/,'').replace(/^(www\.)?github\.com[:\/]+/,'github.com/').replace(/\/+$/,'').replace(/\.git$/,'');
 if(/^[\w.-]+\/[\w.-]+$/.test(u)&&!u.startsWith('github.com'))u='github.com/'+u;return u;};
(async()=>{
 let names=given,meta={version:null};
 if(!given.length){
 meta=await(await fetch('https://registry.npmjs.org/npm-high-impact/latest',{headers:UA})).json();
 const tmp=require('os').tmpdir()+'/nhi';fs.mkdirSync(tmp,{recursive:true});
 fs.writeFileSync(tmp+'/p.tgz',Buffer.from(await(await fetch(meta.dist.tarball,{headers:UA})).arrayBuffer()));
 execSync(`tar xzf ${tmp}/p.tgz -C ${tmp}`);
 const src=fs.readFileSync(tmp+'/package/lib/top-download.js','utf8');
 names=[...src.matchAll(/^\s*'([^']+)',?$/gm)].map(m=>m[1]).slice(0,N);
 }
 console.error('list',meta.version,'names',names.length,names.slice(0,3));
 const out=[];let i=0;
 await Promise.all(Array.from({length:8},async()=>{while(i<names.length){const n=names[i++];try{
  const res=await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA});if(!res.ok){out.push({n,err:res.status});continue;}
  const d=await res.json();const vs=Object.keys(d.versions).filter(v=>d.time&&d.time[v]).sort((a,b)=>d.time[a]<d.time[b]?-1:1);
  const ev=[];let p=null;for(const v of vs){const o=d.versions[v];const m=(o.maintainers||[]).map(x=>typeof x==='string'?x.split(' ')[0]:x.name).filter(Boolean);const r=norm(o.repository);
   if(p){const P=m.length&&p.m.length&&!m.some(x=>p.m.includes(x)),R=!!(r&&p.r&&r!==p.r);if(P||R)ev.push({from:p.v,to:v,at:d.time[v],P:!!P,R,U:P&&!(r&&p.r)||undefined,pm:P?p.m:undefined,m:P?m:undefined,pr:R?p.r:undefined,r:R?r:undefined,by:o._npmUser&&o._npmUser.name});}
   p={v,m,r};}
  out.push({n,vs:vs.length,ev});
 }catch(e){out.push({n,err:String(e)});}}}));
 if(!given.length)fs.writeFileSync('raw.json',JSON.stringify({list:meta.version,at:new Date().toISOString(),out},null,1));
 const ok=out.filter(o=>!o.err),c=f=>ok.filter(o=>o.ev.some(f)).length;
 console.log({asked:names.length,read:ok.length,err:out.filter(o=>o.err).length,P:c(e=>e.P),R:c(e=>e.R),ALARM:c(e=>e.P&&e.R)});
 for(const o of out)if(o.err)console.log('NOT READ',o.n,o.err);
 for(const o of ok)for(const e of o.ev)if(e.P&&e.R)console.log(o.n,e.from,'->',e.to,e.at.slice(0,10),e.pr,'=>',e.r,'|',e.pm.join(','),'=>',e.m.join(','));
 for(const o of ok)for(const e of o.ev)if(e.U)console.log('NOT COMPARED',o.n,e.from,'->',e.to,e.at.slice(0,10),'all maintainers are new, and one side names no repository');
 if(out.some(o=>o.err))process.exitCode=3;
})();
