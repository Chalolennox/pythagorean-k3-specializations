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
// Stage 1: order exclusion and actual LCM hits.
B:=50000; Rs:=[2,3,4,5,7,8,9,11,13,16,19,25,32,50,100,200,500,1000];
Ms:=[LCMIndex(R):R in Rs]; n:=#Rs;
O:=[0:i in [1..n]]; L:=O; U:=O; FirstL:=O; FirstU:=O; Above:=O;
np:=0; nq:=0; checks:=0; ts:=Cputime();
for p in PrimesUpTo(B) do
 if p lt 5 then continue; end if;
 np:=np+1; K:=GF(p); E:=EllipticCurve([K!0,K!(-2),K!0,K!2,K!0]); P:=E![1,1,1];
 T:=Targets(E,p); if #T eq 0 then continue; end if;
 nq:=nq+1; r:=Order(P);
 for j in [1..n] do
  m:=Ms[j]; e:=(2*m mod r) eq 0; assert e eq (RO(r) le Rs[j]);
  l:=Elig(E,((m-1) mod r)*P); u:=Elig(E,((m+1) mod r)*P);
  assert not (l and u); checks:=checks+1;
  if e then O[j]:=O[j]+1; assert not l and not u; if p gt Rs[j] then Above[j]:=Above[j]+1; end if; end if;
  if l then L[j]:=L[j]+1; if FirstL[j] eq 0 then FirstL[j]:=p; end if; end if;
  if u then U[j]:=U[j]+1; if FirstU[j] eq 0 then FirstU[j]:=p; end if; end if;
 end for;
end for;
print np,nq,checks;
for j in [1..n] do printf "R=%o excluded=%o above=%o survivors=%o L=%o U=%o firstL=%o firstU=%o\n",Rs[j],O[j],Above[j],nq-O[j],L[j],U[j],FirstL[j],FirstU[j]; end for;
if B eq 50000 then assert np eq 5131 and nq eq 542;
 assert O eq [0,0,0,1,4,6,10,16,24,27,41,57,83,117,190,278,353,413];
 assert L eq [0,1,0,2,0,0,3,0,0,0,0,1,0,0,0,1,0,0];
 assert U eq [1,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0];
end if;
print "PASS",Cputime(ts);
