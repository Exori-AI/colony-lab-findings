// node test/decide.test.js : what lock.js says about a package, with a made-up npm and GitHub. Nothing here goes online.
const fs=require('fs'),os=require('os'),path=require('path'),{spawnSync}=require('child_process');
const here=path.join(__dirname,'..'),d=fs.mkdtempSync(path.join(process.env.TMPDIR||os.tmpdir(),'decide-'));
const day=n=>new Date(Date.now()-n*864e5).toISOString();
const rel=(people,repo)=>({maintainers:people.split(' ').filter(Boolean).map(p=>{const [name,email]=p.split('=');return {name,email};}),repository:repo?{url:repo}:undefined});
const pkg=(a,b,more)=>({'dist-tags':{latest:'2.0.0'},versions:{'1.0.0':a,'2.0.0':b},time:{'1.0.0':day(400),'2.0.0':day(200)},...more});
const A='git+https://github.com/anna/x.git',B='https://github.com/bo/x',GA='https://github.com/anna/x',GB='https://github.com/bo/x';
const over=pkg(rel('anna',A),rel('bo',B));
// name: [what the world answers, extra arguments, exit code, text that must be there, text that must not be]
const cases={
 'handed over, old address redirects':[{'npm:x':over,[GA]:GB},[],1,['CHANGED HANDS x 1.0.0 -> 2.0.0 '+day(200).slice(0,10)+' | github.com/anna/x => github.com/bo/x | anna => bo | old address redirects to the new one','1 changed hands'],['email']],
 'handed over, old address is gone':[{'npm:x':over,[GA]:404},[],1,['old address answers 404'],[]],
 'handed over, old address stays where it is':[{'npm:x':over,[GA]:GA},[],1,['old address does not lead to the new one'],[]],
 'handed over, GitHub does not answer':[{'npm:x':over,[GA]:null},[],1,['old address could not be read'],[]],
 'handed over, old address on GitLab':[{'npm:x':pkg(rel('anna','https://gitlab.com/anna/x'),rel('bo',B))},[],1,['old address is not on GitHub'],[]],
 'an email address on both lists':[{'npm:x':pkg(rel('anna=A@x.org',A),rel('annab=a@x.org',B)),[GA]:GB},[],1,['CHANGED HANDS','| an email address is on both lists |'],['x.org']],
 'one maintainer stayed, new repository':[{'npm:x':pkg(rel('anna bo',A),rel('bo cy',B))},[],0,['0 changed hands','1 did neither'],['CHANGED HANDS']],
 'new people, same repository':[{'npm:x':pkg(rel('anna',A),rel('bo',GA))},[],0,['0 changed hands, 1 have all-new maintainers in the same repository (--people lists them)'],['NEW PEOPLE']],
 'the same with --people':[{'npm:x':pkg(rel('anna=q@x.org',A),rel('bo=q@x.org',GA))},['--people'],0,['NEW PEOPLE x 1.0.0 -> 2.0.0 '+day(200).slice(0,10)+' | github.com/anna/x | anna => bo |','anna => bo | an email address is on both lists','1 of them with an email address on both lists'],['(--people','x.org']],
 'new people, only the old one names a repository':[{'npm:x':pkg(rel('anna',A),rel('bo'))},[],3,['NOT COMPARED x@1.0.0','1 not compared'],['CHANGED HANDS']],
 'new people, only the new one names a repository':[{'npm:x':pkg(rel('anna'),rel('bo',B))},[],3,['NOT COMPARED x@1.0.0'],['CHANGED HANDS']],
 'new people, neither names a repository':[{'npm:x':pkg(rel('anna'),rel('bo'))},[],3,['NOT COMPARED x@1.0.0','1 not compared'],['in the same repository (']],
 'no maintainers on the old one':[{'npm:x':pkg(rel('',A),rel('bo',B))},[],3,['NOT COMPARED x@1.0.0 no maintainer list'],['CHANGED HANDS']],
 'no maintainers on the new one':[{'npm:x':pkg(rel('anna',A),rel('',B))},[],3,['NOT COMPARED x@1.0.0 no maintainer list'],['CHANGED HANDS']],
 'your version was taken off npm':[{'npm:x':pkg(undefined,rel('bo',B))},[],3,['no longer on npm'],['CHANGED HANDS']],
 'no latest release':[{'npm:x':pkg(rel('anna',A),rel('bo',B),{'dist-tags':{}})},[],3,['names no latest release'],['CHANGED HANDS']],
 'npm says 404':[{'npm:x':404},[],3,['NOT COMPARED x@1.0.0 npm answered 404'],[]],
 'npm does not answer':[{'npm:x':null},[],3,['NOT COMPARED x@1.0.0','connection broke'],[]],
 'one handed over, one 404':[{'npm:x':over,'npm:@s%2fy':404,[GA]:GB},[],1,['1 changed hands','1 not compared'],[]],
 'a new name last month':[{'npm:x':pkg(rel('anna',A),rel('anna bo',A),{time:{'1.0.0':day(400),'2.0.0':day(30)}})},['--new-names'],0,['NEW NAME x 2.0.0 '+day(30).slice(0,10)+' | bo'],['| anna']],
 'the same without the flag':[{'npm:x':pkg(rel('anna',A),rel('anna bo',A),{time:{'1.0.0':day(400),'2.0.0':day(30)}})},[],0,['1 did neither'],['NEW NAME']],
 // added after mutants.js
 'a release last month by the same people':[{'npm:x':pkg(rel('anna',A),rel('anna',A),{time:{'1.0.0':day(400),'2.0.0':day(30)}})},['--new-names'],0,['1 did neither'],['NEW NAME']],
 'a new name last year':[{'npm:x':pkg(rel('anna',A),rel('anna bo',A))},['--new-names'],0,['1 did neither'],['NEW NAME']],
};
let bad=0;
for(const [what,[world,args,code,must,not]] of Object.entries(cases)){
 const packages={'':{}};for(const k of Object.keys(world))if(k.startsWith('npm:'))packages['node_modules/'+k.slice(4).replace('%2f','/')]={version:'1.0.0'};
 fs.writeFileSync(d+'/package-lock.json',JSON.stringify({lockfileVersion:3,packages}));
 const r=spawnSync(process.execPath,['-r',path.join(__dirname,'fake_npm.js'),path.join(here,'lock.js'),...args],{cwd:d,encoding:'utf8',timeout:15000,env:{...process.env,FAKE:JSON.stringify(world)}});
 const why=[r.status!==code&&`exit ${r.status}, not ${code}`,...must.filter(t=>!r.stdout.includes(t)).map(t=>'missing: '+t),...not.filter(t=>r.stdout.includes(t)).map(t=>'should not be there: '+t)].filter(Boolean);
 if(why.length)bad++;console.log(why.length?'FAIL':'ok  ',what,why.length?'\n  '+why.join('\n  ')+'\n  '+(r.stdout+r.stderr).trim().slice(0,400):'');
}
fs.rmSync(d,{recursive:true});
console.log(`${Object.keys(cases).length-bad} of ${Object.keys(cases).length}`);
process.exitCode=bad?1:0;
