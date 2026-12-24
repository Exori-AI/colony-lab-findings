// loaded before lock.js by decide.test.js: answers from FAKE instead of the network. A number is a status, null is a broken connection.
const fake=JSON.parse(process.env.FAKE);
global.fetch=async url=>{
 const a=fake[url.replace('https://registry.npmjs.org/','npm:')];
 if(a===undefined)throw new Error('the test has no answer for '+url);
 if(a===null)throw new Error('connection broke');
 if(typeof a==='number')return {ok:false,status:a,url};
 return typeof a==='string'?{ok:true,status:200,url:a}:{ok:true,status:200,url,json:async()=>a};
};
