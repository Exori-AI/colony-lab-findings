// node lock.js [--people] [--new-names] [package-lock.json | yarn.lock | pnpm-lock.yaml | bun.lock]
// For every package in the lockfile: does npm's latest release share no maintainer with the version you have,
// AND point at a different repository? --people also lists the ones where only the maintainers changed.
// --new-names lists releases of the last 90 days with a maintainer the release before didn't have. Reads npm's public registry, installs nothing, needs no key.
// exit 0 nothing changed hands, 1 something did, 3 something couldn't be compared, 4 nothing to check
const fs=require('fs');
const UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
// same address rule as handover.js (test/one_file.test.js checks that they stay the same)
const norm=r=>{let u=r&&(typeof r==='string'?r:r.url);if(!u||typeof u!=='string')return null;
 u=u.toLowerCase().trim().replace(/^git\+/,'').replace(/#.*$/,'').replace(/\/tree\/.*$/,'').replace(/^github:/,'github.com/').replace(/^[a-z]+:\/\//,'').replace(/^[^@\/]+@/,'').replace(/^(www\.)?github\.com[:\/]+/,'github.com/').replace(/\/+$/,'').replace(/\.git$/,'');
 if(/^[\w.-]+\/[\w.-]+$/.test(u)&&!u.startsWith('github.com'))u='github.com/'+u;return u;};
const who=o=>(o.maintainers||[]).map(x=>typeof x==='string'?x.split(' ')[0]:x.name).filter(Boolean);
// the same email address on both lists usually means one person with a new username. The address itself is never printed
const mails=o=>(o.maintainers||[]).map(x=>typeof x==='string'?(x.match(/<(.+?)>/)||[])[1]:x.email).filter(Boolean).map(x=>x.toLowerCase());

// Which npm package versions does a lockfile pin? Reads package-lock.json (any version), yarn.lock (1 and later), pnpm-lock.yaml (5 and later), bun.lock.
// read(text) => {kind, want: Map 'name@version' => [name, version], other: [names from another source]}. Throws when it can't tell what the file is.
// Packages from the project itself (workspace, link, portal) are left out of both. A yarn patch is too: the package it patches has its own entry.
const OFFICIAL=/^https?:\/\/registry\.(npmjs\.org|yarnpkg\.com)\//;
const split=s=>{const i=s.indexOf('@',1);return i<0?null:[s.slice(0,i),s.slice(i+1)];};
const EXACT=/^\d+\.\d+\.\d+[-+0-9A-Za-z.]*$/;
const read=text=>{
 const want=new Map(),other=[];
 const add=(n,v,url)=>{if(EXACT.test(v||'')&&(!url||OFFICIAL.test(url)))want.set(n+'@'+v,[n,v]);else other.push(n);};
 text=text.replace(/^\uFEFF/,'').replace(/\r\n/g,'\n');

 if(/^\s*\{/.test(text)){
  // bun.lock is JSON with commas before a closing bracket; the first half of the pattern steps over strings, so a comma inside one stays
  const lock=JSON.parse(text.replace(/("(?:[^"\\]|\\.)*")|,(?=\s*[}\]])/g,'$1'));
  if(lock.workspaces&&lock.packages){
   for(const [id,url] of Object.values(lock.packages)){
    const [n,v]=split(id);
    if(!/^(workspace|link|file|root):/.test(v))add(n,v,typeof url==='string'?url:'');
   }
   return {kind:'bun',want,other};
  }
  if(lock.packages){
   for(const [path,p] of Object.entries(lock.packages))if(path.includes('node_modules/')&&!p.link)add(p.name||path.split('node_modules/').pop(),p.version,p.resolved);
   return {kind:'package-lock',want,other};
  }
  if(!lock.lockfileVersion)throw new Error('no "packages" section and no lockfileVersion');
  const walk=deps=>{for(const [n,p] of Object.entries(deps||{})){
   const alias=/^npm:(.+)$/.exec(p.version||''),t=alias&&split(alias[1]);
   if(!/^file:/.test(p.version||''))t?add(t[0],t[1],p.resolved):add(n,p.version,p.resolved);
   walk(p.dependencies);}};
  walk(lock.dependencies);
  return {kind:'package-lock 1',want,other};
 }

 if(/^# yarn lockfile v1$/m.test(text)){
  for(const block of text.split(/\n(?=\S)/)){
   const v=/^  version "(.+)"$/m.exec(block);if(!v)continue;
   const url=(/^  resolved "(.+)"$/m.exec(block)||[])[1],key=split(block.split('\n')[0].replace(/^"/,'').split(/"?, "?|"?:$/)[0]);
   // an alias has its own name in the key and the real one after "npm:"
   const t=/^npm:/.test(key[1])?split(key[1].slice(4))||[key[1].slice(4)]:key;
   if(!/^(file|link):/.test(key[1]))add(t[0],v[1],url);
  }
  return {kind:'yarn 1',want,other};
 }

 if(/^__metadata:$/m.test(text)){
  for(const m of text.matchAll(/^  resolution: "(.+)"$/gm)){
   const [n,ref]=split(m[1]);
   if(/^(workspace|link|portal|patch):/.test(ref))continue;
   add(n,ref.startsWith('npm:')?ref.slice(4):ref);
  }
  return {kind:'yarn 2+',want,other};
 }

 if(/^lockfileVersion:/m.test(text)){
  // newer pnpm puts two documents in one file, each with its own "packages:"
  for(const section of text.split(/^(?=\S)/m).filter(s=>/^packages:\n/.test(s))){
   for(const block of section.split(/\n(?=  \S)/).slice(1)){
    let k=block.split('\n')[0].trim().replace(/:( \{\})?$/,'').replace(/^'(.*)'$/,'$1');
    const url=(/tarball: ([^,}\s]+)/.exec(block)||[])[1],named=/^    name: '?([^'\n]+)'?$/m.exec(block);
    if(/^(file|link):/.test(k))continue;
    if(named){other.push(named[1]);continue;} // only packages from outside the registry carry a name line
    k=k.replace(/^\//,'').replace(/\(.*$/,'');
    const old=/^((?:@[^/]+\/)?[^/@]+)\/(\d[^/_]*)(_.*)?$/.exec(k),t=old?[old[1],old[2]]:split(k);
    if(!t){other.push(k);continue;}
    if(/^(file|link):/.test(t[1]))continue;
    add(t[0],t[1],url);
   }
  }
  return {kind:'pnpm',want,other};
 }
 throw new Error('not a package-lock.json, yarn.lock, pnpm-lock.yaml or bun.lock');
};

module.exports={read,norm};
if(require.main===module)main();

function main(){
const args=process.argv.slice(2),people=args.includes('--people'),fresh=args.includes('--new-names');
const file=args.find(a=>!/^--(people|new-names)$/.test(a))||['package-lock.json','npm-shrinkwrap.json','yarn.lock','pnpm-lock.yaml','bun.lock'].find(f=>fs.existsSync(f));
if(!file){console.log('no package-lock.json, npm-shrinkwrap.json, yarn.lock, pnpm-lock.yaml or bun.lock here');process.exit(4);}
let lock;try{lock=read(fs.readFileSync(file,'utf8'));}catch(e){console.log('cannot read',file+':',e.message);process.exit(4);}
const {want,other}=lock;
if(!want.size){console.log('no npm packages in',file+(other.length?` (${other.length} from other sources, not checked)`:''));process.exit(4);}
(async()=>{
 const names=[...new Set([...want.values()].map(x=>x[0]))],docs=Object.create(null);let i=0;
 // a full record can be many megabytes: keep the versions in the lockfile and the latest, nothing else
 const mine=Object.create(null);for(const [n,v] of want.values())(mine[n]=mine[n]||[]).push(v);
 const slim=(n,d)=>{const tag=(d['dist-tags']||{}).latest,o={'dist-tags':{latest:tag},versions:{},time:{[tag]:(d.time||{})[tag]}};
  for(const v of [tag,...mine[n]]){const p=(d.versions||{})[v];if(p)o.versions[v]={maintainers:p.maintainers,repository:p.repository};}if(fresh)o.added=added(d);return JSON.parse(JSON.stringify(o));};
 // --new-names: releases of the last 90 days with a maintainer the release before didn't have (miaojiang's idea)
 const since=new Date(Date.now()-90*864e5).toISOString();
 const added=d=>{const t=d.time||{},vs=Object.keys(d.versions||{}).filter(v=>t[v]).sort((a,b)=>t[a]<t[b]?-1:1),out=[];
  for(let k=1;k<vs.length;k++){if(t[vs[k]]<since)continue;const A=who(d.versions[vs[k-1]]),x=who(d.versions[vs[k]]).filter(m=>!A.includes(m));
   if(A.length&&x.length)out.push([vs[k],t[vs[k]].slice(0,10),x.join(',')]);}return out;};
 if(names.length>200)console.error(`asking npm about ${names.length} names, this can take a few minutes`);
 await Promise.all(Array.from({length:8},async()=>{while(i<names.length){const n=names[i++];try{
  const r=await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA});docs[n]=r.ok?slim(n,await r.json()):{err:'npm answered '+r.status};
 }catch(e){docs[n]={err:String(e)};}}}));
 // GitHub redirects an old address only when whoever controlled that repository moved or renamed it
 const moved=async(a,b)=>{if(!a.startsWith('github.com/'))return 'old address is not on GitHub';try{
  const r=await fetch('https://'+a,{method:'HEAD',headers:UA});if(!r.ok)return 'old address answers '+r.status;
  return norm(r.url)===b?'old address redirects to the new one':'old address does not lead to the new one';}catch(e){return 'old address could not be read';}};
 if(fresh)for(const n of names)for(const [v,at,x] of docs[n].added||[])console.log('NEW NAME',n,v,at,'|',x);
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
  if(!ra&&!rb){no('all maintainers are new, and neither side names a repository');continue;}
  if(ra===rb){folk++;if(mail)kept++;if(people)console.log('NEW PEOPLE',n,v,'->',tag,(d.time[tag]||'').slice(0,10),'|',ra,'|',A.join(','),'=>',B.join(',')+mail);continue;}
  if(!ra||!rb){no('all maintainers are new, and one side names no repository');continue;}
  hands++;console.log('CHANGED HANDS',n,v,'->',tag,(d.time[tag]||'').slice(0,10),'|',ra,'=>',rb,'|',A.join(','),'=>',B.join(',')+mail,'|',await moved(ra,rb));
 }
 console.log(`${want.size} versions checked at registry.npmjs.org, ${new Date().toISOString().slice(0,16)}Z: ${hands} changed hands, ${folk} have all-new maintainers in the same repository${kept?`, ${kept} of them with an email address on both lists`:''}${folk&&!people?' (--people lists them)':''}, ${same} did neither, ${cant} not compared`+(other.length?`, ${other.length} from other sources skipped`:''));
 process.exitCode=hands?1:cant?3:0;
})();
}
