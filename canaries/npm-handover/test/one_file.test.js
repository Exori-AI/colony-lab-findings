// node test/one_file.test.js : lock.js runs alone in an empty folder, and its address rule is handover.js's
const fs=require('fs'),path=require('path'),os=require('os'),{spawnSync}=require('child_process');
const here=f=>path.join(__dirname,'..',f),src=fs.readFileSync(here('lock.js'),'utf8');
const rule=t=>/const norm=r=>\{[\s\S]*?return u;\};/.exec(t)[0];
const d=fs.mkdtempSync(path.join(process.env.TMPDIR||os.tmpdir(),'one-'));fs.copyFileSync(here('lock.js'),d+'/lock.js');
const run=(...a)=>spawnSync(process.execPath,['lock.js',...a],{cwd:d,encoding:'utf8'});
const checks=[
 ['same address rule as handover.js',rule(src)===rule(fs.readFileSync(here('handover.js'),'utf8'))],
 ['needs no other file here',!/require\('\.|__dirname/.test(src)],
 ['alone in an empty folder: exit 4, no crash',(r=>r.status===4&&!r.stderr)(run())],
 ['alone with a broken file: exit 4, no crash',(fs.writeFileSync(d+'/package-lock.json','{'),r=>r.status===4&&!r.stderr)(run())],
];
fs.rmSync(d,{recursive:true});
for(const [n,ok] of checks)console.log(ok?'ok  ':'FAIL',n);
process.exitCode=checks.every(c=>c[1])?0:1;
