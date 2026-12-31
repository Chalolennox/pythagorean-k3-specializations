// Zero-integral two-scale test: certified full relative prime lower mean on n=2 mod 4, d>0.
// Run: node code/verify/pr93_bsd_zero_integral_kernel.js
"use strict";
function run(ratio){
const assert=(x,m)=>{if(!x)throw Error(m||"assert")};
const gcd=(a,b)=>b?gcd(b,a%b):a, Xcut=1000,SCALE=10n**15n,TERMS=24;
const series=(a,b)=>{let pa=a,pb=b,lo=0n;for(let i=0;i<TERMS;i++){lo+=(2n*SCALE*pa)/(BigInt(2*i+1)*pb);pa*=a*a;pb*=b*b;}return [lo,lo+BigInt(TERMS)+1n];};
const log2=series(1n,3n);
const logi=n=>{let k=0n,b=1n,N=BigInt(n);while(2n*b<=N){b*=2n;k++;}let [l,h]=series(N-b,N+b);return [l+k*log2[0],h+k*log2[1]];};
const fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ce=(a,b)=>-fl(-a,b);
const [L,H]=logi(Xcut); const [m,b]=ratio.map(BigInt);
function localFactory(p){
 const [l,h]=logi(p),w=[];
 for(let j=1,pj=p;pj<Xcut;j++,pj*=p){
  let a,c,den;
  if(BigInt(pj)**b<=BigInt(Xcut)**m){a=BigInt(j)*l*l;c=BigInt(j)*h*h;den=m;}
  else{a=(L-BigInt(j)*h)*l;c=(H-BigInt(j)*l)*h;den=b-m;}
  assert(a>=0n);
  w.push([2n*SCALE*b*a,den*BigInt(pj)*H*H,2n*SCALE*b*c,den*BigInt(pj)*L*L]);
 }
 const cache=new Map();
 return a=>{
  if(a===null)return [0n,0n];if(cache.has(a))return cache.get(a);
  let u=2n,v=BigInt(a),lo=0n,hi=0n;
  for(let [wl,dl,wh,dh] of w){
   let c=-v;
   if(c>=0n){lo+=fl(c*wl,dl);hi+=ce(c*wh,dh);}
   else{lo+=fl(c*wh,dh);hi+=ce(c*wl,dl);}
   [u,v]=[v,BigInt(a)*v-BigInt(p)*u];
  }
  let ans=[lo,hi];cache.set(a,ans);return ans;
 };
}
const min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
function hypDepth(p,r,tExpected){
 const pp=BigInt(p),M=pp*pp,mod=x=>((x%M)+M)%M;
 const inv=a=>{let t=0n,nt=1n,r=M,nr=mod(a);while(nr){let q=r/nr;[t,nt]=[nt,t-q*nt];[r,nr]=[nr,r-q*nr]}assert(r===1n,"inv");return mod(t)};
 const a=mod(2n*inv(3n)),P=[inv(3n),1n,1n],O=[1n,1n,0n];
 const mul=(x,y)=>mod(x*y),sq=x=>mul(x,x);
 const dbl=([X,Y,Z])=>{if(Z===0n)return O;let A=sq(X),B=sq(Y),C=sq(B),D=mod(2n*(sq(X+B)-A-C)),e=mod(3n*A+mul(a,sq(sq(Z)))),F=sq(e),X3=mod(F-2n*D),Y3=mod(mul(e,D-X3)-8n*C),Z3=mul(2n*Y,Z);return [X3,Y3,Z3]};
 const add=([X,Y,Z])=>{if(Z===0n)return P;let [u,v]=P,z2=sq(Z),U2=mul(u,z2),S2=mul(v,mul(z2,Z)),H=mod(U2-X),rr=mod(S2-Y);if(H===0n&&rr===0n)return dbl([X,Y,Z]);let HH=sq(H),I=mod(4n*HH),J=mul(H,I),R=mod(2n*rr),V=mul(X,I),X3=mod(sq(R)-J-2n*V),Y3=mod(mul(R,V-X3)-2n*mul(Y,J)),Z3=mod(sq(Z+H)-z2-HH);return [X3,Y3,Z3]};
 let Q=O;for(let b of (r/2).toString(2)){Q=dbl(Q);if(b==="1")Q=add(Q);}
 let [X,Y,Z]=Q,y=mul(Y,inv(mul(sq(Z),Z))),z=mod(mul(X,inv(sq(Z)))+2n*inv(3n));
 assert(mod(y*y-(z*z*z-2n*z*z+2n*z))===0n,"base lift");
 assert((1n-z-BigInt(tExpected))%pp===0n && y%pp===0n,"hyp lift");
 return {depth1:y!==0n,unitY:Number(y/pp)};
}
const rows=[];
let totals={known:0n,hyp:0n,pole:0n,d0:0n,nodal:0n};
// p=2 both additive on the progression, p=3 both good with a3=0 or twist additive.
totals.p3=min([0n,localFactory(3)(0)[0]]);
for(let p=5;p<Xcut;p++){
 if(!Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).every(d=>p%d!==0))continue;
 const mod=x=>((x%p)+p)%p,mul=(a,b)=>mod(a*b),inv=new Int32Array(p),chi=new Int8Array(p);inv[1]=1;chi.fill(-1);chi[0]=0;
 for(let j=1;j<p;j++){if(j>1)inv[j]=p-Math.floor(p/j)*inv[p%j]%p;chi[mul(j,j)]=1;}
 let local=localFactory(p);
 const trace=(a,b)=>{let ap=0;for(let z=0;z<p;z++)ap-=chi[mod(mul(mul(z,z),z)+mul(a,z)+b)];return ap;};
 const worstGood=ap=>local(ap)[0]-max([local(ap)[1],local(-ap)[1],0n]);
 const calc=t=>{
  let s=t===null?null:mul(t,t);
  if(s===p-1)return {kind:"hyp",t};
  let A=t===null?p-1:mul(1-s,inv[mod(1+s)]),B=t===null?0:mul(2*t,inv[mod(1+s)]);
  let a=mod(4*A),b=mod(-8*B);
  if(!A)return {kind:"pole",v:worstGood(trace(a,b))};
  let q=mod(144-6*mul(B,inv[A])),d=mod(mul(mul(q,q),q)+mul(a,q)+b);
  if(mod(4*mul(mul(A,A),A)+27*mul(B,B))===0){assert(chi[d]===1,"nodal square");return {kind:"nodal",v:0n};}
  let ap=trace(a,b);
  if(!d)return {kind:"d0",v:worstGood(ap)};
  let vp=trace(mul(mul(d,d),a),mul(mul(mul(d,d),d),b));
  assert(vp===chi[d]*ap,"twist");
  return {kind:"known",v:chi[d]===1?0n:local(ap)[0]-local(vp)[1]};
 };
 let x=1,y=1,n=1,states=[],cache=new Map();
 while(true){let t=mod(1-x);if(!cache.has(t))cache.set(t,calc(t));states.push(cache.get(t));if(x===1&&y===p-1)break;
  let l=x===1?inv[2]:mul(y-1,inv[mod(x-1)]),z=mod(l*l+1-x);y=mod(l*(x-z)-y);x=z;n++;
  assert(mod(y*y-(mul(mul(x,x),x)-2*mul(x,x)+2*x))===0,"on base");
  assert(n<=p+1+2*Math.ceil(Math.sqrt(p)),"walk");
 }
 states.push(calc(null));let r=n+1,d4=gcd(r,4),subtotal={known:0n,hyp:0n,pole:0n,d0:0n,nodal:0n},info=[];
 for(let j=0;j<r;j++)if((j+1)%d4===2%d4){
  let {kind,v,t}=states[j];
  if(kind==="hyp"){
   assert(j+1===r/2&&r%8===4,"unique order two on progression");
   let leg=chi[mod(18-t)],depth=hypDepth(p,r,t);assert(leg!==0,"hyp exceptional");
   if(leg===1)v=0n;
   else{
    assert(depth.depth1,"requires depth one for nonsquare d");let poss=Array.from({length:2*Math.floor(2*Math.sqrt(p))+1},(_,i)=>i-Math.floor(2*Math.sqrt(p))).map(local).concat([[0n,0n]]);
    // Only even v(y), probability 1/(p+1), is good reduction for E and V.
    v=fl(min(poss.map(x=>x[0]))-max(poss.map(x=>x[1])),BigInt(p+1));
   }
   info.push({t,leg,...depth});
  }
  subtotal[kind]+=v;
 }
 for(let k of Object.keys(subtotal)){subtotal[k]=fl(subtotal[k]*BigInt(d4),BigInt(r));totals[k]+=subtotal[k];}
 rows.push({p,r,info,subtotal:Object.fromEntries(Object.entries(subtotal).map(([k,v])=>[k,v.toString()]))});
}
assert(rows.length===166,"prime count");
assert(rows.reduce((s,x)=>s+x.info.length,0)===24,"hyp count");
let total=Object.values(totals).reduce((a,b)=>a+b,0n);

if(ratio[0]===3&&ratio[1]===4)assert(total>1173n*SCALE/10000n,"certified positive margin");
console.log(JSON.stringify({ratio,scale:SCALE.toString(),totals:Object.fromEntries(Object.entries(totals).map(([k,v])=>[k,v.toString()])),total:total.toString()}));
}
for(const ratio of [[1,4],[1,3],[1,2],[2,3],[3,4],[4,5]])run(ratio);
