// Original vs nodal twist: finite-field orbit average of the good inert Frobenius difference.
// Run: node code/verify/pr93_bsd_inert_rank_difference.js
// These are exact finite-prime natural-density means, NOT ranks or uniform prime-tail estimates.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m||"assert")};
const rows=[];
for(let p=5;p<=1000;p++){
 if(!Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).every(d=>p%d!==0))continue;
 const mod=x=>((x%p)+p)%p,mul=(a,b)=>mod(a*b);
 const inv=new Int32Array(p),chi=new Int8Array(p);inv[1]=1;chi.fill(-1);chi[0]=0;
 for(let j=1;j<p;j++){if(j>1)inv[j]=p-Math.floor(p/j)*inv[p%j]%p;chi[mul(j,j)]=1;}
 let x=1,y=1,n=1,cache=new Map(),sum=0,inert=0,good=0;
 const trace=(a,b)=>{let ap=0;for(let z=0;z<p;z++)ap-=chi[mod(mul(mul(z,z),z)+mul(a,z)+b)];return ap};
 const calc=t=>{
  let s=mul(t,t);if(s===1||s===p-1)return null;
  let A=mul(1-s,inv[mod(1+s)]),B=mul(2*t,inv[mod(1+s)]);
  if(mod(4*mul(mul(A,A),A)+27*mul(B,B))===0)return null;
  let a=mod(4*A),b=mod(-8*B),q=mod(144-6*mul(B,inv[A])),d=mod(mul(mul(q,q),q)+mul(a,q)+b);
  if(!d)return null;
  let ap=trace(a,b),vp=trace(mul(mul(d,d),a),mul(mul(mul(d,d),d),b));
  assert(vp===chi[d]*ap,"direct twist trace");
  assert(ap-vp===((chi[d]===-1)?2*ap:0),"difference");
  return {inert:chi[d]===-1,diff:ap-vp};
 };
 while(true){
  let t=mod(1-x);if(!cache.has(t))cache.set(t,calc(t));let a=cache.get(t);
  if(a){good++;if(a.inert){inert++;sum+=a.diff;}}
  if(x===1&&y===p-1)break;
  let l=x===1?inv[2]:mul(y-1,inv[mod(x-1)]),z=mod(l*l+1-x);y=mod(l*(x-z)-y);x=z;n++;
  assert(mod(y*y-(mul(mul(x,x),x)-2*mul(x,x)+2*x))===0,"on base");
  assert(n<=p+1+2*Math.ceil(Math.sqrt(p)),"walk");
 }
 // The omitted identity point contributes zero by our chosen projection/chart.
 rows.push({p,r:n+1,good,inert,sum});
}
assert(rows.length===166);
assert(rows.reduce((s,r)=>s+r.r,0)===25636);
assert(rows.reduce((s,r)=>s+r.good,0)===25194);
assert(rows.reduce((s,r)=>s+r.inert,0)===12396);
assert(rows.reduce((s,r)=>s+r.sum,0)===5624);
const tab=[];
for(let X of [50,100,200,500,1000]){
 let all=rows.filter(q=>q.p<=X),L=Math.log(X);
 let v=all.reduce((s,q)=>s-2/(L*L)*(L-Math.log(q.p))*(q.sum/q.r)*Math.log(q.p)/q.p,0);
 tab.push({X,primes:all.length,orbitStates:all.reduce((s,q)=>s+q.r,0),weightedFirstPower:v});
}
console.log(JSON.stringify({tab,rows},null,2));