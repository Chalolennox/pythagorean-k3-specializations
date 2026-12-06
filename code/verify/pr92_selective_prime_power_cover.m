// Standalone reconstruction of successful chat algorithms; replay pending.
function Elig(E,Q)
 if Q eq E!0 then return false; end if;
 t:=1-Q[1]/Q[3]; g:=2*t*(1-t^2);
 return t^6-30*t^4-24*t^2-1 eq 0 and g ne 0 and IsSquare(g);
end function;
function Targets(E,p)
 K:=GF(p); PR<z>:=PolynomialRing(K); T:=[];
 for item in Roots(z^6-30*z^4-24*z^2-1) do
  t:=item[1]; x:=1-t; y2:=x*(1+t^2); g:=2*t*(1-t^2);
  if x ne 0 and y2 ne 0 and g ne 0 and IsSquare(x) and IsSquare(y2) and IsSquare(g) then
   yr:=Roots(z^2-y2); assert #yr eq 2;
   Append(~T,E![x,yr[1][1],1]);
  end if;
 end for;
 return T;
end function;
function Key(E,Q,p)
 if Q eq E!0 then return 0; end if;
 return 1+Integers()!(Q[1]/Q[3])+p*(Integers()!(Q[2]/Q[3]));
end function;
function Classes(E,P,r,p,T)
 A:={Integers()|}; if #T eq 0 then return A; end if;
 b:=1; while b*b lt r do b:=2*b; end while;
 B:=AssociativeArray(Integers()); Q:=E!0;
 for j in [0..b-1] do B[Key(E,Q,p)]:=j; Q:=Q+P; end for;
 for V in T do
  if r*V ne E!0 then continue; end if;
  Q:=V; step:=-(b*P);
  for i in [0..(r-1) div b] do
   z:=Key(E,Q,p);
   if IsDefined(B,z) then
    a:=(i*b+B[z]) mod r; assert a*P eq V;
    Include(~A,a); Include(~A,(-a) mod r); break;
   end if;
   Q:=Q+step;
  end for;
 end for;
 assert #A le 12;
 return A;
end function;
function FullClasses(E,P,r)
 A:={Integers()|}; Q:=E!0;
 for a in [0..r-1] do
  if Elig(E,Q) then Include(~A,a); end if; Q:=Q+P;
 end for;
 assert Q eq E!0; return A;
end function;
function LCMIndex(R)
 m:=Integers()!1; for j in [1..R] do m:=(m div GCD(m,j))*j; end for; return m;
end function;
function RO(r)
 z:=1; for f in Factorization(r div GCD(r,2)) do z:=Maximum(z,f[1]^f[2]); end for; return z;
end function;
function Forbidden(A,m,r,u)
 g:=GCD(m,r); d:=r div g; F:={Integers()|};
 for a in A do
  c:=(a-u) mod r;
  if c mod g eq 0 then
   if d eq 1 then k:=0; else k:=((c div g)*InverseMod((m div g) mod d,d)) mod d; end if;
   assert (m*k+u-a) mod r eq 0; Include(~F,k);
  end if;
 end for;
 return F;
end function;
// Stage 3: exact thresholds and selective prime-power covering.
function Clause(r,a)
 c:=(a-1) mod r; assert c ne 0;
 C:=[f[1]^(Valuation(c,f[1])+1):f in Factorization(r)|Valuation(c,f[1]) lt f[2]];
 assert #C gt 0; Sort(~C); return C;
end function;
function Covered(C,m)
 return exists{q:q in C|m mod q eq 0};
end function;
function AllCovered(Cs,m)
 return forall{C:C in Cs|Covered(C,m)};
