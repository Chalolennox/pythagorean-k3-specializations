
/* Exact checks for a prime shared by the sextic and octic clock families.
   Run node code/verify/pr93_joint_padic_companion_phases.js. */
"use strict";
const assert=(v,msg="assertion failed")=>{if(!v)throw Error(msg)};
const mod=(a,m)=>((a%m)+m)%m;
function inv(a,m){let [b,s,t]=[m,1n,0n];a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[s,t]=[t,s-q*t]}assert(a===1n,"nonunit");return mod(s,m)}
function pow(a,n,p){let v=1n;while(n){if(n%2n)v=mod(v*a,p);a=mod(a*a,p);n/=2n}return v}
function xy(n,m){const dbl=([x,z])=>[mod((x*x-2n*z*z)**2n,m),mod(4n*x*z*(x*x-2n*x*z+2n*z*z),m)];const diff=([x,z],[y,w])=>[mod((x*y-2n*z*w)**2n,m),mod((x*w-y*z)**2n,m)];let P=[1n,0n],Q=[1n,1n];for(let c of n.toString(2)){let C=diff(P,Q);[P,Q]=c==="0"?[dbl(P),C]:[C,dbl(Q)]}return P}
function t(k,m){let [x,z]=xy(864n*k+3n,m);return mod(1n-2n*z*inv(x,m),m)}
const D=[-1n,0n,-24n,0n,-30n,0n,1n],H=[-46665n,11665n,92376n,-11640n,-54n,-11634n,-92304n,11663n,46647n];
function ev(f,t,p){let y=0n;for(let i=f.length-1;i>=0;i--)y=mod(y*t+f[i],p);return y}
const p=3779n,r=1871n;
for(let n of [p,r])for(let d=2n;d*d<=n;d++)assert(n%d!==0n,"not prime");
assert(p%4n===3n);
let [x,z]=xy(864n*r,p**3n);
assert(x%p!==0n&&z%(p*p)===0n&&z%p**3n!==0n&&xy(864n,p)[1]!==0n);
console.log("p,r,formal x:z",String(p),String(r),String(x),String(z));
for(let [name,f,a,other,expect] of [["D",D,259n,H,[2386n,1371n,2458n,987n]],["H",H,280n,D,[3490n,802n,3062n,422n]]]){
 let tt=t(a,p),der=ev(f.slice(1).map((c,i)=>c*BigInt(i+1)),tt,p),y2=mod((1n-tt)*(1n+tt*tt),p);
 assert(ev(f,tt,p)===0n&&ev(other,tt,p)!==0n&&der!==0n&&y2!==0n&&pow(y2,(p-1n)/2n,p)===1n);
 if(name==="D")assert(pow(mod(2n*tt*(1n-tt*tt),p),(p-1n)/2n,p)===1n);
 let A=ev(f,t(a,p*p),p*p)/p,B=mod(ev(f,t(a+r,p*p),p*p)-ev(f,t(a,p*p),p*p),p*p)/p,j0=mod(-A*inv(B,p),p);
 let k=a+r*j0,m=p**3n,F=ev(f,t(k,m),m);
 assert(F%(p*p)===0n);
 let s=F/(p*p),B2=mod(ev(f,t(k+r*p,m),m)-F,m)/(p*p),j1=mod(-s*inv(B2,p),p);
 assert(ev(f,t(k+r*p*j1,m),m)===0n&&[tt,der,j0,j1].every((v,i)=>v===expect[i]));
 console.log(JSON.stringify(Object.fromEntries(Object.entries({name,a,t:tt,der,y2,A,B,digit0:j0,digit1:j1,k2:k,FmodP3:F}).map(([k,v])=>[k,String(v)]))));
}
// Check the interval ordering using the earlier certified coarse rational bounds.
// All endpoints expressed in units of 1/10000000.
let M=10000000,al=350000,au=380000,bl=2956000,bu=2998000,dl=4674016,du=4674196,cl=3800000,cu=4100000;
assert(au<bl&&bu<cl&&cu<M/2);
assert(au+bu<dl&&au+bu+du<M&&2*bl>du&&2*bl+dl>M);
let el=M-2*du,eu=M-2*dl;
assert(el>0&&eu<2*al&&eu<bl-au&&eu<M-2*bu);
console.log("lag-one and lag-two interval order PASS");
// Inversion of the affine frequency formulas has diagonal coefficients
// 1/2,1/4,1/2,1/4 in the order c,b,a,delta; nonzero determinant.
console.log("frequency coordinates invertible; absolute determinant (forward map)",2*4*2*4);
