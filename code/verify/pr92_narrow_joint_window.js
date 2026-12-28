// Exact replay on the archived eligible-prime table; run: node pr92_narrow_joint_window.js notes/data/pr92_active_order_eligible_primes_1e7.tsv
// Uses Number integer arithmetic only within the safe range p<=10^7; group order N is an archived input.
function scan(input) {
 const check=(x,m)=>{if(!x)throw Error(m)};
 const factor=n=>{let a=[];for(let q=2;q*q<=n;q+=(q===2?1:2)){if(n%q)continue;let e=0;while(n%q===0){n/=q;e++}a.push([q,e])}if(n>1)a.push([n,1]);return a};
 const bins=Array.from({length:5},()=>({eligible:0,screened:0,screenPairs:0,joint:0,jointPairs:0,nP:0,nPT:0,either:0,both:0}));
 let witnesses=[],total=0,screened=0,localChecks=0,coords=0;
 for(const line of input.trim().split(/\n/)){
  const [p,d,k,N,nx]=line.trim().split(/\s+/).map(Number);check(p>3&&p<=10000000&&N%d===0&&nx>0,"table");total++;
  const b=bins[Math.max(0,Math.ceil(Math.log10(p))-3)];b.eligible++;
  const I=N/d,fs=factor(I),qs=fs.map(x=>x[0]).filter(q=>q>2&&q**4>p&&q*q<p);
  if(!qs.length)continue;b.screened++;screened++;b.screenPairs+=qs.length;
  const mod=x=>{x%=p;return x<0?x+p:x};
  function pow(x,n){let r=1;x=mod(x);while(n){if(n%2)r=mod(r*x);x=mod(x*x);n=Math.floor(n/2)}return r}
  const inv=x=>{check(mod(x)!==0,"zero inverse");return pow(x,p-2)};
  const sq=x=>x===0||pow(x,(p-1)/2)===1;
  function sqrt(x){x=mod(x);if(!x)return 0;if(!sq(x))return null;if(p%4===3)return pow(x,(p+1)/4);let m=0,t=p-1;while(t%2===0){m++;t/=2}let z=2;while(sq(z))z++;let c=pow(z,t),r=pow(x,(t+1)/2),v=pow(x,t);while(v!==1){let i=0,w=v;while(w!==1){w=mod(w*w);i++}check(i<m,"sqrt");let f=pow(c,2**(m-i-1));r=mod(r*f);c=mod(f*f);v=mod(v*c);m=i}check(mod(r*r)===x,"sqrt verify");return r}
  const trim=a=>{while(a.length&&a[a.length-1]===0)a.pop();return a};
  const monic=a=>{a=trim(a.slice());if(!a.length)return a;let z=inv(a[a.length-1]);return a.map(x=>mod(x*z))};
  function rem(a,h){a=trim(a.slice());check(h.length&&h[h.length-1]===1,"monic");while(a.length>=h.length){let z=a[a.length-1],j=a.length-h.length;for(let i=0;i<h.length;i++)a[i+j]=mod(a[i+j]-z*h[i]);trim(a)}return a}
  function quotient(a,h){a=trim(a.slice());let q=Array(a.length-h.length+1).fill(0);while(a.length>=h.length){let z=a[a.length-1],j=a.length-h.length;q[j]=z;for(let i=0;i<h.length;i++)a[i+j]=mod(a[i+j]-z*h[i]);trim(a)}check(!a.length,"division");return trim(q)}
  function gcd(a,h){while(h.length){h=monic(h);let t=rem(a,h);a=h;h=t}return monic(a)}
  function pmul(a,b,h){if(!a.length||!b.length)return [];let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return rem(c,h)}
  function ppow(a,n,h){let r=[1];a=rem(a,h);while(n){if(n%2)r=pmul(r,a,h);a=pmul(a,a,h);n=Math.floor(n/2)}return r}
  function split(h){if(h.length<=1)return [];if(h.length===2)return [mod(-h[0])];for(let j=0;j<p;j++){let w=ppow([j,1],(p-1)/2,h);w[0]=mod((w[0]||0)-1);let f=gcd(h,trim(w));if(f.length>1&&f.length<h.length)return split(f).concat(split(quotient(h,f)))}throw Error("split")}
  const h=[-54,162,-189,100,-15,-6,1].map(mod);let xp=ppow([0,1],p,h);while(xp.length<2)xp.push(0);xp[1]=mod(xp[1]-1);
  const roots=split(gcd(h,trim(xp))).sort((a,b)=>a-b);
  const rhs=x=>mod(mod(x*x)*x-2*mod(x*x)+2*x);
  const P=[1,1],T=[0,0];
  function add(A,B){if(A===null)return B;if(B===null)return A;const [x,y]=A,[z,w]=B;if(x===z&&mod(y+w)===0)return null;const l=x===z?mod(mod(3*mod(x*x)-4*x+2)*inv(2*y)):mod(mod(w-y)*inv(z-x));const v=mod(mod(l*l)+2-x-z);return [v,mod(l*mod(x-v)-y)]}
  const neg=A=>A===null?null:[A[0],mod(-A[1])];
  function mul(n,A){let r=null;while(n){if(n%2)r=add(r,A);A=add(A,A);n=Math.floor(n/2)}return r}
  const pts=roots.filter(x=>{let g=mod(2*mod((1-x)*x)*mod(2-x));return g!==0&&sq(g)&&sq(rhs(x))}).map(x=>[x,sqrt(rhs(x))]);
  check(pts.length===nx,"eligible count p="+p);check(mul(d,P)===null,"P order");for(const [l] of factor(d))check(mul(d/l,P)!==null,"exact order");
  const key=A=>A===null?"O":A[0]+","+A[1];
  const M=Math.ceil(Math.sqrt(d)),baby=new Map();let v=null;for(let i=0;i<M;i++){baby.set(key(v),i);v=add(v,P)}const step=neg(mul(M,P));
  function member(A){let w=A;for(let j=0;j<=Math.floor((d-1)/M);j++){const i=baby.get(key(w));if(i!==undefined&&j*M+i<d)return true;w=add(w,step)}return false}
  let activeCount=0,has=false,a1=false,a2=false,seen=new Set();
  for(const U of pts){
   check(mul(N,U)===null,"N annihilator");
   let j=I;check(member(mul(j,U)),"I kills quotient");
   for(const [l] of fs)while(j%l===0&&member(mul(j/l,U)))j/=l;
   check(member(mul(j,U)),"relative order");for(const [l] of factor(j))check(!member(mul(j/l,U)),"exact relative order");
   const R=I/j,nP=(j===1),nPT=member(add(U,T));if(nP)activeCount++;
   for(const q of qs){
    if(N%(q*q)!==0||p%q!==1){check((R%q===0)===(mul(N/q,U)===null),"cyclic q crosscheck");localChecks++}
    if(R%q!==0)continue;
    has=true;seen.add(q);a1||=nP;a2||=nPT;coords++;
    witnesses.push({p,q,N,d,x:U[0],y:U[1],I,R,c:R/q,nP,nPT});
   }
  }
  check(activeCount===k,"archived active count p="+p);
  if(has){b.joint++;b.jointPairs+=seen.size}if(a1)b.nP++;if(a2)b.nPT++;if(a1||a2)b.either++;if(a1&&a2)b.both++;
 }
 return {total,screened,localChecks,coords,bins,witnesses};
}
if(require.main===module){const fs=require('fs');console.log(JSON.stringify(scan(fs.readFileSync(process.argv[2],'utf8')),null,2));}
module.exports={scan};
