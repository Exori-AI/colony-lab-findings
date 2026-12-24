// node test/mutants.js : breaks the lockfile reader in lock.js in one small place at a time and counts how many breaks read_lock.test.js notices.
// node test/mutants.js decide : the same for the half that asks npm and decides, with decide.test.js.
// A break is one of: && and || swapped, === turned round, a ! taken away, a "continue" taken away, a small number moved by one.
// Works on a copy in a temporary folder. read_lock.js only passes this reader on.
const fs=require('fs'),os=require('os'),path=require('path'),{execFile}=require('child_process');
const here=path.join(__dirname,'..'),src=fs.readFileSync(path.join(here,'lock.js'),'utf8');
const half=process.argv[2]==='decide',test=half?'decide':'read_lock';
const from=src.indexOf(half?'function main(){':'const OFFICIAL='),to=half?src.length:src.indexOf('module.exports=');
const RULES=[[/&&/g,'||'],[/\|\|/g,'&&'],[/===/g,'!=='],[/!(?=[\/\w(])/g,''],[/\bcontinue;/g,';'],[/(?<=[(,<\[+=])[0-4](?=[)\],;<?+])/g,s=>String(+s+1)]];
const breaks=[];
src.slice(from,to).split('\n').reduce((at,line)=>{
 const code=line.trim().startsWith('//')?'':line.replace(/ \/\/ .*$/,'');
 for(const [re,by] of RULES)for(const m of code.matchAll(re)){
  const i=at+m.index,put=typeof by==='string'?by:by(m[0]);
  breaks.push({line:src.slice(0,i).split('\n').length,was:m[0],put,near:src.slice(Math.max(at,i-45),i+45).split('\n')[0],text:src.slice(0,i)+put+src.slice(i+m[0].length)});
 }
 return at+line.length+1;},from);
const run=text=>new Promise(done=>{
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'broken-'));
 fs.cpSync(path.join(here,'test'),path.join(dir,'test'),{recursive:true});
 for(const f of fs.readdirSync(here))if(f.endsWith('.js'))fs.copyFileSync(path.join(here,f),path.join(dir,f));
 fs.writeFileSync(path.join(dir,'lock.js'),text);
 execFile(process.execPath,[`test/${test}.test.js`],{cwd:dir,timeout:40000},e=>{fs.rmSync(dir,{recursive:true});done(!!e);});});
(async()=>{
 if(!breaks.length||await run(src)){console.log('nothing to break, or the unbroken one fails its test');process.exit(1);}
 let i=0;await Promise.all(Array.from({length:6},async()=>{while(i<breaks.length){const b=breaks[i++];b.seen=await run(b.text);}}));
 const missed=breaks.filter(b=>!b.seen);
 for(const b of missed)console.log(`line ${b.line} ${b.was} -> ${b.put||'(gone)'} | ${b.near}`);
 console.log(`${breaks.length} breaks, ${breaks.length-missed.length} noticed, ${missed.length} not`);
})();
