// Exact replay of odd-orbit reciprocity using the archived certified F factors.
// Run from repository root: node code/verify/pr93_isogenous_norm_reciprocity.js
const fs=require("fs"), es=JSON.parse(fs.readFileSync("data/factorizations.json","utf8")).entries.filter(e=>e.orbit==="nP"&&e.status==="complete"&&e.n%2===1);
const abs=x=>x<0n?-x:x;
const gcd=(x,y)=>{while(y)[x,y]=[y,x%y];return abs(x)};
const sqrt=n=>{if(n<0n)throw Error("sqrt");if(n===0n)return 0n;let a=n,b=(a+1n)/2n;while(b<a){a=b;b=(a+n/a)/2n}return a};
const strip=n=>{n=abs(n);if(n===0n)throw Error("zero");for(let p of [2n,3n])while(n%p===0n)n/=p;return n};
const chi=(a,p)=>{a=(a%p+p)%p;let r=1n,k=(p-1n)/2n;while(k){if(k&1n)r=r*a%p;a=a*a%p;k>>=1n}return r===1n?1:r===p-1n?-1:0};
let w=[0n,1n,2n,3n,-20n];
for(let n=5;n<=Math.max(...es.map(e=>e.n))+1;n++){let j=n>>1;w.push(n%2?w[j+2]*w[j]**3n-w[j-1]*w[j+1]**3n:w[j]*(w[j+2]*w[j-1]**2n-w[j-2]*w[j+1]**2n)/2n)}
let seen={P2:new Set(),P3:new Set()};
for(const e of es){let n=e.n,u=w[n-1]*w[n+1],v=w[n]**2n,g=gcd(u,v);u/=g;v/=g;let F=u**6n-30n*u**4n*v*v-24n*u*u*v**4n-v**6n,H=sqrt(u*u+v*v),V=sqrt(v),P=strip(u*V*H);
if(abs(F)!==BigInt(e.N)||H*H!==u*u+v*v||V*V!==v||gcd(P,F)!==1n||((F%8n)+8n)%8n!==7n)throw Error("identity");
let product=1,rows=[],counted=1n,X=[1,1,1],L=[1,1,1],chars=[1,1,1];
for(let ps of e.primes){let p=BigInt(ps);counted*=p;let d=chi(69n,p),b=chi(u*(-(u**3n)+30n*u*v*v+2n*v**3n),p),c=chi(P,p),eligible=chi(2n*u*v*(v*v-u*u),p);
let i=d===-1?0:b===-1?1:2;X[i]*=c;L[i]*=-1;product*=c;
for(let [j,x] of [strip(u),strip(V),strip(H)].entries())chars[j]*=chi(x,p);
if(i)seen["P"+(i+1)].add(c);rows.push({p:ps,type:"P"+(i+1),c,eligible})}
const rhs=strip(V)%4n===1n?1:-1;
if(counted!==abs(F)||product!==rhs||chars[0]!==1||chars[1]!==rhs||chars[2]!==1)throw Error("reciprocity");
console.log(JSON.stringify({n,X,L,product,rhs,chars,rows}));
}
if(seen.P2.size!==2||seen.P3.size!==2)throw Error("nonconstancy check");
console.log("PASS: reciprocity and both xi signs in both split populations; archived factors, no new primality certificates");
