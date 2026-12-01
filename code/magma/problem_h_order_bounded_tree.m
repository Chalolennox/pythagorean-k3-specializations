// Order-bounded gcd sieve, no denominator factorization required.
// Common-product/remainder-tree variant; execution pending. Direct support regression through 300, classification through 500.
Z:=Integers(); Q:=Rationals();
E:=EllipticCurve([Q!0,Q!(-2),Q!0,Q!2,Q!0]); P:=E![1,1,1];
function Hnum(x)
 a:=Numerator(x); b:=Denominator(x);
 return a^6-6*a^5*b-15*a^4*b^2+100*a^3*b^3-189*a^2*b^4+162*a*b^5-54*b^6;
end function;
function Strip(n,p)
 while n mod p eq 0 do n div:=p; end while;
 return n;
end function;
function ProductTree(v)
 levels:=[v];
 while #v gt 1 do
  w:=[Integers()|];
  for i in [1..#v by 2] do
   if i lt #v then Append(~w,v[i]*v[i+1]); else Append(~w,v[i]); end if;
  end for;
  Append(~levels,w); v:=w;
 end while;
 return levels;
end function;
function Remainders(M,v)
 levels:=ProductTree(v);
 residues:=[M mod levels[#levels][1]];
 for j in [#levels-1..1 by -1] do
  residues:=[residues[(i+1) div 2] mod levels[j][i]:i in [1..#levels[j]]];
 end for;
 return residues;
end function;
procedure RunOrder(T,B)
 RR:=RealField(30); OUT:=RealField(8); start:=Cputime();
 pts:=[P];
 for i in [2..T] do Append(~pts,pts[#pts]+P); end for;
 printf "POINT TABLE READY T=%o CPU=%o\n",T,Cputime(start);
 den:=[Denominator(V[1]):V in pts];
 hn:=[Abs(Hnum(pts[i][1])):i in [1..T div 2]]; assert &and[a ne 0:a in hn];
 primes:=PrimesUpTo(B);
 lower:=RR!0; upper:=RR!0; unresolved:=0; known:=0; historical:=[]; rejected:=[];
 primitive:=[Integers()|1];
 for d in [2..T] do
  D:=den[d];
  for p in [2,3,23] do D:=Strip(D,p); end for;
  // Remove all prime powers supported at proper divisors, without factoring.
  for ell in PrimeDivisors(d) do
   old:=den[d div ell];
   repeat g:=GCD(D,old); D div:=g; until g eq 1;
  end for;
  Append(~primitive,D);
 end for;
 printf "PRIMITIVE TABLE READY CPU=%o\n",Cputime(start);
 tree:=ProductTree(hn); M:=tree[#tree][1]; delete tree;
 printf "COMMON PRODUCT READY CPU=%o\n",Cputime(start);
 // Block remainder trees limit peak memory.
 candidates:=[Integers()|];
 for lo in [1..T by 64] do
  hi:=Minimum(T,lo+63); v:=primitive[lo..hi];
  rems:=Remainders(M,v);
  for i in [1..#v] do Append(~candidates,GCD(v[i],rems[i])); end for;
  printf "REMAINDER BLOCK %o..%o CPU=%o\n",lo,hi,Cputime(start);
 end for;
 for d in [2..T] do
  D:=primitive[d]; C:=candidates[d];
  if d le 300 then
   old:=1;
   for r in [1..d div 2] do old:=LCM(old,GCD(D,hn[r])); end for;
   // Equal prime support, even if exponents differ.
   check:=C;
   repeat g:=GCD(check,old); check div:=g; until g eq 1;
   assert check eq 1; assert C mod old eq 0;
  end if;
  assert D mod C eq 0;
  R:=C; hits:=[]; lo:=RR!0;
  for p in primes do
   if R eq 1 then break; end if;
   if R mod p ne 0 then continue; end if;
   R:=Strip(R,p);
   F:=GF(p); J:=EllipticCurve([F!0,F!(-2),F!0,F!2,F!0]); A:=J![1,1,1];
   assert IsIdentity(d*A);
   assert &and[not IsIdentity((d div ell)*A):ell in PrimeDivisors(d)];
   c:=0;
   for r in [1..d div 2] do
    V:=r*A; assert not IsIdentity(V); x:=V[1];
    h:=x^6-6*x^5-15*x^4+100*x^3-189*x^2+162*x-54;
    gam:=2*(1-x)*x*(2-x);
    if h eq 0 and gam ne 0 and IsSquare(gam) then c+:=1; end if;
   end for;
   if c gt 0 then Append(~hits,<p,c>); lo+:=Log(RR!p); known+:=1; end if;
  end for;
  // Test remaining cofactor only if proven prime; otherwise bound by log R.
  if R gt 1 and IsPrime(R) then
   p:=R; F:=GF(p); J:=EllipticCurve([F!0,F!(-2),F!0,F!2,F!0]); A:=J![1,1,1];
   assert IsIdentity(d*A);
   assert &and[not IsIdentity((d div ell)*A):ell in PrimeDivisors(d)];
   c:=0;
   for r in [1..d div 2] do
    V:=r*A; x:=V[1]; h:=x^6-6*x^5-15*x^4+100*x^3-189*x^2+162*x-54;
    gam:=2*(1-x)*x*(2-x);
    if h eq 0 and gam ne 0 and IsSquare(gam) then c+:=1; end if;
   end for;
   if c gt 0 then Append(~hits,<p,c>); lo+:=Log(RR!p); known+:=1; end if;
   R:=1;
  end if;
  if d le 500 then
   assert R eq 1;
   for hit in hits do Append(~historical,<d,hit[1],hit[2]>); end for;
   if C gt 1 and #hits eq 0 then Append(~rejected,d); end if;
  end if;
  if d eq 500 then
   assert historical eq [<39,83,2>,<51,547,1>,<84,149,1>,<92,197,1>,<163,307,2>,<338,631,1>,<356,757,2>,<385,9391,1>,<388,2293,1>,<416,2549,1>,<417,9283,1>,<426,823,2>];
   assert rejected eq [136,156,202,220,227,265,288,306,313,348,383,448];
   print "EXHAUSTIVE ORDER-500 REGRESSION: PASS";
  end if;
  hi:=lo+Log(RR!R); lower+:=lo/d^2; upper+:=hi/d^2;
  if R gt 1 then unresolved+:=1; end if;
  if C gt 1 then printf "d=%o candidate_bits=%o residual_bits=%o hits=%o lower=%o upper=%o\n",d,#Intseq(C,2), (R eq 1 select 0 else #Intseq(R,2)),hits,OUT!lo,OUT!hi; end if;
  if d mod 10 eq 0 then printf "PROGRESS d=%o known=%o unresolved=%o weighted_interval=[%o,%o] CPU=%o\n",d,known,unresolved,OUT!lower,OUT!upper,Cputime(start); end if;
 end for;
 printf "ORDER SIEVE COMPLETE T=%o known=%o unresolved=%o weighted_interval=[%o,%o] CPU=%o\n",T,known,unresolved,OUT!lower,OUT!upper,Cputime(start);
end procedure;
RunOrder(1000,10000);
