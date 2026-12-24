const {execSync}=require('child_process'),fs=require('fs');
const UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
// How often does a package that published with proof of origin (npm "provenance") publish a release without it?
// node proof.js            the 500 most-downloaded names, writes proof.json
// node proof.js semver     just these names, writes nothing. Exit 3: at least one name couldn't be read
const args=process.argv.slice(2),given=args.filter(a=>!/^\d+$/.test(a)),N=+args[0]||500;
const num=v=>v.split('-')[0].split('.').map(Number),above=(a,b)=>{for(let i=0;i<3;i++)if(a[i]!==b[i])return a[i]>b[i];return false;};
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
  const d=await res.json(),vs=Object.keys(d.versions).filter(v=>d.time&&d.time[v]).sort((a,b)=>d.time[a]<d.time[b]?-1:1);
  const proof=v=>!!((d.versions[v].dist||{}).attestations||{}).provenance,by=v=>(d.versions[v]._npmUser||{}).name;
  const lost=[];let p=null,top=[-1,-1,-1],topProof=false,topV=null;
  for(const v of vs){const has=proof(v),pre=v.includes('-');
   // any: the release just before this one had proof. line: so did the highest version so far, and this one is higher (no old branch, no prerelease)
   const any=p&&proof(p)&&!has,line=!pre&&above(num(v),top)&&topProof&&!has;
   if(any||line)lost.push({from:line?topV:p,to:v,at:d.time[v],any:!!any,line:!!line,by:[by(line?topV:p),by(v)]});
   if(!pre&&above(num(v),top)){top=num(v);topProof=has;topV=v;}p=v;}
  const tag=(d['dist-tags']||{}).latest;
  out.push({n,vs:vs.length,withProof:vs.filter(proof).length,latest:tag,latestProof:!!d.versions[tag]&&proof(tag),lost});
 }catch(e){out.push({n,err:String(e)});}}}));
 if(!given.length)fs.writeFileSync('proof.json',JSON.stringify({list:meta.version,at:new Date().toISOString(),out},null,1));
 const ok=out.filter(o=>!o.err),c=f=>ok.filter(f).length,sum=f=>ok.reduce((a,o)=>a+f(o),0);
 console.log({asked:names.length,read:ok.length,releases:sum(o=>o.vs),latestHasProof:c(o=>o.latestProof),everHadProof:c(o=>o.withProof),
  packagesAny:c(o=>o.lost.some(e=>e.any)),stopsAny:sum(o=>o.lost.filter(e=>e.any).length),packagesLine:c(o=>o.lost.some(e=>e.line)),stopsLine:sum(o=>o.lost.filter(e=>e.line).length)});
 for(const o of out)if(o.err)console.log('NOT READ',o.n,o.err);
 for(const o of ok)for(const e of o.lost)if(e.line)console.log(o.n,e.from,'->',e.to,e.at.slice(0,10),'published by',e.by.join(' then '),o.latestProof?'':'| latest has none either');
 if(out.some(o=>o.err))process.exitCode=3;
})();
