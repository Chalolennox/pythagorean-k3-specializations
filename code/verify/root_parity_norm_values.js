// Node.js: node code/verify/root_parity_norm_values.js [data/factorizations.json]
// Exact rational and modular replay, reusing archived factor primality.
const fs = require('fs');
const entries=JSON.parse(fs.readFileSync(process.argv[2]||'data/factorizations.json','utf8')).entries;
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t}return a}
function rat(u,v){if(v<0n){u=-u;v=-v}let g=gcd(u,v);return [u/g,v/g]}
const sub=(a,b)=>rat(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const mod=(x,p)=>(x%p+p)%p;
function pow(a,b,p){let s=1n;a=mod(a,p);while(b){if(b&1n)s=s*a%p;a=a*a%p;b>>=1n}return s}
function leg(x,p){let a=pow(x,(p-1n)/2n,p);if(a===p-1n)return -1;if(a===0n||a===1n)return Number(a);throw Error('Euler criterion failed')}
const ts={1:[0n,1n],2:[3n,4n]};
const max=Math.max(...entries.map(e=>e.n));
for(let n=2;n<max;n++){let [u,v]=ts[n];ts[n+1]=sub(rat((2n*u-4n*v)*v,u*u),ts[n-1])}
console.log('orbit,n,N1,N2,N3');
for(const e of entries.filter(x=>x.status==='complete')){
 let [u,v]=ts[e.n];
 if(e.orbit==='nP+T')[u,v]=rat(u+v,u-v);
 let F=u**6n-30n*u**4n*v**2n-24n*u**2n*v**4n-v**6n,N=abs(F);
 while(N%2n===0n)N/=2n;while(N%3n===0n)N/=3n;
 if(N!==BigInt(e.N)||e.primes.reduce((a,b)=>a*BigInt(b),1n)!==N||new Set(e.primes).size!==e.primes.length)throw Error('product mismatch');
 let c=[0,0,0], norms=[1n,1n,1n];
 for(const pp of e.primes){
   let p=BigInt(pp),t=mod(u*pow(v,p-2n,p),p);
   if(mod(t**6n-30n*t**4n-24n*t**2n-1n,p)!==0n)throw Error('root');
   let chi=leg(2n*t*(1n-t*t),p);
   if(p===23n){if(chi!==-1)throw Error('23 eligible');continue}
   let d=leg(69n,p),s=leg(t*(30n*t+2n-t**3n),p);
   if(!d||!s||!chi)throw Error('zero character');
   if(chi===1){const i=d===-1?0:s===-1?1:2;c[i]++;norms[i]*=p;}
 }
 const d0=c[0]+c[1]+c[2],d1=c[1]+c[2],d2=c[2];
 let signs=c.map(n=>n%2?'-':'+').join('');
 let f=e.orbit==='nP'||[0,4,6,7,8,10,11,12,14].includes(e.n%18)?1:-1;
 let W=f*(d0%2?-1:1);
 let eps=f*((e.primes.length-d0)%2?-1:1);
 if(eps!==(e.orbit==='nP'?([0,1,5].includes(e.n%6)?1:-1):(e.n%3===0?1:-1)))throw Error('reciprocity mismatch');
 console.log([e.orbit,e.n,...norms].join(','));
}
