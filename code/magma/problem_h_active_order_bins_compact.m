// Standalone order-bin diagnostic. Unexecuted reconstruction using historical PH support code.
function Key(Q,p)
 if IsIdentity(Q) then return 0; end if;
 return 1+Integers()!Q[1]+p*(Integers()!Q[2]);
end function;
function Baby(P,p,m)
 B:=AssociativeArray(Integers()); Q:=0*P;
 for k in [0..m-1] do B[Key(Q,p)]:=k; Q:=Q+P; end for;
 return B;
end function;
function DLog(U,P,p,d,m,B,G)
 if not IsIdentity(d*U) then return false,0; end if;
 V:=U;
 for k in [0..d div m] do
  key:=Key(V,p);
  if IsDefined(B,key) then
   n:=k*m+B[key];
   if n lt d and n*P eq U then return true,n; end if;
  end if;
  V:=V-G;
 end for;
 return false,0;
end function;
function BSGS(P,pts,p,d)
 A:={Integers()|}; m:=Isqrt(d)+1; B:=Baby(P,p,m); G:=m*P;
 for U in pts do
  ok,n:=DLog(U,P,p,d,m,B,G);
  if ok then Include(~A,n); Include(~A,(-n) mod d); end if;
 end for;
 return A;
end function;
function PH(P,pts,p,d)
 A:={Integers()|};
 if d eq 1 then
  if 0*P in pts then Include(~A,0); end if;
  return A;
 end if;
 active:=[i:i in [1..#pts]|IsIdentity(d*pts[i])];
 residues:=[[Integers()|]:i in [1..#pts]]; mods:=[Integers()|];
 for fac in Factorization(d) do
  if #active eq 0 then return A; end if;
  ell:=fac[1]; e:=fac[2]; Append(~mods,ell^e);
  H:=(d div ell)*P; assert not IsIdentity(H); assert IsIdentity(ell*H);
  m:=Isqrt(ell)+1; B:=Baby(H,p,m); G:=m*H; next:=[Integers()|];
  for i in active do
   U:=pts[i]; V:=U; n:=0; power:=1; good:=true;
   for j in [1..e] do
    ok,digit:=DLog((d div (power*ell))*V,H,p,ell,m,B,G);
    if not ok then good:=false; break; end if;
    n+:=digit*power; V:=V-(digit*power)*P; power*:=ell;
   end for;
   if good then
    assert IsIdentity((d div power)*(U-n*P));
    row:=residues[i]; Append(~row,n); residues[i]:=row; Append(~next,i);
   end if;
  end for;
  active:=next;
 end for;
 for i in active do
  n:=CRT(residues[i],mods) mod d;
  if n*P eq pts[i] then Include(~A,n); Include(~A,(-n) mod d); end if;
 end for;
 return A;
end function;
function Local(p,benchmark)
 F:=GF(p); R<x>:=PolynomialRing(F);
 h:=x^6-6*x^5-15*x^4+100*x^3-189*x^2+162*x-54;
 xs:={F|};
 for rt in Roots(h) do
  a:=rt[1]; g:=2*(1-a)*a*(2-a);
  if g ne 0 and IsSquare(g) and IsSquare(a^3-2*a^2+2*a) then Include(~xs,a); end if;
 end for;
 if #xs eq 0 then return 0,[Integers()|],0,0,0.0,0.0; end if;
 E:=EllipticCurve([F!0,F!(-2),F!0,F!2,F!0]); P:=E![1,1,1]; d:=Order(P);
 assert #E mod d eq 0; assert IsIdentity(d*P);
 pts:=[];
 for a in xs do
  ok,b:=IsSquare(a^3-2*a^2+2*a); assert ok; Append(~pts,E![a,b,1]);
 end for;
 tick:=Cputime(); A:=PH(P,pts,p,d); tp:=Cputime(tick); tb:=0.0;
 if benchmark or p le 1000 then
  tick:=Cputime(); old:=BSGS(P,pts,p,d); tb:=Cputime(tick); assert A eq old;
 end if;
 if p le 1000 then
  brute:={Integers()|}; Q:=0*P;
  for n in [0..d-1] do
   if not IsIdentity(Q) then if Q[1] in xs then Include(~brute,n); end if; end if;
   Q:=Q+P;
  end for;
  assert A eq brute;
 end if;
 found:={F|};
 for n in A do Q:=n*P; assert not IsIdentity(Q); assert Q[1] in xs; Include(~found,Q[1]); end for;
 seq:=Setseq(A); Sort(~seq);
 return d,seq,#xs,#found,tp,tb;
end function;
function Kernel(A,B,m)
 z:=0;
 for a in A do for b in B do
  t:=m div GCD(m,Abs(a-b)); z+:=MoebiusMu(t)*(EulerPhi(m) div EulerPhi(t));
 end for; end for;
 return z;
end function;

procedure RunOrderBins(B)
 RR:=RealField(40);
 M:=[2,3,17,39,51];
 bounds:=[1000,10000,100000,1000000,10000000];
 // Order bins [2^k,2^(k+1)); multiplicity 1..6.
 K:=1; while 2^K le 2*B do K+:=1; end while;
 C:=[0:i in [1..6*K]]; H:=[RR!0:i in [1..6*K]];
 S1:=H; S2:=H; S3:=H; W:=H;
 // Prime decade, order ratio bins: d^4<p, d^3<p, d^2<p, d^4<p^3, remaining.
 N:=[0:i in [1..25]]; Mass:=[RR!0:i in [1..25]]; Weighted:=Mass;
 Diag:=[RR!0:i in [1..125]];
 active:=0; eligible:=0; coords:=0; examined:=0; mean:=RR!0; start:=Cputime();
 F:=GF(5); E:=EllipticCurve([F!(-1),F!0]); Q:=E![0,0,1]; U:=E![1,0,1];
 assert #PH(Q,[U],5,2) eq 0; assert PH(Q,[Q],5,2) eq {1};
 print "Noncyclic membership PASS";
 for p in PrimesUpTo(B) do
  if p lt 5 or p eq 23 then continue; end if;
  examined+:=1; d,A,n,c,t1,t2:=Local(p,false);
  if n gt 0 then eligible+:=1; end if;
  coords+:=c;
  if #A gt 0 then
   active+:=1; assert c ge 1 and c le 6; assert #A eq 2*c;
   mean+:=(RR!#A)/d;
   k:=0; while 2^(k+1) le d do k+:=1; end while;
   i:=6*k+c; lp:=Log(RR!p); w:=(RR!1)/d;
   C[i]+:=1; H[i]+:=lp; S1[i]+:=w; S2[i]+:=w^2; S3[i]+:=w^3; W[i]+:=lp*w^2;
   j:=1; while p gt bounds[j] do j+:=1; end while;
   if d^4 lt p then q:=1;
   elif d^3 lt p then q:=2;
   elif d^2 lt p then q:=3;
   elif d^4 lt p^3 then q:=4;
   else q:=5; end if;
   b:=5*(j-1)+q; N[b]+:=1; Mass[b]+:=w^2; Weighted[b]+:=lp*w^2;
   for a in [1..5] do
    m:=M[a]; if d mod m eq 0 then
     z:=Kernel(A,A,m); assert z ge 0;
     Diag[5*(b-1)+a]+:=z*w^2;
    end if;
   end for;
  end if;
  if examined mod 100000 eq 0 then printf "p=%o active=%o CPU=%o\n",p,active,Cputime(start); end if;
 end for;
 assert &+C eq active; assert &+N eq active;
 assert &+[C[6*k+c]*c:k in [0..K-1],c in [1..6]] eq coords;
 assert Abs(&+S2-&+Mass) lt (RR!10)^(-25);
 assert Abs(&+W-&+Weighted) lt (RR!10)^(-25);
 if B eq 10000000 then
  assert examined eq 664576; assert eligible eq 131581; assert active eq 43693; assert coords eq 51070;
  assert Abs(mean-RR!0.63566815562898333391) lt (RR!10)^(-12);
  expected:=[RR!0.00142932066146,RR!0.00250009481260,RR!0.0117562110698,RR!0.0670723441112,RR!0.0256371724357];
  for a in [1..5] do assert Abs(&+[Diag[5*(b-1)+a]:b in [1..25]]-expected[a]) lt (RR!10)^(-11); end for;
 end if;
 print "Historical support and diagonal replay PASS";
 OUT:=RealField(8);
 print "SMALL ORDER DIAGONAL FRACTIONS: upper_prime,m,fraction";
 for j in [5,4,3,2,1] do for a in [1..5] do
  z:=&+[Diag[5*(5*(j-1)+q-1)+a]:q in [1..5]];
  small:=&+[Diag[5*(5*(j-1)+q-1)+a]:q in [1..3]];
  if z gt 0 then printf "%o,%o,%o\n",bounds[j],M[a],OUT!(small/z); else printf "%o,%o,UNDEFINED\n",bounds[j],M[a]; end if;
 end for; end for;
 print "PRIME DECADE: upper,ratio_bin,count,S2,weighted_S2,D2,D3,D17,D39,D51";
 for j in [5,4,3,2,1] do for q in [1..5] do
  b:=5*(j-1)+q;
  if N[b] eq 0 then continue; end if;
  printf "%o,%o,%o,%o,%o,%o\n",bounds[j],q,N[b],OUT!Mass[b],OUT!Weighted[b],[OUT!Diag[5*(b-1)+a]:a in [1..5]];
 end for; end for;
 print "MULTIPLICITY: c,count,S2,weighted_S2";
 for c in [1..6] do
  printf "%o,%o,%o,%o\n",c,&+[C[6*k+c]:k in [0..K-1]],OUT!(&+[S2[6*k+c]:k in [0..K-1]]),OUT!(&+[W[6*k+c]:k in [0..K-1]]);
 end for;
 print "TOTAL S2, weighted S2",OUT!(&+S2),OUT!(&+W);
 print "CUMULATIVE ORDER: upper_exclusive,H_truncated,H/T,H/T^2";
 total:=RR!0;
 for k in [0..K-1] do
  total+:=&+[H[6*k+c]:c in [1..6]];
  if total eq 0 then continue; end if;
  t:=2^(k+1);
  printf "%o,%o,%o,%o\n",t,OUT!total,OUT!(total/t),OUT!(total/t^2);
 end for;
 printf "ALL ORDER BIN CHECKS PASSED: active=%o coords=%o mean=%o CPU=%o\n",active,coords,mean,Cputime(start);
end procedure;
RunOrderBins(10000000);
