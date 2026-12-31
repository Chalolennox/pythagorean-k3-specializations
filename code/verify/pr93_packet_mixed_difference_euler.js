// Exact replay on finite divisor boxes; Node.js, stdlib only, under a second.
// Artificial bit arrays test the identities, not EDS convergence. Not CI-wired.
const primes=[2,3,7,11], caps=[4,3,2,2];let A=[1];
for(let i=0;i<primes.length;i++){const old=A;A=[];for(let j=0;j<=caps[i];j++)for(const a of old)A.push(a*primes[i]**j)}
A.sort((a,b)=>a-b);const N=primes.reduce((a,p,i)=>a*p**caps[i],1);
const D=new Map(A.map(a=>[a,A.filter(d=>a%d===0)]));let tests=0;
for(let seed=1;seed<=40;seed++){
  const h=new Map(A.map(a=>[a,Number((BigInt(a)*BigInt(seed+7)+BigInt(a%13)*BigInt(seed*seed+3))%17n<8n)]));
  const delta=new Map(),c=new Map();
  for(let a of A){let x=0,y=0;for(let d of D.get(a)){x^=h.get(d);const u=a/d;if(primes.every(p=>u%(p*p)!==0))y^=h.get(d)}delta.set(a,x);c.set(a,y)}
  for(let a of A){let x=0,y=0;for(let d of D.get(a)){const b=Math.sqrt(a/d);if(Number.isInteger(b)){x^=c.get(d);if(primes.every(p=>b%(p*p)!==0))y^=delta.get(d)}}if(x!==delta.get(a)||y!==c.get(a))throw Error("inversion");tests++}
  let j=0n,k=0n;for(let a of A){const wt=BigInt(N/a);j+=wt*BigInt(delta.get(a));k+=wt*BigInt(c.get(a))}
  if(6n*j>10n*k||6n*k>10n*j)throw Error("comparison")
}
console.log({boxSize:A.length,seeds:40,tests,weightedComparisons:40,status:"PASS"});
