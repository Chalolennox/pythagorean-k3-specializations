
const limit=1000000, sieve=new Uint8Array(limit+1);for(let i=2;i*i<=limit;i++)if(!sieve[i])for(let j=i*i;j<=limit;j+=i)sieve[j]=1;
const out=[[],[],[]], cuts=[1000,10000,100000,1000000];
for(let p=5;p<=limit;p++)if(!sieve[p]){
 const mod=x=>((x%p)+p)%p,sq=x=>mod(x*x),scale=(x,y)=>mod(x*y);
 function inv(x){let a=mod(x),b=p,u=1,v=0;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}if(a!==1)throw Error("inv");return mod(u)}
 function pow(a,n){let q=1;while(n){if(n%2)q=scale(q,a);a=sq(a);n=Math.floor(n/2)}return q}
 const dbl=([x,z])=>[sq(mod(sq(x)-2*sq(z))),scale(mod(4*scale(x,z)),mod(sq(x)-2*scale(x,z)+2*sq(z)))];
 const diff=([x,z],[y,w])=>[sq(mod(scale(x,y)-2*scale(z,w))),sq(mod(scale(x,w)-scale(y,z)))];
 function xy(n){let A=[1,0],B=[1,1];for(let c of n.toString(2)){let C=diff(A,B);[A,B]=c==="0"?[dbl(A),C]:[C,dbl(B)]}return A}
 for(let i=0;i<3;i++){
  let k=326+i,n=864*k+3,[x,z]=xy(n);if(x===0&&z===0)throw Error("zero Kummer pair "+p+" "+k);
  if(!x)continue;
  // After torsion translation: t=1-2/x(nP)=(x-2z)/x.
  let t=mod(1-2*scale(z,inv(x))),s=sq(t),D=mod(scale(mod(scale(mod(s-30),s)-24),s)-1);
  if(D===0&&pow(mod(2*scale(t,mod(1-s))),(p-1)/2)===1)out[i].push(p);
 }
}
for(const X of cuts)console.log(X,out.map(a=>a.filter(p=>p<=X)));
if(JSON.stringify(out)!==JSON.stringify([[83],[],[397]]))throw Error("unexpected eligible support");
// Certified theta bounds from translated_middle_norm_slip_density.md,
// and endpoint bounds from translated_companion_correction_gap_rank_and_deleted_prime.md.
const L=2956798629667n,U=2956798837466n,S=10000000000000n;
for(let i=0;i<3;i++){
 const k=326+i,n=BigInt(864*k+3),lo=n*L,hi=n*U,q=lo/S;
 if(hi/S!==q)throw Error("phase wrap");
 const xlo=lo-q*S,xhi=hi-q*S;
 // g_F=-1 and g_H=-1 throughout either certified interior arc.
 const inArc=(xlo>380000000000n&&xhi<2956000000000n)||
             (xlo>7044000000000n&&xhi<9620000000000n);
 if(!inArc)throw Error("outside certified octic interior");
 const W=out[i].length%2?1:-1,C_O=-W,C_V=C_O;
 if(C_O!==(-1)**(i+1)||C_V!==C_O)throw Error("gap mismatch");
 console.log(k,n.toString(),Number(xlo)/Number(S),Number(xhi)/Number(S),W,C_O,C_V);
}
console.log("PASS at cutoff 1000000; not full signs");
