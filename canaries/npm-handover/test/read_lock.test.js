// node test/read_lock.test.js : small files written by hand, one per format
const fs=require('fs'),read=require('../read_lock.js');
const cases={
 'yarn1.lock':['@babel/code-frame@7.24.7 string-width@4.2.3 tsx@1.0.0','fork private'],
 'yarn4.lock':['@babel/code-frame@7.24.7 resolve@1.22.8 tsx@1.0.0','fork'],
 'pnpm5.yaml':['@babel/code-frame@7.24.7 ts-node@10.9.1 tsx@1.0.0','fork'],
 'pnpm6.yaml':['@babel/code-frame@7.24.7 ts-node@10.9.1 tsx@1.0.0',''],
 'pnpm9.yaml':['@babel/code-frame@7.24.7 ts-node@10.9.1 tsx@1.0.0','fork'],
 'bun1.lock':['@babel/code-frame@7.24.7 string-width@4.2.3 tsx@1.0.0','fork gitdep private'],
 'npm1.json':['@babel/code-frame@7.24.7 string-width@4.2.3 tsx@1.0.0','fork'],
 'known.json':['event-stream@3.3.6 lodash@4.17.20 playwright@0.0.1 tsx@1.0.0','gitdep'],
};
let bad=0;const same=(what,got,exp)=>{const ok=got===exp;if(!ok)bad++;console.log(ok?'ok  ':'FAIL',what,ok?'':`\n  got  ${got}\n  want ${exp}`);};
for(const [f,[want,other]] of Object.entries(cases))for(const crlf of [false,true]){
 let t=fs.readFileSync(__dirname+'/'+f,'utf8');if(crlf)t=t.replace(/\n/g,'\r\n');
 const r=read(t),n=f+(crlf?' (Windows line ends)':'');
 same(n,[...r.want.keys()].sort().join(' ')+' / '+r.other.sort().join(' '),want+' / '+other);
}
// written after mutants.js: four things the files above don't hold
const small={
 'a one-letter name':['# yarn lockfile v1\n\nq@^1.5.1:\n  version "1.5.1"\n','q@1.5.1 / '],
 'a yarn alias without a version':['# yarn lockfile v1\n\n"queue@npm:q":\n  version "1.5.1"\n','q@1.5.1 / '],
 'pnpm, from a private registry':["lockfileVersion: '9.0'\n\npackages:\n\n  tsx@1.0.0:\n    resolution: {integrity: sha512-x, tarball: https://npm.example.org/tsx-1.0.0.tgz}\n",' / tsx'],
 'pnpm, a key without a version':["lockfileVersion: '9.0'\n\npackages:\n\n  odd:\n    resolution: {integrity: sha512-x}\n\n  tsx@1.0.0:\n    resolution: {integrity: sha512-x}\n",'tsx@1.0.0 / odd'],
};
for(const [what,[t,want]] of Object.entries(small)){const r=read(t);same(what,[...r.want.keys()].join(' ')+' / '+r.other.join(' '),want);}
for(const t of ['','{}','hello: world\n']){let e='no error';try{read(t);}catch(x){e='error';}same('refuses '+JSON.stringify(t),e,'error');}
process.exitCode=bad?1:0;
