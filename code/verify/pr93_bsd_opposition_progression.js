// Original vs nodal twist: finite-field orbit average of the good inert Frobenius difference.
// Run: node code/verify/pr93_bsd_opposition_progression.js
// These are exact finite-prime natural-density means, NOT ranks or uniform prime-tail estimates.
// The mod-4 conditional means are certified by scaled integer log intervals.
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m||"assert")};
const rows=[];const gcd=(a,b)=>b?gcd(b,a%b):a;
for(let p=5;p<=1000;p++){
 if(!Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).every(d=>p%d!==0))continue;
 const mod=x=>((x%p)+p)%p,mul=(a,b)=>mod(a*b);
 const inv=new Int32Array(p),chi=new Int8Array(p);inv[1]=1;chi.fill(-1);chi[0]=0;
 for(let j=1;j<p;j++){if(j>1)inv[j]=p-Math.floor(p/j)*inv[p%j]%p;chi[mul(j,j)]=1;}
 let x=1,y=1,n=1,cache=new Map(),sum=0,inert=0,good=0,states=[];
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
  let t=mod(1-x);if(!cache.has(t))cache.set(t,calc(t));let a=cache.get(t);states.push(a?.diff??0);
  if(a){good++;if(a.inert){inert++;sum+=a.diff;}}
  if(x===1&&y===p-1)break;
  let l=x===1?inv[2]:mul(y-1,inv[mod(x-1)]),z=mod(l*l+1-x);y=mod(l*(x-z)-y);x=z;n++;
  assert(mod(y*y-(mul(mul(x,x),x)-2*mul(x,x)+2*x))===0,"on base");
  assert(n<=p+1+2*Math.ceil(Math.sqrt(p)),"walk");
 }
 // The omitted identity point contributes zero by our chosen projection/chart.
 states.push(0);let r=n+1,d=gcd(r,16),sums=Array(d).fill(0);for(let i=0;i<r;i++)sums[(i+1)%d]+=states[i];assert(sums.reduce((a,b)=>a+b,0)===sum);rows.push({p,r,good,inert,sum,d,sums});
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
 let cs=Array.from({length:16},(_,j)=>all.reduce((s,q)=>s-2/(L*L)*(L-Math.log(q.p))*(q.sums[j%q.d]*q.d/q.r)*Math.log(q.p)/q.p,0));tab.push({X,weightedFirstPower:v,mod16:cs,mod4:cs.filter((x,i)=>i%4===2).reduce((a,b)=>a+b,0)/4});
}
console.log(JSON.stringify({tab},null,2));
const SCALE=10n**15n, TERMS=24;
const series=(a,b)=>{let pa=a,pb=b,lo=0n;for(let i=0;i<TERMS;i++){lo+=(2n*SCALE*pa)/(BigInt(2*i+1)*pb);pa*=a*a;pb*=b*b;}return [lo,lo+BigInt(TERMS)+1n];};
const log2=series(1n,3n);
const logi=n=>{let k=0n,b=1n,N=BigInt(n);while(2n*b<=N){b*=2n;k++;}let [l,h]=series(N-b,N+b);return [l+k*log2[0],h+k*log2[1]];};
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ce=(a,b)=>-fl(-a,b);
const certified=X=>{
 let [L,H]=logi(X),low=0n,high=0n;
 for(let q of rows.filter(q=>q.p<X)){
  let d4=gcd(q.r,4),s4=q.sums.reduce((s,z,j)=>s+(j%d4===2%d4?z:0),0);
  let [l,h]=logi(q.p),coef=-2n*BigInt(d4*s4)*SCALE,p=BigInt(q.p*q.r);
  // positive factor (log X-log p) log p/(log X)^2; signs from coef.
  let a=(L-h)*l,b=(H-l)*h;
  assert(a>=0n);if(coef>=0n){low+=fl(coef*a,p*H*H);high+=ce(coef*b,p*L*L);}else{low+=fl(coef*b,p*L*L);high+=ce(coef*a,p*H*H);}
 }
 return [low,high];
};
for(let X of [50,100,200,500,1000]){let [l,h]=certified(X);console.log(JSON.stringify({X,lower:l.toString(),upper:h.toString(),scale:SCALE.toString()}));}
let [lo,hi]=certified(1000);assert(lo>543n*SCALE/10000n&&hi<544n*SCALE/10000n,"certified cutoff positive");
