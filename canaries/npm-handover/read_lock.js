// Which npm package versions does a lockfile pin? Reads package-lock.json (any version), yarn.lock (1 and later), pnpm-lock.yaml (5 and later), bun.lock.
// read(text) => {kind, want: Map 'name@version' => [name, version], other: [names from another source]}. Throws when it can't tell what the file is.
// Packages from the project itself (workspace, link, portal) are left out of both. A yarn patch is too: the package it patches has its own entry.
const OFFICIAL=/^https?:\/\/registry\.(npmjs\.org|yarnpkg\.com)\//;
const split=s=>{const i=s.indexOf('@',1);return i<0?null:[s.slice(0,i),s.slice(i+1)];};
const EXACT=/^\d+\.\d+\.\d+[-+0-9A-Za-z.]*$/;
module.exports=text=>{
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
