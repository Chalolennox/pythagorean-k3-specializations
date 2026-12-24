
/* Replays local transcendental-phase inputs on the translated cylinder.
   Run node code/verify/pr93_padic_mechanical_phases.js.
   The transcendence deduction uses Fuchs--Pham, not numerical digits. */
"use strict";
const assert=(condition,message="assertion failed")=>{if(!condition)throw Error(message)};
const mod=(a,m)=>((a%m)+m)%m;
function inv(a,m){let [b,s,t]=[m,1n,0n];a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[s,t]=[t,s-q*t]}assert(a===1n,"nonunit");return mod(s,m)}
function xy(n,m){
 const dbl=([x,z])=>[mod((x*x-2n*z*z)**2n,m),mod(4n*x*z*(x*x-2n*x*z+2n*z*z),m)];
 const diff=([x,z],[y,w])=>[mod((x*y-2n*z*w)**2n,m),mod((x*w-y*z)**2n,m)];
 let P=[1n,0n],Q=[1n,1n];
 for(let c of n.toString(2)){let C=diff(P,Q);[P,Q]=c==="0"?[dbl(P),C]:[C,dbl(Q)]}
 return P
}
function t(k,m){let [x,z]=xy(864n*k+3n,m);return mod(1n-2n*z*inv(x,m),m)}
function polynomial(t,m){return mod(t**6n-30n*t**4n-24n*t*t-1n,m)}
function D(k,m){return polynomial(t(k,m),m)}
function pow(a,n,p){let v=1n;while(n){if(n%2n)v=mod(v*a,p);a=mod(a*a,p);n/=2n}return v}
function add(A,B,p){
 if(A===null)return B;if(B===null)return A;
 const [x,y]=A,[z,w]=B;
 if(x===z && mod(y+w,p)===0n)return null;
 const ell=mod(x===z?(3n*x*x-4n*x+2n)*inv(2n*y,p):(w-y)*inv(z-x,p),p);
 const X=mod(ell*ell+2n-x-z,p);return [X,mod(ell*(x-X)-y,p)]
}
function order(A,p){let Q=null;for(let k=1;k<=2*Number(p)+2;k++){Q=add(Q,A,p);if(Q===null)return k}throw Error("order bound")}
function pointCount(p){let n=1;for(let x=0n;x<p;x++)for(let y=0n;y<p;y++)if(mod(y*y-x*(x*x-2n*x+2n),p)===0n)n++;return n}
for(const [p,expected] of [[5n,8],[7n,12]]){
 const n=pointCount(p),a=Number(p)+1-n;assert(n===expected);
 console.log("ordinary reduction",Number(p),n,a,a*a-4*Number(p));
}
for(const [p,tt,x,y,n] of [[7n,3n,5n,1n,12],[47n,9n,39n,7n,56]]){
 assert(polynomial(tt,p)===0n && x===mod(1n-tt,p));
 assert(mod(y*y-x*(x*x-2n*x+2n),p)===0n);
 assert(mod(6n*tt**5n-120n*tt**3n-48n*tt,p)!==0n && y!==0n);
 assert(order(add([x,y],[0n,0n],p),p)===n);
 console.log("zero-point minus torsion reduction order",Number(p),n);
}
for(const [p,a,r,expected,elig] of [[23n,1n,5n,[19,2,19,0,16,19],false],[83n,11n,13n,[4,11,77,45,12,25],true]]){
 const [u,z]=xy(864n,p);assert(z!==0n);
 const [U,Z]=xy(864n*r,p**3n);
 assert(U%p!==0n&&Z%(p*p)===0n&&Z%(p**3n)!==0n);
 const tt=t(a,p);assert(tt===18n && D(a,p)===0n);
 assert(mod(6n*tt**5n-120n*tt**3n-48n*tt,p)!==0n);
 assert(mod((1n-tt)*(tt*tt+1n),p)!==0n);
 assert((pow(mod(2n*tt*(1n-tt*tt),p),(p-1n)/2n,p)===1n)===elig);
 let j=0n,power=1n,digits=[],residues=[];
 for(let d=1;d<=6;d++){
  let m=power*p*p,found=[];
  for(let i=0n;i<p;i++){let cand=j+i*power;if(D(a+r*cand,m)===0n)found.push(i)}
  assert(found.length===1,"lift count");
  j+=found[0]*power;digits.push(Number(found[0]));residues.push(j.toString());power*=p;
 }
 assert(digits.join(",")===expected.join(","));
 console.log(JSON.stringify({p:Number(p),class:Number(a),period:Number(r),digits,residues,eligible:elig}));
}
