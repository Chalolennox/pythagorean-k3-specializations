// Exact CRT construction of a 46-negative block at cutoff 10000.
// Modified finite-clock scan from pr93_companion_five_gap_application.js.
// No external dependencies; all real endpoints checked with BigInt intervals.
const rows=[];
for(let p=5;p<=10000;p++){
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

const clocks=rows.map(({p,r,hits})=>({p,r:r%2?r:r/2,hit:Array.from({length:r%2?r:r/2},(_,m)=>m).filter(m=>hits.includes((2*m+1)%r))})).filter(x=>x.hit.length);
if(rows.length!==74||clocks.length!==57)throw Error('scan count');
function fac(n){let a=[];for(let d=2;d*d<=n;d++)if(n%d===0){let q=1;while(n%d===0){n/=d;q*=d}a.push([d,q])}if(n>1)a.push([n,n]);return a}
let freq={};for(let x of clocks)for(let [p,q] of fac(x.r))freq[p]=(freq[p]||0)+1;
for(let x of clocks){x.fixed=fac(x.r).filter(([p])=>freq[p]>1).reduce((a,[p,q])=>a*q,1);x.free=x.r/x.fixed}
const S=1000000000000n,H=[295679871273n,295679875780n], A=[201763359055n,201763361430n], C=[464129364909n,464129365225n];
const B=[[A[0],A[1]],[S/2n-H[1],S/2n-H[0]],C,[S-C[1],S-C[0]],[S/2n+H[0],S/2n+H[1]],[S-A[1],S-A[0]]];
const L=46,b=23,eps=100000n; // all starting phases in (0,10^-7)
let g=[];
for(let j=0;j<L;j++){
 let lo=2n*BigInt(j)*H[0],hi=2n*BigInt(j)*H[1]+eps;
 if(lo/S!==hi/S)throw Error('wrap');lo%=S;hi%=S;
 let hits=0;for(let [u,v] of B)if(lo>v)hits++;else if(hi>=u)throw Error('boundary');
 g.push(hits%2)
}
let target=g.map(x=>1^x),opts=[],chosen=[];
for(let i=0;i<clocks.length;i++){
 let {r,hit,fixed}=clocks[i],m0=b%fixed,oc=new Map();
 for(let a=m0;a<r;a+=fixed){
 let bits=[];for(let j=0;j<L;j++)if(hit.includes((a+j)%r))bits.push(j);
 if(bits.length===0)oc.set(-1,a);else if(bits.length===1)oc.set(bits[0],a)}
 if(!oc.has(-1)){chosen[i]=m0;for(let j=0;j<L;j++)if(hit.includes((m0+j)%r))target[j]^=1;opts[i]=new Map()}else{chosen[i]=oc.get(-1);opts[i]=oc}
}
let assigned=Array(clocks.length).fill(-1);
function aug(j,seen){for(let i=0;i<clocks.length;i++)if(opts[i].has(j)&&!seen.has(i)){seen.add(i);if(assigned[i]===-1||aug(assigned[i],seen)){assigned[i]=j;return true}}return false}
for(let j=0;j<L;j++)if(target[j]&&!aug(j,new Set()))throw Error('matching');
for(let i=0;i<clocks.length;i++)if(assigned[i]!==-1)chosen[i]=opts[i].get(assigned[i]);
const gcd=(a,b)=>b?gcd(b,a%b):a;
let period=1n;for(let {r} of clocks)period=period*BigInt(r)/gcd(period,BigInt(r));
for(let i=0;i<clocks.length;i++)for(let k=0;k<i;k++)if(BigInt(chosen[i]-chosen[k])%gcd(BigInt(clocks[i].r),BigInt(clocks[k].r))!==0n)throw Error('incompatible CRT');
let v=[];
for(let j=0;j<L;j++){let parity=0;
 for(let i=0;i<clocks.length;i++){let {r,hit}=clocks[i];parity^=+hit.includes((chosen[i]+j)%r)}
 v.push(1^parity^g[j]);
}
if(v.some(Boolean))throw Error('nonzero bit');
// recover one concrete generalized CRT residue for reproducibility
let m=0n,modulus=1n;
for(let i=0;i<clocks.length;i++){
 let r=BigInt(clocks[i].r),a=BigInt(chosen[i]),d=gcd(modulus,r);
 let n=r/d;
 let k=0n;while(k<n&&(m+modulus*k-a)%r!==0n)k++;
 if(k===n)throw Error('CRT construction');
 m+=modulus*k;modulus*=n;
}
if(modulus!==period)throw Error('period');
for(let i=0;i<clocks.length;i++)if(m%BigInt(clocks[i].r)!==BigInt(chosen[i]))throw Error('residue replay');
console.log(JSON.stringify({L,phase:'(0,10^-7)',active:clocks.length,g:g.join(''),v:v.join(''),m:m.toString(),period:period.toString(),residues:clocks.map(({p,r},i)=>[p,r,chosen[i]])}));
