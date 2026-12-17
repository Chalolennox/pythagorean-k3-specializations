// Exact replay of the abstract support-only interpolation, not actual EDS coefficients.
// Run with node. The proof for arbitrary infinite targets is in the associated note.
const on=n=>n%510===163||n%510===463;
const target=n=>n%510===163?1:0;
const b=new Set();
const calc=n=>{
  let v=0;
  for(const r of b)v^=Number((n-1)%r===0)^Number(n%r===0)^Number((n+1)%r===0);
  return v;
};
let total=0,matches=0;
for(let n=2;n<=100000;n++){
  if(!on(n))continue;
  total++;
  if(calc(n)!==target(n)){
    const r=n+1;
    if(r%17===0||r%30!==14||r%2!==0)throw Error("support");
    b.add(r);
  }
  if(calc(n)!==target(n))throw Error("mismatch");
  matches++;
}
let all=0;
for(let n=2;n<=100000;n++)if(on(n)){
  if(calc(n)!==target(n))throw Error("later change");
  all++;
}
if(total!==392||matches!==392||all!==392||b.size!==199)throw Error("unexpected result");
const numerator=(1000000000n-11821169n)*547n-1000000000n;
const denominator=1000000000n*547n*510n;
if(numerator*10000000000n<=19340209n*denominator)throw Error("bound");
console.log({total,matches,all,nonzero:b.size,first:[...b].slice(0,12)});
console.log("delta lower bound > 0.0019340209; PASS");
