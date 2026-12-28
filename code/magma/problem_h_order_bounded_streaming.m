// Problem H: streaming exact order sieve. Owner execution pending.
Z:=Integers(); Q:=Rationals(); RR:=RealField(30);
LOW_ORDER:=1001; HIGH_ORDER:=1250;
SEXTIC_BLOCK:=64; TRIAL_BOUND:=10000; EXTRA_BOUND:=500000;
RESIDUAL_BITS:=40;
start:=Cputime();
assert LOW_ORDER ge 2 and HIGH_ORDER ge LOW_ORDER;
E:=EllipticCurve([Q!0,Q!(-2),Q!0,Q!2,Q!0]); P:=E![1,1,1];
assert Discriminant(E) eq -256;
function Strip(n,p)
 assert n gt 0;
 while n mod p eq 0 do n div:=p; end while;
 return n;
end function;
function StripBad(n)
 for p in [2,3,23] do n:=Strip(n,p); end for;
 return n;
end function;
function RemoveSupport(n,m)
 repeat g:=GCD(n,m); n div:=g; until g eq 1;
 return n;
end function;
function Hnum(a,b)
 b2:=b^2; b3:=b2*b; b4:=b3*b; b5:=b4*b; b6:=b5*b;
 return (((((a-6*b)*a-15*b2)*a+100*b3)*a-189*b4)*a+162*b5)*a-54*b6;
