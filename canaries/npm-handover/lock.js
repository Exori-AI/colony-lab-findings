// node lock.js [package-lock.json]
// For every package in the lockfile: does npm's latest release share no maintainer with the version you have,
// AND point at a different repository? Reads npm's public registry, installs nothing, needs no key.
// exit 0 nothing changed hands, 1 something did, 3 something couldn't be compared, 4 nothing to check
const fs=require('fs');
const UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
const norm=eval(fs.readFileSync(__dirname+'/handover.js','utf8').match(/const norm=([\s\S]*?return u;\});/)[1].replace(/;$/,''));
const who=o=>(o.maintainers||[]).map(x=>typeof x==='string'?x.split(' ')[0]:x.name).filter(Boolean);
const file=process.argv[2]||'package-lock.json';
let lock;try{lock=JSON.parse(fs.readFileSync(file,'utf8'));}catch(e){console.log('cannot read',file+':',e.message);process.exit(4);}
if(!lock.packages){console.log(file,'has no "packages" section (npm 7 or later writes one). Nothing checked.');process.exit(4);}
const want=new Map(),other=[];
for(const [path,p] of Object.entries(lock.packages)){
 if(!path.includes('node_modules/')||p.link)continue;
 const n=p.name||path.split('node_modules/').pop();
 if(!p.version||(p.resolved&&!p.resolved.startsWith('https://registry.npmjs.org/'))){other.push(n);continue;}
 want.set(n+'@'+p.version,[n,p.version]);
}
if(!want.size){console.log('no npm packages in',file+(other.length?` (${other.length} from other sources, not checked)`:''));process.exit(4);}
(async()=>{
 const names=[...new Set([...want.values()].map(x=>x[0]))],docs={};let i=0;
 await Promise.all(Array.from({length:8},async()=>{while(i<names.length){const n=names[i++];try{
  const r=await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA});docs[n]=r.ok?await r.json():{err:'npm answered '+r.status};
 }catch(e){docs[n]={err:String(e)};}}}));
 // GitHub redirects an old address only when whoever controlled that repository moved or renamed it
 const moved=async(a,b)=>{if(!a.startsWith('github.com/'))return 'old address is not on GitHub';try{
  const r=await fetch('https://'+a,{method:'HEAD',headers:UA});if(!r.ok)return 'old address answers '+r.status;
  return norm(r.url)===b?'old address redirects to the new one':'old address does not lead to the new one';}catch(e){return 'old address could not be read';}};
 let hands=0,cant=0,same=0;
 for(const [n,v] of want.values()){
  const d=docs[n],no=why=>{cant++;console.log('NOT COMPARED',n+'@'+v,why);};
  if(d.err){no(d.err);continue;}
  const tag=(d['dist-tags']||{}).latest,a=(d.versions||{})[v],b=(d.versions||{})[tag];
  if(!a){no('this version is no longer on npm');continue;}
  if(!b){no('npm names no latest release');continue;}
  const A=who(a),B=who(b),ra=norm(a.repository),rb=norm(b.repository);
  if(!A.length||!B.length){no('no maintainer list');continue;}
  if(B.some(x=>A.includes(x))||ra===rb){same++;continue;}
  if(!ra||!rb){no('all maintainers are new, and one side names no repository');continue;}
  hands++;console.log('CHANGED HANDS',n,v,'->',tag,(d.time[tag]||'').slice(0,10),'|',ra,'=>',rb,'|',A.join(','),'=>',B.join(','),'|',await moved(ra,rb));
 }
 console.log(`${want.size} versions checked at registry.npmjs.org, ${new Date().toISOString().slice(0,16)}Z: ${hands} changed hands, ${same} did not, ${cant} not compared`+(other.length?`, ${other.length} from other sources skipped`:''));
 process.exitCode=hands?1:cant?3:0;
})();
