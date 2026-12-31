"use strict";
// Node.js; exact certificate for the phase box, return gaps, and lag-frequency rank.
const assert=(x,m="assertion failed")=>{if(!x)throw Error(m)};
function isqrt(n){assert(n>=0n);if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
const Q=100000000n,K=1000000000000n,N=10000n;
const ceil=(a,b)=>(a+b-1n)/b;
function integral(kind,L){ // integrate to L/Q; returned bounds in units of 1/K
 assert(L>=0n&&L<=Q);
 const den=N*Q,d2=den*den,d4=d2*d2;let sum=0n;
 for(let i=0n;i<=N;i++){let x=i*L,x2=x*x,x4=x2*x2;
   let p=kind===0?x4-2n*x2*d2+2n*d4:d4-2n*x2*d2+2n*x4;
   let y=isqrt(4n*d4*K*K/p);sum+=(i===0n||i===N?1n:2n)*y}
 // second derivative bounds 32,200, as in translated_middle_norm_slip_density.md.
 let err=ceil(BigInt(kind===0?32:200)*K,12n*N*N);
 return [sum*L/(2n*N*Q)-err,ceil((sum+2n*N)*L,2n*N*Q)+err];
}
function evalHom(f,x){let acc=0n;for(let i=0;i<f.length;i++)acc+=f[i]*x**BigInt(i)*Q**BigInt(f.length-1-i);return acc}
const D=[-1n,0n,-24n,0n,-30n,0n,1n],H=[-46665n,11665n,92376n,-11640n,-54n,-11634n,-92304n,11663n,46647n];
const roots=[[-104193212n,-104193211n],[95864694n,95864695n],[-554804139n,-554804138n]];
for(let i=0;i<roots.length;i++)assert(evalHom(i===2?D:H,roots[i][0])*evalHom(i===2?D:H,roots[i][1])<0n,"root bracket");
const I=integral(0,Q),J=integral(1,Q),M=[I[0]+J[0],I[1]+J[1]];
const phasebox=[[1,1],[358600,358900],[2982200,2982500],[3980500,3980800],[4674016,4674196]],S=10000000;
phasebox[0]=[S,S];
// a from the beta integral, b and c from the inverse-square-root tail.
function phaseBounds(root,tail){let zlo=Q-root[1],zhi=Q-root[0];
 let L=tail?isqrt(Q**3n/zhi):isqrt(Q*zlo),U=tail?isqrt(Q**3n/zlo)+1n:isqrt(Q*zhi)+1n;
 let lo=integral(tail?1:0,L)[0],hi=integral(tail?1:0,U)[1];
 return tail?[[M[0]-hi,2n*M[0]],[M[1]-lo,2n*M[1]]]:[[lo,2n*M[1]],[hi,2n*M[0]]];
}
let phases=[phaseBounds(roots[1],false),phaseBounds(roots[0],true),phaseBounds(roots[2],true)];
// theta=J/(2(I+J)); delta=864 theta-255.
phases.push([[864n*J[0]-510n*(I[1]+J[0]),2n*(I[1]+J[0])],[864n*J[1]-510n*(I[0]+J[1]),2n*(I[0]+J[1])]]);
for(let i=0;i<4;i++){const [[l,ld],[u,ud]]=phases[i], [L,U]=phasebox[i+1];assert(l*BigInt(S)>BigInt(L)*ld&&u*BigInt(S)<BigInt(U)*ud,"phase box");console.log("phase",i+1,Number(l)/Number(ld),Number(u)/Number(ud))}
// Affine coordinates in [1,a,b,c,delta]; arithmetic below is exact integer arithmetic.
let E=i=>Array.from({length:5},(_,j)=>i===j?1:0),ZERO=E(-1),ONE=E(0),add=(a,b)=>a.map((v,i)=>v+b[i]),mul=(n,a)=>a.map(v=>n*v),sub=(a,b)=>add(a,mul(-1,b)),mid=a=>a.reduce((s,v,i)=>s+v*(phasebox[i][0]+phasebox[i][1]),0);
let lower=a=>a.reduce((s,v,i)=>s+v*phasebox[i][v>=0?0:1],0),upper=a=>-lower(mul(-1,a));
let D0=[E(1),E(2),E(3),sub(ONE,E(3)),sub(ONE,E(2)),sub(ONE,E(1))];
function mod(a){let b=sub(a,mul(Math.floor(mid(a)/(2*S)),ONE));assert(lower(b)>0&&upper(b)<S,"mod wrap");return b}
function cells(lags){
 let cuts=[ZERO,ONE,...lags.flatMap(j=>D0.map(v=>mod(sub(v,mul(j,E(4))))))];
 cuts=Array.from(new Map(cuts.map(v=>[v.join(","),v])).values()).sort((a,b)=>mid(a)-mid(b));
 return cuts.slice(0,-1).map((v,i)=>{let u=cuts[i+1],len=sub(u,v);assert(lower(len)>0,"cell ordering");return {len,x:mid(u)+mid(v)}});
}
function isneg(x,j){ // x in units of 1/(4S), evaluated at the center of the certified box
 let v=(x+2*j*mid(E(4)))%(4*S);if(v<0)v+=4*S;
 let [a,b,c]=[1,2,3].map(i=>2*mid(E(i)));
 return v<a||v>4*S-a||(v>b&&v<c)||(v>4*S-c&&v<4*S-b);
}
let mass={};
for(let {len,x} of cells([0,1,2,3,4,5]))if(isneg(x,0)){
 let j=1;while(j<=5&&!isneg(x,j))j++;assert(j<=5,"return later than 5");
 mass[j]=add(mass[j]||ZERO,len);
}
assert(JSON.stringify(Object.keys(mass))===JSON.stringify(["2","3","5"]));
assert(Object.values(mass).every(v=>lower(v)>0));
assert(JSON.stringify(Object.values(mass))===JSON.stringify([[-3,2,-2,2,6],[4,2,-2,2,-9],[-1,-2,2,-2,3]]));
console.log("return masses",mass);
function pair(j){let v=ZERO;for(let {len,x} of cells([0,j]))if(isneg(x,0)&&isneg(x,j))v=add(v,len);return v}
const matrix=[ONE,...[0,2,10,13].map(pair)];
assert(JSON.stringify(matrix)===JSON.stringify([[1,0,0,0,0],[0,2,-2,2,0],[-3,2,-2,2,6],[6,2,-4,0,-10],[12,0,-2,2,-26]]));
function det(a){return a.length===1?a[0][0]:a[0].reduce((s,x,j)=>s+(-1)**j*x*det(a.slice(1).map(v=>v.filter((_,i)=>i!==j))),0)}
assert(det(matrix)===-96);
console.log("pair-frequency matrix",matrix,"determinant",det(matrix));
for(let j of [1,4,6,9,11,14,16,19]){try{let m=pair(j);if(m.every(v=>v===0))console.log("forbidden negative pair lag",j)}catch(e){console.log("optional lag",j,"not certified",String(e))}}

D0=[E(3),sub(ONE,E(3))];
function negOriginal(x,j){
 let v=(x+2*j*mid(E(4)))%(4*S);if(v<0)v+=4*S;let c=2*mid(E(3));
 return v>c&&v<4*S-c;
}
let originalMass={};
for(let {len,x} of cells(Array.from({length:14},(_,i)=>i)))if(negOriginal(x,0)){
 let j=1;while(j<=13&&!negOriginal(x,j))j++;assert(j<=13,"long sextic return");
 originalMass[j]=add(originalMass[j]||ZERO,len);
}
assert(JSON.stringify(Object.keys(originalMass))===JSON.stringify(["2","11","13"]));
assert(Object.values(originalMass).every(v=>lower(v)>0));
console.log("original correction negative-return masses",originalMass);

D0=[E(1),E(2),E(3),sub(ONE,E(3)),sub(ONE,E(2)),sub(ONE,E(1))];
function Hneg(x,j){let z=(x+2*j*mid(E(4)))%(4*S);if(z<0)z+=4*S;let a=2*mid(E(1)),b=2*mid(E(2));return z>a&&z<b||z>4*S-b&&z<4*S-a}
function Oneg(x,j){let z=(x+2*j*mid(E(4)))%(4*S);if(z<0)z+=4*S;let c=2*mid(E(3));return z>c&&z<4*S-c}
let table={};
for(let {len,x} of cells([0,1,2])){
 let o=Oneg(x,0)&&!Oneg(x,1)&&Oneg(x,2),v=isneg(x,0)&&!isneg(x,1)&&isneg(x,2);assert(!(o&&v));let label=o?"O":v?"V":"N";
 let h=[0,1,2].map(j=>Hneg(x,j)?1:0).join("");if(!table[h])table[h]={O:ZERO,V:ZERO,N:ZERO};table[h][label]=add(table[h][label],len);
}
let expected={"100":{"O":[0,0,0,0,0],"V":[0,0,0,0,0],"N":[1,0,0,0,-2]},"101":{"O":[0,0,0,0,0],"V":[0,0,0,0,0],"N":[0,-2,-2,0,2]},"110":{"O":[0,0,0,0,0],"V":[0,0,0,0,0],"N":[1,0,0,0,-2]},"111":{"O":[0,0,0,0,0],"V":[0,0,0,0,0],"N":[-2,0,4,0,2]},"001":{"O":[0,0,0,0,0],"V":[0,0,0,0,0],"N":[1,0,0,0,-2]},"000":{"O":[0,2,0,0,0],"V":[-1,2,0,0,2],"N":[0,0,0,0,0]},"011":{"O":[0,0,0,0,0],"V":[0,0,0,0,0],"N":[1,0,0,0,-2]},"010":{"O":[0,-2,0,-2,2],"V":[-2,0,-2,2,4],"N":[2,0,0,0,-4]}};
for(const w of Object.keys(expected))assert(JSON.stringify(table[w])===JSON.stringify(expected[w]),"gap allocation coefficients");
console.log("allocation and octic block",table);
