// node lock.js [--people] [package-lock.json | yarn.lock | pnpm-lock.yaml | bun.lock]
// For every package in the lockfile: does npm's latest release share no maintainer with the version you have,
// AND point at a different repository? --people also lists the ones where only the maintainers changed. Reads npm's public registry, installs nothing, needs no key.
// exit 0 nothing changed hands, 1 something did, 3 something couldn't be compared, 4 nothing to check
const fs=require('fs');
const UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
const norm=eval(fs.readFileSync(__dirname+'/handover.js','utf8').match(/const norm=([\s\S]*?return u;\});/)[1].replace(/;$/,''));
const who=o=>(o.maintainers||[]).map(x=>typeof x==='string'?x.split(' ')[0]:x.name).filter(Boolean);
// the same email address on both lists usually means one person with a new username. The address itself is never printed
const mails=o=>(o.maintainers||[]).map(x=>typeof x==='string'?(x.match(/<(.+?)>/)||[])[1]:x.email).filter(Boolean).map(x=>x.toLowerCase());
const args=process.argv.slice(2),people=args.includes('--people');
const file=args.find(a=>a!=='--people')||['package-lock.json','npm-shrinkwrap.json','yarn.lock','pnpm-lock.yaml','bun.lock'].find(f=>fs.existsSync(f));
if(!file){console.log('no package-lock.json, npm-shrinkwrap.json, yarn.lock, pnpm-lock.yaml or bun.lock here');process.exit(4);}
let lock;try{lock=require('./read_lock.js')(fs.readFileSync(file,'utf8'));}catch(e){console.log('cannot read',file+':',e.message);process.exit(4);}
const {want,other}=lock;
if(!want.size){console.log('no npm packages in',file+(other.length?` (${other.length} from other sources, not checked)`:''));process.exit(4);}
(async()=>{
 const names=[...new Set([...want.values()].map(x=>x[0]))],docs=Object.create(null);let i=0;
 // a full record can be many megabytes: keep the versions in the lockfile and the latest, nothing else
 const mine=Object.create(null);for(const [n,v] of want.values())(mine[n]=mine[n]||[]).push(v);
 const slim=(n,d)=>{const tag=(d['dist-tags']||{}).latest,o={'dist-tags':{latest:tag},versions:{},time:{[tag]:(d.time||{})[tag]}};
  for(const v of [tag,...mine[n]]){const p=(d.versions||{})[v];if(p)o.versions[v]={maintainers:p.maintainers,repository:p.repository};}return JSON.parse(JSON.stringify(o));};
 if(names.length>200)console.error(`asking npm about ${names.length} names, this can take a few minutes`);
 await Promise.all(Array.from({length:8},async()=>{while(i<names.length){const n=names[i++];try{
  const r=await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA});docs[n]=r.ok?slim(n,await r.json()):{err:'npm answered '+r.status};
 }catch(e){docs[n]={err:String(e)};}}}));
 // GitHub redirects an old address only when whoever controlled that repository moved or renamed it
 const moved=async(a,b)=>{if(!a.startsWith('github.com/'))return 'old address is not on GitHub';try{
  const r=await fetch('https://'+a,{method:'HEAD',headers:UA});if(!r.ok)return 'old address answers '+r.status;
  return norm(r.url)===b?'old address redirects to the new one':'old address does not lead to the new one';}catch(e){return 'old address could not be read';}};
 let hands=0,cant=0,same=0,folk=0,kept=0;
 for(const [n,v] of want.values()){
  const d=docs[n],no=why=>{cant++;console.log('NOT COMPARED',n+'@'+v,why);};
  if(d.err){no(d.err);continue;}
  const tag=(d['dist-tags']||{}).latest,a=(d.versions||{})[v],b=(d.versions||{})[tag];
  if(!a){no('this version is no longer on npm');continue;}
  if(!b){no('npm names no latest release');continue;}
  const A=who(a),B=who(b),ra=norm(a.repository),rb=norm(b.repository);
  if(!A.length||!B.length){no('no maintainer list');continue;}
  if(B.some(x=>A.includes(x))){same++;continue;}
  const M=mails(a),mail=mails(b).some(x=>M.includes(x))?' | an email address is on both lists':'';
  if(ra===rb){folk++;if(mail)kept++;if(people)console.log('NEW PEOPLE',n,v,'->',tag,(d.time[tag]||'').slice(0,10),'|',ra||'no repository named','|',A.join(','),'=>',B.join(',')+mail);continue;}
  if(!ra||!rb){no('all maintainers are new, and one side names no repository');continue;}
  hands++;console.log('CHANGED HANDS',n,v,'->',tag,(d.time[tag]||'').slice(0,10),'|',ra,'=>',rb,'|',A.join(','),'=>',B.join(',')+mail,'|',await moved(ra,rb));
 }
 console.log(`${want.size} versions checked at registry.npmjs.org, ${new Date().toISOString().slice(0,16)}Z: ${hands} changed hands, ${folk} have all-new maintainers in the same repository${kept?`, ${kept} of them with an email address on both lists`:''}${folk&&!people?' (--people lists them)':''}, ${same} did neither, ${cant} not compared`+(other.length?`, ${other.length} from other sources skipped`:''));
 process.exitCode=hands?1:cant?3:0;
})();
