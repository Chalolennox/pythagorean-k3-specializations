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
// Stage 2: arbitrary-gap correspondence and exact multiplier classes.
function GapPoly(u,X,Z)
 return (X-u)^2*Z^2+(-2*u^2*X-2*u*X^2+8*u*X-4*u-4*X)*Z+u^2*X^2-4*u*X+4;
end function;
B:=50000; Audit:=2000; Direct:=50000; SearchR:=1000; SearchGap:=2; SearchK:=200;
Rs:=[2,3,4,5,7,8,9,11,13,16,19,25,32,50,100,200,500,1000];
Hs:=[1,2,3,4,6,10,20]; Ms:=[LCMIndex(R):R in Rs]; n:=#Rs; s:=n*#Hs;
X:=[0:j in [1..s]]; O:=X; L:=X; U:=X; Both:=X; Common:=X; Zero:=X;
C:=[0:j in [1..#Hs]]; CC:=C; Period:=C; Possible:=C;
Hits:=[0:k in [1..SearchK]]; np:=0; nq:=0; na:=0; nc:=0; auditcount:=0; directcount:=0; ts:=Cputime();
for p in PrimesUpTo(B) do
 if p lt 5 then continue; end if;
 np:=np+1; K:=GF(p); E:=EllipticCurve([K!0,K!(-2),K!0,K!2,K!0]); P:=E![1,1,1];
 T:=Targets(E,p);
 if #T eq 0 and p gt Audit then continue; end if;
 r:=Order(P); A:=Classes(E,P,r,p,T);
 if p le Audit then assert A eq FullClasses(E,P,r); auditcount:=auditcount+1; end if;
 if #T eq 0 then continue; end if;
 nq:=nq+1; nc:=nc+#A; if #A gt 0 then na:=na+1; end if;
 for i in [1..#Hs] do
  h:=Hs[i]; lo:=-(h div 2); hi:=h+lo;
  Coll:={a:a in A|((a+h) mod r) in A};
  if #Coll gt 0 then C[i]:=C[i]+1; CC[i]:=CC[i]+#Coll; end if;
  if h in [1,2,3] then assert #Coll eq 0; end if;
  if h mod r eq 0 then Period[i]:=Period[i]+1;
  else
   Q:=h*P; u:=Q[1]/Q[3]; possible:=false;
   for V in T do for W in T do
    if GapPoly(u,V[1]/V[3],W[1]/W[3]) eq 0 then possible:=true; end if;
   end for; end for;
   if possible then Possible[i]:=Possible[i]+1; else assert #Coll eq 0; end if;
   for a in Coll do V:=a*P; W:=((a+h) mod r)*P; assert GapPoly(u,V[1]/V[3],W[1]/W[3]) eq 0; end for;
  end if;
  for j in [1..n] do
   idx:=(i-1)*n+j; m:=Ms[j]; d:=r div GCD(m,r);
   FL:=Forbidden(A,m,r,lo); FR:=Forbidden(A,m,r,hi); F:=FL join FR; FC:=FL meet FR;
   if #F eq 0 then X[idx]:=X[idx]+1; end if;
   if #FC gt 0 then Common[idx]:=Common[idx]+1; assert #Coll gt 0; end if;
   if h mod 2 eq 0 and d le 2 and #Coll eq 0 then assert #F eq 0; O[idx]:=O[idx]+1; end if;
   l:=(1 mod d) in FL; uhit:=(1 mod d) in FR;
   if p le Direct then assert l eq Elig(E,((m+lo) mod r)*P); assert uhit eq Elig(E,((m+hi) mod r)*P); directcount:=directcount+2; end if;
   if l then L[idx]:=L[idx]+1; end if; if uhit then U[idx]:=U[idx]+1; end if;
   if l and uhit then Both[idx]:=Both[idx]+1; end if;
   if 0 in F then Zero[idx]:=Zero[idx]+1; end if;
   if Rs[j] eq SearchR and h eq SearchGap then
    for c in F do k:=c; if k eq 0 then k:=d; end if;
     while k le SearchK do Hits[k]:=Hits[k]+1; k:=k+d; end while;
    end for;
   end if;
  end for;
 end for;
end for;
print np,nq,na,nc,auditcount,directcount;
for i in [1..#Hs] do
 printf "gap=%o periodic=%o correspondence_possible=%o collision_primes=%o classes=%o\n",Hs[i],Period[i],Possible[i],C[i],CC[i];
 for j in [1..n] do idx:=(i-1)*n+j;
 printf "R=%o excluded=%o survivors=%o reflection=%o L=%o U=%o both=%o common=%o zero=%o\n",Rs[j],X[idx],nq-X[idx],O[idx],L[idx],U[idx],Both[idx],Common[idx],Zero[idx];
 end for;
end for;
Good:=[k:k in [1..SearchK]|Hits[k] eq 0]; Bad:=[k:k in [1..SearchK]|Hits[k] ne 0]; print #Good,#Bad,Bad;
if B eq 50000 then assert np eq 5131 and nq eq 542 and na eq 344 and nc eq 790;
 assert C eq [0,0,0,3,1,1,1] and CC eq [0,0,0,4,1,1,1];
 assert X[2*n] eq 485 and O[2*n] eq 413 and #Good eq 194;
end if;
print "PASS",Cputime(ts);
