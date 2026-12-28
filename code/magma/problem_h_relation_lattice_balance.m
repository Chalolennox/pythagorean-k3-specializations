// Standalone exact relation-lattice diagnostic. Owner execution pending.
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


function Norm2(v)
 return v[1]^2+v[2]^2;
end function;
function Shortest(d,n)
 u:=[d,0]; v:=[-n,1];
 while true do
  if Norm2(v) lt Norm2(u) then w:=u; u:=v; v:=w; end if;
  a:=u[1]*v[1]+u[2]*v[2]; b:=Norm2(u);
  if 2*Abs(a) le b then break; end if;
  q:=Floor((Rationals()!a)/b+1/2);
  v:=[v[i]-q*u[i]:i in [1..2]];
 end while;
 assert Abs(u[1]*v[2]-u[2]*v[1]) eq d;
 assert (u[1]+n*u[2]) mod d eq 0;
 assert (v[1]+n*v[2]) mod d eq 0;
 assert Norm2(u) le Norm2(v);
 assert 2*Abs(u[1]*v[1]+u[2]*v[2]) le Norm2(u);
 return Norm2(u),Norm2(v);
end function;

procedure RunLattices(B)
 RR:=RealField(40); OUT:=RealField(8);
 // Exact beta thresholds 1/4, 1/3, 2/5, 9/20, 19/40, 1/2.
 thresholds:=[<1,4>,<1,3>,<2,5>,<9,20>,<19,40>,<1,2>];
 // Disjoint populations: intermediate/small orders, large orders.
 // Each row is one prime decade and population, each candidate counted once.
 counts:=AssociativeArray(); mass:=AssociativeArray(); weighted:=AssociativeArray();
 total:=AssociativeArray(); tm:=AssociativeArray(); tw:=AssociativeArray();
 active:=0; coords:=0; eligible:=0; examined:=0; exceptions:=0;
 start:=Cputime();
 for d in [2..40] do
  for n in [0..d-1] do
   z,w:=Shortest(d,n); brute:=d^2;
   for b in [-d..d] do
    a:=(-n*b) mod d; a:=Minimum(a,d-a);
    if a eq 0 and b eq 0 then continue; end if;
    brute:=Minimum(brute,a^2+b^2);
   end for;
   assert z eq brute;
  end for;
 end for;
 print "EXACT GAUSS REDUCTION BRUTE CHECK: PASS";
 for p in PrimesUpTo(B) do
  if p lt 5 or p eq 23 then continue; end if;
  examined+:=1;
  d,A,n,c,t1,t2:=Local(p,false);
  if n eq 0 then continue; end if;
  eligible+:=1;
  if c gt 0 then
   active+:=1; coords+:=c;
   j:=1; while p gt 10^j do j+:=1; end while;
   pop:=1; if d^4 ge p^3 then pop:=2; else exceptions+:=1; end if;
   key:=10*j+pop;
   if not IsDefined(total,key) then
    total[key]:=0; tm[key]:=RR!0; tw[key]:=RR!0;
    counts[key]:=[0:i in thresholds]; mass[key]:=[RR!0:i in thresholds];
    weighted[key]:=[RR!0:i in thresholds];
   end if;
   reps:={Minimum(a,(-a) mod d):a in A}; assert #reps eq c;
   for a in reps do
    z,w:=Shortest(d,a);
    zz,ww:=Shortest(d,(-a) mod d); assert z eq zz;
    assert 3*z^2 le 4*d^2;
    m:=(RR!1)/d^2; wm:=Log(RR!p)*m;
    total[key]+:=1; tm[key]+:=m; tw[key]+:=wm;
    cc:=counts[key]; mm:=mass[key]; wwgt:=weighted[key];
    for i in [1..#thresholds] do
     h:=thresholds[i][1]; k:=thresholds[i][2];
     if z^k le d^(2*h) then
      cc[i]+:=1; mm[i]+:=m; wwgt[i]+:=wm;
     end if;
    end for;
    counts[key]:=cc; mass[key]:=mm; weighted[key]:=wwgt;
   end for;
  end if;
  if eligible mod 20000 eq 0 then printf "p=%o eligible=%o active=%o CPU=%o\n",p,eligible,active,Cputime(start); end if;
 end for;
 if B eq 10000000 then
  assert examined eq 664576; assert eligible eq 131581;
  assert active eq 43693; assert coords eq 51070; assert exceptions eq 136;
 end if;
 assert &+[total[k]:k in Keys(total)] eq coords;
 printf "ALL LATTICE CHECKS PASSED: active=%o coords=%o exceptions=%o CPU=%o\n",active,coords,exceptions,Cputime(start);
 print "Thresholds beta <= 1/4,1/3,2/5,9/20,19/40,1/2";
 print "upper_prime,population,coords,S2,weightedS2,cumulative_counts,cumulative_S2_fractions,cumulative_weighted_fractions";
 ks:=Setseq(Keys(total)); Sort(~ks);
 for k in Reverse(ks) do
  printf "%o,%o,%o,%o,%o,%o,%o,%o\n",10^(k div 10),k mod 10,total[k],OUT!tm[k],OUT!tw[k],counts[k],[OUT!(v/tm[k]):v in mass[k]],[OUT!(v/tw[k]):v in weighted[k]];
 end for;
end procedure;
RunLattices(10000000);
