"use strict";
// Original-branch BDS collision signature under the hypothesis W=-1 eventually.
// Coordinates x=(1,c,theta); phase brackets from translated companion certificate
// and translated_middle_norm_slip_density.md.
const S=10000000,box=[[S,S],[3980500,3980800],[2956798,2956799]];
const E=i=>Array.from({length:3},(_,j)=>i===j?1:0),Z=E(-1),O=E(0),add=(a,b)=>a.map((x,i)=>x+b[i]),mul=(n,a)=>a.map(x=>n*x),sub=(a,b)=>add(a,mul(-1,b));
const mid=a=>a.reduce((s,x,i)=>s+x*(box[i][0]+box[i][1]),0),lo=a=>a.reduce((s,x,i)=>s+x*box[i][x>=0?0:1],0),hi=a=>-lo(mul(-1,a));
function assert(x,m){if(!x)throw Error(m||"assertion failed")}
function mod(a){let b=sub(a,mul(Math.floor(mid(a)/(2*S)),O));assert(lo(b)>0&&hi(b)<S,"endpoint wrap");return b}
function words(m){
 let cuts=[Z,O];for(let j=0;j<m;j++)for(let d of [E(1),sub(O,E(1))])cuts.push(mod(sub(d,mul(j,E(2)))));
 cuts.sort((a,b)=>mid(a)-mid(b));
 let out={};for(let i=0;i<cuts.length-1;i++){
  let v=cuts[i],u=cuts[i+1],w=sub(u,v);assert(lo(w)>0,"endpoint order m="+m);
  let x=mid(u)+mid(v),s="";
  for(let j=0;j<m;j++){let q=(x+2*j*mid(E(2)))%(4*S),g=q>2*mid(E(1))&&q<4*S-2*mid(E(1))?1:-1,c=-((-1)**j)*g;s+=c===1?"1":"0"}
  for(let t of [s,s.replace(/[01]/g,x=>x==="1"?"0":"1")])out[t]=add(out[t]||Z,w);
 }
 // out stores twice the exact word mass.
 return out;
}
const approx=[1,.39806634354026,.29567987352534367];
for(let m of [1,2,3,4,5,6,8,12,16,20]){
 let a=Object.values(words(m)),n=a.length;assert(n<=4*m);
 let q=Array.from({length:3},()=>[0,0,0]);for(let v of a)for(let i=0;i<3;i++)for(let j=0;j<3;j++)q[i][j]+=v[i]*v[j];
 let C=q.reduce((s,row,i)=>s+row.reduce((s,x,j)=>s+x*approx[i]*approx[j],0),0)/4;
 console.log(JSON.stringify({m,words:n,quadraticMatrixNumerator:q,denominator:4,collisionApprox:C}));
}
