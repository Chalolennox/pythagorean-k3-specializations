// Exact integer replay for the principal-half-height rotation selector.
// Run from repo root with node; archived primality certificates are inputs.
const fs=require("fs"),es=JSON.parse(fs.readFileSync("data/factorizations.json","utf8")).entries.filter(e=>e.orbit==="nP"&&e.status==="complete"&&e.n%2===1);
const mod=(a,p)=>(a%p+p)%p;
const pow=(a,k,p)=>{let r=1n;a=mod(a,p);while(k){if(k&1n)r=r*a%p;a=a*a%p;k>>=1n}return r};
const chi=(a,p)=>{let r=pow(a,(p-1n)/2n,p);return r===1n?1:r===p-1n?-1:0};
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a<0n?-a:a};
const sqrt=(a,p)=>{a=mod(a,p);if(chi(a,p)!==1)throw Error("nonresidue");if(p%4n===3n)return pow(a,(p+1n)/4n,p);let q=p-1n,s=0;while(q%2n===0n){q/=2n;s++}let z=2n;while(chi(z,p)!==-1)z++;let c=pow(z,q,p),x=pow(a,(q+1n)/2n,p),t=pow(a,q,p),m=s;while(t!==1n){let i=0,y=t;while(y!==1n){y=y*y%p;i++;if(i>=m)throw Error("sqrt")};let b=pow(c,1n<<BigInt(m-i-1),p);x=x*b%p;t=t*b%p*b%p;c=b*b%p;m=i;}if(x*x%p!==a)throw Error("sqrt");return x};
let w=[0n,1n,2n,3n,-20n];for(let n=5;n<=Math.max(...es.map(e=>e.n))+1;n++){let j=n>>1;w.push(n%2?w[j+2]*w[j]**3n-w[j-1]*w[j+1]**3n:w[j]*(w[j+2]*w[j-1]**2n-w[j-2]*w[j+1]**2n)/2n)}
for(const e of es){let n=e.n,u=w[n-1]*w[n+1],v=w[n]**2n,g=gcd(u,v);u/=g;v/=g;let F=u**6n-30n*u**4n*v*v-24n*u*u*v**4n-v**6n,N=F<0n?-F:F;let B=u*(-(u**3n)+30n*u*v*v+2n*v**3n),A=69n*B,Bminus=(-u)*(u**3n-30n*u*v*v+2n*v**3n);if(N!==BigInt(e.N)||gcd(A,N)!==1n)throw Error("N");let m=0n,d=1n,prod=1n,M=0;for(const ps of e.primes){let p=BigInt(ps);if(N%p!==0n||N%(p*p)===0n)throw Error("valuation");prod*=p;const a=chi(A,p);if(a!==chi(Bminus,p))throw Error("reflected character");
if(n===5&&p===12281n&&!(a===1&&chi((u+v)*v,p)===-1))throw Error("reflected witness");
if(n===5&&p===2851n&&!(a===-1&&chi((u+v)*v,p)===1))throw Error("reflected witness");
if(a===1){let z=sqrt(A,p);m+=d*mod((z-m)*pow(d,p-2n,p),p);d*=p;if(chi(69n,p)===-1)M^=1;}}if(prod!==N||gcd(N,m*m-A)!==d)throw Error("gcd");console.log(JSON.stringify({n,m:m.toString(),N_equal:d.toString(),M}));}
console.log("PASS: archived complete odd-index values, reflected characters and gcd selectors");
