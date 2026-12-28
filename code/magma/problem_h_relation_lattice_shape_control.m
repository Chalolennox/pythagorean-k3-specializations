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


function Shape(z,d)
 // cumulative kappa thresholds 1/4,1/2,3/4,1, plus Hermite maximum.
 return [(16*z le d select 1 else 0), (4*z le d select 1 else 0),
         (16*z le 9*d select 1 else 0), (z le d select 1 else 0)];
end function;
procedure RunControl(B,K)
 SetSeed(1779306592);
 RR:=RealField(30); OUT:=RealField(8);
 totals:=AssociativeArray(); obs:=AssociativeArray(); uni:=AssociativeArray(); cond:=AssociativeArray();
 raw:=AssociativeArray(); uraw:=AssociativeArray(); craw:=AssociativeArray();
 active:=0; coords:=0; exceptions:=0; eligible:=0; start:=Cputime();
 for p in PrimesUpTo(B) do
  if p lt 5 or p eq 23 then continue; end if;
  d,A,n,c,t1,t2:=Local(p,false);
  if n eq 0 then continue; end if;
  eligible+:=1;
  if c gt 0 then
   active+:=1; coords+:=c;
   j:=1; while p gt 10^j do j+:=1; end while;
   pop:=1; if d^4 ge p^3 then pop:=2; else exceptions+:=1; end if;
   key:=10*j+pop;
   if not IsDefined(totals,key) then
    totals[key]:=<0,RR!0>;
    obs[key]:=[RR!0:i in [1..4]]; uni[key]:=obs[key]; cond[key]:=obs[key];
    raw[key]:=obs[key]; uraw[key]:=obs[key]; craw[key]:=obs[key];
   end if;
   reps:={Minimum(a,(-a) mod d):a in A}; assert #reps eq c;
   for a in reps do
    z,w:=Shortest(d,a); h:=Shape(z,d);
    g:=GCD(a,d); e:=d div g; assert e gt 1;
    u:=[0:i in [1..4]]; v:=u;
    for k in [1..K] do
     b:=Random(0,d-1); zz,ww:=Shortest(d,b); hh:=Shape(zz,d);
     u:=[u[i]+hh[i]:i in [1..4]];
     repeat t:=Random(1,e-1); until GCD(t,e) eq 1;
     b:=g*t; assert GCD(b,d) eq g;
     zz,ww:=Shortest(d,b); hh:=Shape(zz,d);
     v:=[v[i]+hh[i]:i in [1..4]];
    end for;
    wt:=Log(RR!p)/d^2; old:=totals[key]; totals[key]:=<old[1]+1,old[2]+wt>;
    obs[key]:=[obs[key][i]+wt*h[i]:i in [1..4]];
    uni[key]:=[uni[key][i]+wt*u[i]/K:i in [1..4]];
    cond[key]:=[cond[key][i]+wt*v[i]/K:i in [1..4]];
    raw[key]:=[raw[key][i]+h[i]:i in [1..4]];
    uraw[key]:=[uraw[key][i]+(RR!u[i])/K:i in [1..4]];
    craw[key]:=[craw[key][i]+(RR!v[i])/K:i in [1..4]];
   end for;
  end if;
  if eligible mod 20000 eq 0 then printf "p=%o active=%o CPU=%o\n",p,active,Cputime(start); end if;
 end for;
 if B eq 10000000 then assert active eq 43693; assert coords eq 51070; assert exceptions eq 136; assert eligible eq 131581; end if;
 print "kappa thresholds: 1/4,1/2,3/4,1";
 print "upper,pop,coords,observed,uniform,order_conditioned (unweighted fractions)";
 ks:=Setseq(Keys(totals)); Sort(~ks);
 for k in Reverse(ks) do
  n:=totals[k][1];
  printf "%o,%o,%o,%o,%o,%o\n",10^(k div 10),k mod 10,n,[OUT!(x/n):x in raw[k]],[OUT!(x/n):x in uraw[k]],[OUT!(x/n):x in craw[k]];
 end for;
 print "upper,pop,coords,observed,uniform,order_conditioned (weighted fractions)";
 for k in Reverse(ks) do
  n:=totals[k][1]; wt:=totals[k][2];
  printf "%o,%o,%o,%o,%o,%o\n",10^(k div 10),k mod 10,n,[OUT!(x/wt):x in obs[k]],[OUT!(x/wt):x in uni[k]],[OUT!(x/wt):x in cond[k]];
 end for;
 printf "ALL CONTROL CHECKS PASSED: active=%o coords=%o exceptions=%o CPU=%o\n",active,coords,exceptions,Cputime(start);
end procedure;
RunControl(10000000,8);
