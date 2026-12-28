// Standalone intermediate-order and eligible control experiment. Not yet executed.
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

procedure RunExceptions(B)
 RR:=RealField(40); OUT:=RealField(8);
 eligible:=0; active:=0; coords:=0; examined:=0; exceptions:=0;
 Nbin:=[0:i in [1..5]]; Abin:=Nbin; Ebin:=Nbin; Cbin:=Nbin;
 // Sum candidate-level uniform-group accessibility probabilities d/#J.
 expected:=[RR!0:i in [1..5]];
 minratio:=RR!B; minrho:=RR!1; minp:=0; minrhop:=0;
 rows:=[]; start:=Cputime();
 for p in PrimesUpTo(B) do
  if p lt 5 or p eq 23 then continue; end if;
  examined+:=1;
  d,A,n,c,t1,t2:=Local(p,false);
  if n eq 0 then continue; end if;
  eligible+:=1; coords+:=c;
  if d^4 lt p then q:=1;
  elif d^3 lt p then q:=2;
  elif d^2 lt p then q:=3;
  elif d^4 lt p^3 then q:=4;
  else q:=5; end if;
  Nbin[q]+:=1; Ebin[q]+:=n; Cbin[q]+:=c;
  // Recompute cardinality for every eligible prime for the control benchmark.
  F:=GF(p); J:=EllipticCurve([F!0,F!(-2),F!0,F!2,F!0]);
  N:=#J; assert N mod d eq 0; I:=N div d;
  expected[q]+:=(RR!n)/I;
  if c gt 0 then
   active+:=1; Abin[q]+:=1; assert #A eq 2*c;
   ratio:=(RR!d)/Sqrt(RR!p); rho:=Log(RR!d)/Log(RR!p);
   if ratio lt minratio then minratio:=ratio; minp:=p; end if;
   if rho lt minrho then minrho:=rho; minrhop:=p; end if;
   if q le 4 then
    exceptions+:=1;
    Append(~rows,<p,N,d,I,n,c,OUT!ratio,OUT!rho,Factorization(I)>);
   end if;
  end if;
  if eligible mod 20000 eq 0 then printf "p=%o eligible=%o active=%o CPU=%o\n",p,eligible,active,Cputime(start); end if;
 end for;
 assert &+Nbin eq eligible; assert &+Abin eq active; assert &+Cbin eq coords;
 if B eq 10000000 then
  assert examined eq 664576; assert eligible eq 131581; assert active eq 43693; assert coords eq 51070;
  assert Abin eq [0,0,0,136,43557]; assert exceptions eq 136;
 end if;
 print "CONTROL: bin,eligible_primes,active_primes,eligible_coords,accessible_coords,uniform_expected_coords,observed_expected_ratio";
 for q in [1..5] do
  if expected[q] gt 0 then
   printf "%o,%o,%o,%o,%o,%o,%o\n",q,Nbin[q],Abin[q],Ebin[q],Cbin[q],OUT!expected[q],OUT!(Cbin[q]/expected[q]);
  else printf "%o,%o,%o,%o,%o,0,UNDEFINED\n",q,Nbin[q],Abin[q],Ebin[q],Cbin[q]; end if;
 end for;
 printf "MIN d/sqrt(p): p=%o ratio=%o\n",minp,OUT!minratio;
 printf "MIN log(d)/log(p): p=%o rho=%o\n",minrhop,OUT!minrho;
 printf "ALL EXCEPTION CHECKS PASSED: exceptions=%o CPU=%o\n",exceptions,Cputime(start);
 // Compact output: omit N, recover as d*I. Factorization is of I.
 print "EXCEPTIONS: p,d,I,eligible_coords,accessible_coords,d/sqrt(p),rho,index_factorization";
 for row in rows do
  printf "%o,%o,%o,%o,%o,%o,%o,%o\n",row[1],row[3],row[4],row[5],row[6],row[7],row[8],row[9];
 end for;
end procedure;
RunExceptions(10000000);