end function;
function NextLevel(v)
 w:=[Integers()|];
 for i in [1..#v by 2] do
  if i lt #v then Append(~w,v[i]*v[i+1]);
  else Append(~w,v[i]); end if;
 end for;
 return w;
end function;
function BalancedProduct(v)
 while #v gt 1 do v:=NextLevel(v); end while;
 return v[1];
end function;
function ProductTree(v)
 levels:=[v];
 while #v gt 1 do v:=NextLevel(v); Append(~levels,v); end while;
 return levels;
end function;
function Remainders(M,levels)
 res:=[M mod levels[#levels][1]];
 if #levels gt 1 then
  for j in [#levels-1..1 by -1] do
   res:=[res[(i+1) div 2] mod levels[j][i]:i in [1..#levels[j]]];
  end for;
 end if;
 return res;
end function;
vtest:=[Z!1,6,15,17,23,29,35];
assert Remainders(123456789,ProductTree(vtest)) eq [123456789 mod v:v in vtest];
print "TREE REGRESSION: PASS";
print "STREAMING ORDER SIEVE",LOW_ORDER,HIGH_ORDER;
W:=[Z!0,Z!1,Z!2,Z!3,Z!(-20)];
for n in [5..HIGH_ORDER+1] do
 if IsOdd(n) then
  m:=(n-1) div 2;
  w:=W[m+3]*W[m+1]^3-W[m]*W[m+2]^3;
 else
  m:=n div 2;
  u:=W[m+1]*(W[m+3]*W[m]^2-W[m-1]*W[m+2]^2);
  assert u mod 2 eq 0;
  w:=u div 2;
 end if;
 assert w ne 0;
 Append(~W,w);
 if n mod 200 eq 0 then printf "RECURRENCE %o CPU=%o\n",n,Cputime(start); end if;
end for;
V:=P;
for n in [1..Minimum(100,HIGH_ORDER)] do
 b:=W[n+1]^2; a:=b-W[n]*W[n+2];
 assert a*Denominator(V[1]) eq b*Numerator(V[1]);
 u:=StripBad(Abs(W[n+1])); v:=StripBad(Denominator(V[1]));
 assert RemoveSupport(u,v) eq 1 and RemoveSupport(v,u) eq 1;
 V:=V+P;
end for;
print "COORDINATE AND SUPPORT REGRESSION: PASS";
den:=[StripBad(Abs(W[n+1])):n in [1..HIGH_ORDER]];
D:=[Z|];
for d in [LOW_ORDER..HIGH_ORDER] do
 v:=den[d];
 for ell in PrimeDivisors(d) do v:=RemoveSupport(v,den[d div ell]); end for;
 Append(~D,v);
end for;
delete den;
printf "PRIMITIVE TABLE COMPLETE CPU=%o\n",Cputime(start);
tree:=ProductTree(D);
remaining:=D;
C:=[Z!1:i in [1..#D]];
printf "DENOMINATOR TREE COMPLETE CPU=%o\n",Cputime(start);
// Stream one sextic block at a time. Tree moduli remain fixed;
// all remaining denominators divide the original leaves.
for lo in [1..HIGH_ORDER div 2 by SEXTIC_BLOCK] do
 hi:=Minimum(HIGH_ORDER div 2,lo+SEXTIC_BLOCK-1);
 values:=[Z|];
 for n in [lo..hi] do
  b:=W[n+1]^2; a:=b-W[n]*W[n+2];
  h:=Abs(Hnum(a,b)); assert h ne 0;
  Append(~values,h);
 end for;
 M:=BalancedProduct(values); delete values;
 rems:=Remainders(M,tree);
 assert rems[1] eq M mod D[1];
 assert rems[#D] eq M mod D[#D];
 newhits:=0;
 for i in [1..#D] do
  if remaining[i] eq 1 then continue; end if;
  g:=GCD(remaining[i],rems[i]);
  if g gt 1 then
   C[i]:=C[i]*g;
   remaining[i]:=RemoveSupport(remaining[i],g);
   newhits+:=1;
   printf "SUPPORT d=%o rblock=%o..%o gcd_bits=%o\n",LOW_ORDER+i-1,lo,hi,#Intseq(g,2);
  end if;
 end for;
 delete M; delete rems;
 printf "STREAM BLOCK %o..%o new=%o CPU=%o\n",lo,hi,newhits,Cputime(start);
end for;
for i in [1..#D] do
 assert D[i] mod C[i] eq 0;
 assert GCD(C[i],remaining[i]) eq 1;
 assert RemoveSupport(D[i],C[i]) eq remaining[i];
end for;
delete W; delete tree; delete D; delete remaining;
printf "STREAMING SUPPORT COMPLETE CPU=%o\n",Cputime(start);
function CheckPrime(d,p)
 assert IsPrime(p) and p ge 5 and p ne 23;
 F:=GF(p); J:=EllipticCurve([F!0,F!(-2),F!0,F!2,F!0]); A:=J![1,1,1];
 assert IsIdentity(d*A);
 for ell in PrimeDivisors(d) do assert not IsIdentity((d div ell)*A); end for;
 V:=J![0,1,0]; pos:=[];
 for r in [1..d div 2] do
  V:=V+A; assert not IsIdentity(V); x:=V[1];
  h:=Hnum(x,F!1); gam:=2*(1-x)*x*(2-x);
  if h eq 0 and gam ne 0 and IsSquare(gam) then Append(~pos,<r,Z!x>); end if;
 end for;
 return #pos,pos;
end function;
primes:=PrimesUpTo(TRIAL_BOUND);
extra:=[p:p in PrimesUpTo(EXTRA_BOUND)|p gt TRIAL_BOUND];
wl:=RR!0; wu:=RR!0; ul:=RR!0; uu:=RR!0;
hits:=[]; residuals:=[];
for i in [1..#C] do
 d:=LOW_ORDER+i-1; R:=C[i]; factors:=[Z|];
 if R eq 1 then continue; end if;
 for p in primes do
  if R eq 1 or p^2 gt R then break; end if;
  if R mod p eq 0 then Append(~factors,p); R:=Strip(R,p); end if;
 end for;
 if R gt 1 and not IsPrime(R) and #Intseq(R,2) le RESIDUAL_BITS then
  for p in extra do
   if R eq 1 or p^2 gt R then break; end if;
   if R mod p eq 0 then Append(~factors,p); R:=Strip(R,p); end if;
  end for;
 end if;
 if R gt 1 and IsPrime(R) then Append(~factors,R); R:=1; end if;
 for p in factors do
  c,pos:=CheckPrime(d,p);
  if c gt 0 then
   Append(~hits,<d,p,c>);
   w:=Log(RR!p)/d^2; wl+:=w; wu+:=w;
   u:=RR!1/d^2; ul+:=u; uu+:=u;
   printf "ACTIVE d=%o p=%o c=%o positions=%o\n",d,p,c,pos;
  else printf "REJECTED d=%o p=%o\n",d,p; end if;
 end for;
 if R gt 1 then
  Append(~residuals,<d,R>);
  wu+:=Log(RR!R)/d^2;
  uu+:=Log(RR!R)/(Log(RR!(TRIAL_BOUND+1))*d^2);
  printf "UNRESOLVED d=%o bits=%o R=%o\n",d,#Intseq(R,2),R;
 end if;
end for;
expected:=[<39,83>,<51,547>,<84,149>,<92,197>,<163,307>,<338,631>,<356,757>,<385,9391>,<388,2293>,<416,2549>,<417,9283>,<426,823>,<510,20353>,<528,47309>,<547,4463>,<566,4639>,<572,11519>,<595,2393>,<606,1223>,<611,1187>,<616,1229>,<654,1319>,<750,1511>,<761,1483>,<847,1619>,<854,10223>,<878,3407>,<899,1747>,<938,1879>];
if LOW_ORDER le 1000 then
 assert {<h[1],h[2]>:h in hits|h[1] le 1000} eq {h:h in expected|h[1] ge LOW_ORDER and h[1] le HIGH_ORDER};
 for h in residuals do assert h[1] gt 1000; end for;
 print "HISTORICAL REGRESSION: PASS";
end if;
print "================================================";
print "ORDER INTERVAL",LOW_ORDER,HIGH_ORDER;
print "ACTIVE",#hits,hits;
print "UNRESOLVED",#residuals,residuals;
print "WEIGHTED INTERVAL",wl,wu;
print "UNWEIGHTED INTERVAL",ul,uu;
if #hits gt 0 then
 print "MIN d^2/p",Minimum([(RR!h[1])^2/h[2]:h in hits]);
end if;
if #residuals eq 0 then print "EXHAUSTIVE ORDER INTERVAL: PASS";
else print "PARTIAL: RESIDUALS REMAIN"; end if;
print "TOTAL CPU",Cputime(start);