end function;
function JoinLCM(m,q) return (m div GCD(m,q))*q; end function;
B:=50000; Audit:=2000; Rs:=[2,5,10,20,32,50,100,200,500,1000,2000,5000,10000];
Ms:=[LCMIndex(R):R in Rs]; OS:=[0:R in Rs]; SS:=OS;
np:=0; nq:=0; na:=0; equal:=0; half:=0; better:=0; maxsub:=1; maxord:=1;
Cs:=[]; Rows:=[]; Qs:={Integers()|}; OM:=Integers()!1; AllOM:=OM; ts:=Cputime();
for p in PrimesUpTo(B) do
 if p lt 5 then continue; end if;
 np:=np+1; K:=GF(p); E:=EllipticCurve([K!0,K!(-2),K!0,K!2,K!0]); P:=E![1,1,1];
 T:=Targets(E,p);
 if #T eq 0 and p gt Audit then continue; end if;
 r:=Order(P); A:=Classes(E,P,r,p,T);
 if p le Audit then assert A eq FullClasses(E,P,r); end if;
 if #T eq 0 then continue; end if;
 nq:=nq+1; o:=RO(r); AllOM:=JoinLCM(AllOM,r div GCD(r,2)); z:=1;
 for a in A do
  assert not (((a+2) mod r) in A);
  C:=Clause(r,a); z:=Maximum(z,Minimum(C)); if not (C in Cs) then Append(~Cs,C); end if;
 end for;
 assert z le o;
 for j in [1..#Rs] do
  m:=Ms[j]; g:=GCD(m,r);
  assert ((2*m mod r) eq 0) eq (Rs[j] ge o);
  assert (#Forbidden(A,m,r,1) eq 0 and #Forbidden(A,m,r,-1) eq 0) eq (Rs[j] ge z);
  if Rs[j] lt o then OS[j]:=OS[j]+1; end if;
  if Rs[j] lt z then SS[j]:=SS[j]+1; end if;
 end for;
 if #A eq 0 then continue; end if;
 na:=na+1; Append(~Rows,<p,r,z,o,A>); maxsub:=Maximum(maxsub,z); maxord:=Maximum(maxord,o);
 if z eq o then equal:=equal+1; else better:=better+1; if 2*z le o then half:=half+1; end if; end if;
 OM:=JoinLCM(OM,r div GCD(r,2));
 for f in Factorization(r) do Include(~Qs,f[1]); end for;
end for;
print np,nq,na,equal,better,half,maxsub,maxord; print OS,SS;
Mandatory:=Integers()!1;
for C in Cs do if #C eq 1 then Mandatory:=JoinLCM(Mandatory,C[1]); end if; end for;
m:=Mandatory; RR:=RealField(30); steps:=0;
repeat
 Rem:=[C:C in Cs|not Covered(C,m)]; if #Rem eq 0 then break; end if;
 Counts:=AssociativeArray(Integers());
 for C in Rem do for q in C do
 if IsDefined(Counts,q) then Counts[q]:=Counts[q]+1; else Counts[q]:=1; end if;
 end for; end for;
 best:=0; score:=RR!0;
 for q in Keys(Counts) do
  inc:=q div GCD(q,m); assert inc gt 1; v:=(RR!Counts[q])/Log(RR!inc);
  if best eq 0 or v gt score or (v eq score and q lt best) then best:=q; score:=v; end if;
 end for;
 m:=JoinLCM(m,best); steps:=steps+1;
until false;
Greedy:=m; Qseq:=Setseq(Qs); Sort(~Qseq); removed:=0;
for i in [#Qseq..1 by -1] do q:=Qseq[i];
 while m mod q eq 0 do
  if AllCovered(Cs,m div q) then m:=m div q; removed:=removed+1; else break; end if;
 end while;
end for;
Full:=LCMIndex(maxsub); m:=Minimum([m,OM,Full]); assert AllCovered(Cs,m);
assert m mod Mandatory eq 0;
for row in Rows do
 p:=row[1]; r:=row[2]; A:=row[5];
 assert #Forbidden(A,m,r,-1) eq 0 and #Forbidden(A,m,r,1) eq 0;
 K:=GF(p); E:=EllipticCurve([K!0,K!(-2),K!0,K!2,K!0]); P:=E![1,1,1];
 assert not Elig(E,((m-1) mod r)*P) and not Elig(E,((m+1) mod r)*P);
end for;
print "clauses",#Cs,"singletons",#[C:C in Cs|#C eq 1];
print "digits full/allreflection/reflection/mandatory/greedy/optimized",#Sprint(Full),#Sprint(AllOM),#Sprint(OM),#Sprint(Mandatory),#Sprint(Greedy),#Sprint(m);
print "steps",steps,"removed",removed,"index",m;
if B eq 50000 then assert np eq 5131 and nq eq 542 and na eq 344;
 assert equal eq 90 and better eq 254 and half eq 239 and #Cs eq 491;
 assert #Sprint(m) eq 298 and #Sprint(Mandatory) eq 287;
end if;
print "FINITE EXCLUSION PASS",Cputime(ts);
