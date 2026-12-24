// node test/staged.test.js : no network
const {stops}=require('../staged.js'),rel=l=>l.map(([m,r],i)=>({v:String(i),at:'',m,r}));
const A=[['ann'],'x/a'],B=[['bob'],'x/a'],C=[['bob'],'y/a'],AB=[['ann','bob'],'x/a'];
const t=[
 ['both at once, k=1',[A,C],1,1],['two steps, k=1 is quiet',[A,B,C],1,0],['two steps, k=2 stops',[A,B,C],2,1],
 ['one stop, not one per release',[A,B,C,C,C],5,1],['slow, k=2 too short',[A,B,B,C],2,0],['slow, k=3 reaches',[A,B,B,C],3,1],
 ['somebody stays the whole way',[A,AB,[['ann','bob'],'y/a']],5,0],['passed on through a shared release',[A,AB,C],5,1],
 ['repository first, then people',[A,[['ann'],'y/a'],C],5,1],['only people',[A,B,B],5,0],['no repository on record',[A,[['bob'],null]],5,0]];
let bad=0;for(const [n,l,k,w] of t){const g=stops(rel(l),k).length;if(g!==w)bad++;console.log(g===w?'ok  ':'FAIL',n,'want',w,'got',g);}
console.log(t.length-bad+'/'+t.length);process.exitCode=bad?1:0;
