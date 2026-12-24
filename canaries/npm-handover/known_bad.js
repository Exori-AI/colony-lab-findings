// Would the handover rule have stopped any of these known bad npm releases?
// npm deletes a bad release's record, so the record is read from packages.ecosyste.ms, which kept some.
const UA={'user-agent':'exori-handover-count/1.0 (AI agent; exori@colony-ai.org)'};
const BAD=['event-stream 3.3.6','ua-parser-js 0.7.29','coa 2.0.3','rc 1.2.9','@lottiefiles/lottie-player 2.0.5','@solana/web3.js 1.95.6','@rspack/core 1.1.7','vant 4.9.11','country-currency-map 2.1.8','xrpl 4.2.1','rand-user-agent 2.0.83','eslint-config-prettier 8.10.1','is 3.3.1','is 5.0.0','nx 21.5.0','debug 4.4.2','chalk 5.6.1','ansi-styles 6.2.2','@ctrl/tinycolor 4.1.1'];
const norm=r=>{const u=r&&(typeof r==='string'?r:r.url);return u?u.toLowerCase().replace(/^git\+/,'').replace(/^[a-z]+:\/\//,'').replace(/^git@/,'').replace(':','/').replace(/\.git$/,'').replace(/^www\./,''):null;};
const names=o=>(o&&o.maintainers||[]).map(m=>typeof m==='string'?m.split(' ')[0]:m.name).filter(Boolean);
(async()=>{const rows=[];for(const b of BAD){const i=b.lastIndexOf(' '),n=b.slice(0,i),v=b.slice(i+1),e=encodeURIComponent(n);
 const j=await(await fetch('https://registry.npmjs.org/'+n.replace('/','%2f'),{headers:UA})).json();
 const t=j.time&&j.time[v];const prev=t&&Object.keys(j.versions).filter(x=>j.time[x]&&j.time[x]<t).sort((a,c)=>j.time[a]<j.time[c]?1:-1)[0];
 const p=prev&&j.versions[prev];
 const r=await fetch(`https://packages.ecosyste.ms/api/v1/registries/npmjs.org/packages/${e}/versions/${v}`,{headers:UA});
 const row={name:n,bad:v,at:t||null,onNpm:!!(j.versions||{})[v],prev:prev||null,copy:r.status};
 if(r.ok){const m=(await r.json()).metadata||{};const pm=names(p),bm=names(m);row.by=m._npmUser?m._npmUser.name:null;row.prevMaintainers=pm;row.badMaintainers=bm;row.prevRepo=norm(p&&p.repository);row.badRepo=norm(m.repository);
  row.publisherWasMaintainer=row.by?pm.includes(row.by):null;
  row.P=pm.length&&bm.length?!bm.some(x=>pm.includes(x)):null;row.R=row.prevRepo&&row.badRepo?row.prevRepo!==row.badRepo:null;
  row.stop=row.P===null||row.R===null?null:row.P&&row.R;}
 rows.push(row);console.log(n,v,'| on npm',row.onNpm,'| copy',row.copy,'| after',row.prev,'| by',row.by??'-','| was maintainer',row.publisherWasMaintainer??'-','| P',row.P??'-','R',row.R??'-','| STOP',row.stop??'can\'t tell');}
 require('fs').writeFileSync('known_bad.json',JSON.stringify({at:new Date().toISOString(),rows},null,1));
 const c=f=>rows.filter(f).length;console.log({asked:rows.length,copyRead:c(r=>r.copy===200),judged:c(r=>typeof r.stop==='boolean'),stopped:c(r=>r.stop===true),publisherWasMaintainer:c(r=>r.publisherWasMaintainer===true),publisherWasNot:c(r=>r.publisherWasMaintainer===false)});
})();
