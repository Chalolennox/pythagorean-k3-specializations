// Exact finite-clock / real-cylinder matching certificate for adjacent positives.
// Run: node code/verify/pr93_adjacent_companion_matching.js
// No external packages. Rational enclosures inherited from the executed
// pr93_sturmian_return_gap_certificate.py (rounded OUTWARD to 10^-12).
const rows=[];
for(let p=5;p<=1000;p++){
  if(p===23||Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).some(q=>p%q===0))continue;
  const mod=x=>((x%p)+p)%p;
  const pow=(a,n)=>{let b=1;for(a=mod(a);n;n=Math.floor(n/2),a=mod(a*a))if(n%2)b=mod(b*a);return b};
  let Q=[1,1],hits=[],r=1;
  while(Q){
    let [x,y]=Q,t=mod(1-x),s=mod(t*t);
    if(mod(((s-30)*s-24)*s-1)===0&&pow(2*t*(1-s),(p-1)/2)===1)hits.push(r);
    if(x===1&&mod(y+1)===0){Q=null;r++;break}
    let k=x===1?mod((3*x*x-4*x+2)*pow(2*y,p-2)):mod((1-y)*pow(1-x,p-2));
    let z=mod(k*k+2-x-1);Q=[z,mod(k*(x-z)-y)];r++;
    if(r>p+1+2*Math.sqrt(p)+2)throw Error('order');
  }
  if(hits.length)rows.push({p,r,hits});
}
const expected=[
 [83,39,[12,16,23,27]],[149,84,[16,68]],[197,92,[33,59]],
 [307,163,[3,37,126,160]],[547,51,[10,41]],[631,338,[67,271]],
 [757,356,[72,84,272,284]],[823,426,[22,211,215,404]]];
if(JSON.stringify(rows.map(({p,r,hits})=>[p,r,hits]))!==JSON.stringify(expected))throw Error('prime scan');
const clocks=rows.map(({p,r,hits})=>{
  const period=r%2?r:r/2;
  return {p,period,a:Array.from({length:period},(_,m)=>hits.includes((2*m+1)%r)?1:0)};
}).filter(x=>x.a.some(Boolean));
const groups=[[83,547,631,823],[197],[307]],gcd=(a,b)=>b?gcd(b,a%b):a;
const H=[295679871273n,295679875780n], A=[201763359055n,201763361430n], C=[464129364909n,464129365225n],S=1000000000000n;
const B=[[1n,0n,0n,0n],[0n,0n,-1n,S/2n],[0n,1n,0n,0n],[0n,-1n,0n,S],[0n,0n,1n,S/2n],[-1n,0n,0n,S]];
const enc=e=>{let u=e[3],v=e[3];for(let [i,R] of [[0,A],[1,C],[2,H]]){let a=e[i]*R[0],b=e[i]*R[1];u+=a<b?a:b;v+=a<b?b:a}return[u,v]};
const fld=(a,b)=>a>=0?a/b:-((-a+b-1n)/b);
function red(e){let [lo,hi]=enc(e);if(fld(lo,S)!==fld(hi,S))throw Error('wrap');return[...e.slice(0,3),e[3]-fld(lo,S)*S]}
function real(L){
  let cuts=new Map();
  for(let j=0;j<L;j++)for(let e0 of B){
    let e=red([e0[0],e0[1],e0[2]-2n*BigInt(j),e0[3]]),key=e.join(',');
    if(!cuts.has(key))cuts.set(key,{e,flip:0});cuts.get(key).flip^=1<<j;
  }
  let cs=[...cuts.values()].sort((a,b)=>Number(enc(a.e)[0]-enc(b.e)[0]));
  for(let i=1;i<cs.length;i++)if(enc(cs[i-1].e)[1]>=enc(cs[i].e)[0])throw Error('order');
  if(cs.length!==5*L+1)throw Error('cut count');
  let w=0;
  for(let j=0;j<L;j++){
    const q=enc(red([0n,0n,2n*BigInt(j),0n]));let hits=0;
    for(let b of B){let e=enc(b);if(q[0]>e[1])hits++;else if(q[1]>=e[0])throw Error('membership')}
    if(hits%2)w|=1<<j;
  }
  const first=w;let cells=[];
  for(let i=0;i<cs.length;i++){
    w^=cs[i].flip;let e=cs[i].e,f=cs[(i+1)%cs.length].e;
    cells.push({w,e:f.map((v,k)=>v-e[k]+((i===cs.length-1&&k===3)?S:0n))});
  }
  if(w!==first)throw Error('sweep');return cells;
}
function dist(L){
  let d=new Map([[0,1]]),P=1;
  for(const ps of groups){
    let c=clocks.filter(x=>ps.includes(x.p)),r=c.reduce((x,y)=>x*y.period/gcd(x,y.period),1);
    if(gcd(P,r)!==1)throw Error('CRT');
    let a=new Uint8Array(r);
    for(const {period,a:b} of c)for(let m=0;m<r;m++)a[m]^=b[m%period];
    let z=0;for(let j=0;j<L;j++)z|=a[j%r]<<j;
    let H=new Map();
    for(let m=0;m<r;m++){H.set(z,(H.get(z)||0)+1);z=(z>>>1)|(a[(m+L)%r]<<(L-1))}
    let out=new Map();
    for(let [i,v] of d)for(let [j,w] of H)out.set(i^j,(out.get(i^j)||0)+v*w);
    d=out;P*=r;
  }
  if([...d.values()].reduce((a,b)=>a+b,0)!==P||P!==4588393602)throw Error('count');
  return{d,P};
}
for(let L of [2,4,8,12,16,20]){
  let {d,P}=dist(L),cells=real(L),mask=(1<<L)-1;
  if(!Number.isSafeInteger(P*L))throw Error('count overflow');
  // Maximum number of pairwise vertex-disjoint adjacent 11 edges.
  const score=new Uint8Array(1<<L);
  for(let z=1;z<=mask;z++)score[z]=(z&3)===3?1+score[z>>>2]:score[z>>>1];
  let total=[0n,0n,0n,0n];
  for(let {w,e} of cells){
    let cnt=0;
    // z is the eligible-prime count PARITY mask, so complement to get W-positive;
    // then XOR g to get V-positive.
    for(let [z,n] of d)cnt+=score[(z^mask)^w]*n;
    for(let j=0;j<4;j++)total[j]+=BigInt(cnt)*e[j];
  }
  let [lo,hi]=enc(total),denom=BigInt(P)*BigInt(L)*S;
  if(L===20&&!(lo*10000000n>3094248n*denom&&hi*10000000n<3094250n*denom))throw Error('target');
  console.log(JSON.stringify({L,period:P,masks:d.size,cells:cells.length,
    lower:Number(lo)/Number(denom),upper:Number(hi)/Number(denom),coeff:total.map(String)}));
}
