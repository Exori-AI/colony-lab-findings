// Did the known bad releases lack the proof of origin that the release before them had?
// Same 19 as known_bad.js. The bad release is read from packages.ecosyste.ms, the one before it from npm. Writes known_bad_proof.json.
const fs=require('fs'),UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
const BAD=eval(fs.readFileSync(__dirname+'/known_bad.js','utf8').match(/const BAD=(\[.*?\]);/)[1]);
const has=o=>!!((o&&o.dist||{}).attestations||{}).provenance;
(async()=>{const rows=[];for(const b of BAD){const i=b.lastIndexOf(' '),n=b.slice(0,i),v=b.slice(i+1);
 const j=await(await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA})).json(),t=j.time&&j.time[v];
 const prev=t&&Object.keys(j.versions).filter(x=>j.time[x]&&j.time[x]<t).sort((a,c)=>j.time[a]<j.time[c]?1:-1)[0];
 const r=await fetch(`https://packages.ecosyste.ms/api/v1/registries/npmjs.org/packages/${encodeURIComponent(n)}/versions/${v}`,{headers:UA});
 const m=r.ok?(await r.json()).metadata:null,dist=!!(m&&m.dist); // no dist in the copy: can't tell, not "no proof"
 const row={name:n,bad:v,at:t||null,copy:r.status,copyHasDist:dist,prev:prev||null,before:prev?has(j.versions[prev]):null,proof:dist?has(m):null};
 row.stop=row.before===null?null:!row.before?false:row.proof===null?null:!row.proof;rows.push(row);
 console.log(n,v,'| before it',row.prev,row.before?'HAD proof':'no proof','| bad one',row.proof===null?"can't tell":row.proof?'HAD proof':'no proof','| STOP',row.stop??"can't tell");}
 fs.writeFileSync('known_bad_proof.json',JSON.stringify({at:new Date().toISOString(),rows},null,1));
 const c=f=>rows.filter(f).length;console.log({asked:rows.length,beforeHadProof:c(r=>r.before),stop:c(r=>r.stop===true),noStop:c(r=>r.stop===false),cantTell:c(r=>r.stop===null)});
})();
