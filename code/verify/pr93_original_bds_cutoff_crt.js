// Exact natural-density block histogram of the original finite-cutoff model.
// Run: node code/verify/pr93_original_bds_cutoff_crt.js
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
  for(let t of [s])out[t]=add(out[t]||Z,w);
 }
 // out stores the exact real word mass for even starting parity.
 return out;
}

const clocks=[];
for(let p=5;p<=1000;p++){
 if(p===23||!Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).every(d=>p%d!==0))continue;
 const modp=x=>((x%p)+p)%p,mul=(a,b)=>modp(a*b);
 let inv=new Int32Array(p);inv[1]=1;
 for(let j=2;j<p;j++)inv[j]=p-Math.floor(p/j)*inv[p%j]%p;
 const pow=(a,n)=>{let x=1;while(n){if(n%2)x=mul(x,a);a=mul(a,a);n=Math.floor(n/2)}return x};
 const good=t=>{let s=mul(t,t);return modp(mul(modp(mul(s-30,s)-24),s)-1)===0&&pow(modp(2*mul(t,1-s)),(p-1)/2)===1};
 let x=1,y=1,n=1,hits=[];
 while(true){
  if(good(modp(1-x)))hits.push(n);
  if(x===1&&y===p-1)break;
  let l=x===1?inv[2]:mul(y-1,inv[modp(x-1)]),z=modp(l*l+1-x);y=modp(l*(x-z)-y);x=z;n++;
  assert(n<=p+1+2*Math.ceil(Math.sqrt(p)),"walk");
 }
 if(hits.length)clocks.push([p,n+1,hits]);
}
assert(JSON.stringify(clocks)===JSON.stringify([[83,39,[12,16,23,27]],[149,84,[16,68]],[197,92,[33,59]],[307,163,[3,37,126,160]],[547,51,[10,41]],[631,338,[67,271]],[757,356,[72,84,272,284]],[823,426,[22,211,215,404]]]),"clock check");
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
const hist=[];
for(let parity=0;parity<2;parity++){
 const cs=clocks.map(([p,r,h])=>{let d=r/gcd(r,2),hs=new Set(h),m=new Uint8Array(d);for(let k=0;k<d;k++)for(let j=0;j<8;j++)if(hs.has((2*k+parity+j)%r))m[k]^=1<<j;return {p,d,m}});
 let L=1;for(let i=0;i<cs.length;i++)for(let j=i+1;j<cs.length;j++)L=lcm(L,gcd(cs[i].d,cs[j].d));
 let priv=cs.map(c=>c.d/gcd(c.d,L)),D=BigInt(L)*priv.reduce((s,t)=>s*BigInt(t),1n),total=Array(256).fill(0n);
 for(let i=0;i<priv.length;i++)for(let j=i+1;j<priv.length;j++)assert(gcd(priv[i],priv[j])===1);
 for(let a=0;a<L;a++){
  let hist=Array(256).fill(0n);hist[0]=1n;
  for(let i=0;i<cs.length;i++){
   let {d,m}=cs[i],h=Array(256).fill(0);
   for(let u=0;u<priv[i];u++)h[m[(a+L*u)%d]]++;
   let hh=Array(256).fill(0n);
   for(let j=0;j<256;j++)if(hist[j])for(let k=0;k<256;k++)if(h[k])hh[j^k]+=hist[j]*BigInt(h[k]);hist=hh;
  }
  for(let j=0;j<256;j++)total[j]+=hist[j];
 }
 assert(total.reduce((s,x)=>s+x,0n)===D);
 assert(L===78&&D===2858569214046n&&total.every(x=>x>0n));
 hist.push({parity,D,counts:total});
}
const raw=words(8),real=Array.from({length:256},()=>[0,0,0]);
for(let [s,a] of Object.entries(raw)){let i=[...s].reduce((v,b,j)=>v+(Number(b)<<j),0);real[i]=a;}
const approx=[1,.39806634354026,.29567987352534367];
const D=hist[0].D,A=Array.from({length:256},()=>[0n,0n,0n]),cond=[];
for(let e=0;e<2;e++){
 let B=Array.from({length:256},()=>[0n,0n,0n]);
 // Negative of C_X (global complementation preserves collisions).
 for(let i=0;i<256;i++)if(real[i].some(Boolean))for(let j=0;j<256;j++){let k=i^j^(e?255:0),v=hist[e].counts[j];for(let l=0;l<3;l++) B[k][l]+=v*BigInt(real[i][l]);}
 for(let i=0;i<256;i++)for(let l=0;l<3;l++)A[i][l]+=B[i][l];
 cond.push(B);
}
const stat=(B,denom)=>{
 let d=denom*BigInt(S);
 let hi=B.map(a=>a.reduce((v,x,i)=>v+x*BigInt(box[i][x>=0n?1:0]),0n)),lo=B.map(a=>a.reduce((v,x,i)=>v+x*BigInt(box[i][x>=0n?0:1]),0n));
 assert(lo.every(x=>x>=0n));let u=hi.reduce((v,x)=>v+x*x,0n),l=lo.reduce((v,x)=>v+x*x,0n);
 let sums=[0,1,2].map(i=>B.reduce((v,a)=>v+a[i],0n));assert(sums[0]===denom&&sums[1]===0n&&sums[2]===0n);
 assert(u*32n<d*d);
 let p=B.map(a=>a.reduce((v,x,i)=>v+Number(x)*approx[i],0)/Number(denom));
 return {collision:p.reduce((v,x)=>v+x*x,0),lower:Number(l)/Number(d*d),upper:Number(u)/Number(d*d),upperNum:u.toString(),upperDen:(d*d).toString()};
};
const result={mixed:stat(A,2n*D),even:stat(cond[0],D),odd:stat(cond[1],D),pPositive:hist.map(h=>h.counts.reduce((s,x,j)=>s+(j&1?0:Number(x)),0)/Number(D))};
console.log(JSON.stringify(result,null,2));
