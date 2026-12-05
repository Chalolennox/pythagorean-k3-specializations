// Historical equivalent owner runs: PH benchmark ~22.45 CPU s; CRT 42.190 s; compact Fourier 144.760 s (Magma V2.30-1). Consolidated source not independently timed.
// Standalone replay of December 1 local supports, PH benchmark and Fourier tails.
// Consolidated implementation; owner ran the equivalent earlier scripts.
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
function Energy(ids,S,W,m,RR)
 if #ids eq 0 then return RR!0; end if;
 if #ids eq 1 then i:=ids[1]; return Kernel(S[i],S[i],m)*W[i]^2; end if;
 z:=RR!0;
 for v in Divisors(m) do
  mu:=MoebiusMu(m div v); if mu eq 0 then continue; end if;
  H:=AssociativeArray(Integers());
  for i in ids do for a in S[i] do
   r:=a mod v;
   if IsDefined(H,r) then H[r]:=H[r]+W[i]; else H[r]:=W[i]; end if;
  end for; end for;
  for r in Keys(H) do z+:=mu*v*H[r]^2; end for;
 end for;
 return z;
end function;
procedure Run(B,benchmark,pairwise)
 RR:=RealField(40); tol:=(RR!10)^(-25); replay:=(RR!10)^(-12);
 P:=[Integers()|]; D:=[Integers()|]; S:=[]; mean:=RR!0; ind:=RR!0;
 eligible:=0; coords:=0; examined:=0; tp:=0.0; tb:=0.0; start:=Cputime();
 F:=GF(5); E:=EllipticCurve([F!(-1),F!0]); Q:=E![0,0,1]; U:=E![1,0,1];
 assert #PH(Q,[U],5,2) eq 0;
 for p in PrimesUpTo(B) do
  if p lt 5 or p eq 23 then continue; end if;
  examined+:=1; d,A,n,c,t1,t2:=Local(p,benchmark); tp+:=t1; tb+:=t2;
  if n gt 0 then eligible+:=1; end if; coords+:=c;
  if #A gt 0 then
   Append(~P,p); Append(~D,d); Append(~S,A);
   delta:=(RR!#A)/d; mean+:=delta; ind+:=delta*(1-delta);
  end if;
  if examined mod 100000 eq 0 then printf "p=%o active=%o CPU=%o\n",p,#P,Cputime(start); end if;
 end for;
 printf "Support PASS: examined=%o eligible=%o active=%o coordinates=%o mean=%o PH=%o BSGS=%o\n",examined,eligible,#P,coords,mean,tp,tb;
 if B eq 1000000 then assert #P eq 5123; assert eligible eq 15486; assert coords eq 5947; assert Abs(mean-RR!0.55915962638504187360) lt replay; end if;
 if B eq 10000000 then assert #P eq 43693; assert coords eq 51070; assert Abs(mean-RR!0.63566815562898333391) lt replay; end if;
 if benchmark then return; end if;
 W:=[(RR!1)/d:d in D];
 if pairwise then
  cov:=RR!0; ab:=RR!0;
  for i in [1..#P-1] do for j in [i+1..#P] do
   g:=GCD(D[i],D[j]); if g eq 1 then continue; end if;
   c:=0; for a in S[i] do for b in S[j] do if (a-b) mod g eq 0 then c+:=1; end if; end for; end for;
   z:=(g*c-#S[i]*#S[j])*W[i]*W[j]; cov+:=z; ab+:=Abs(z);
  end for; end for;
  printf "CRT covariance=%o absolute=%o variance=%o\n",cov,ab,ind+2*cov;
  if B eq 1000000 then assert Abs(ind+2*cov-RR!0.55157424934146957478) lt replay; end if;
  return;
 end if;
 M:=AssociativeArray(Integers());
 for i in [1..#P] do for m in Divisors(D[i]) do
  if m eq 1 then continue; end if;
  if IsDefined(M,m) then ids:=M[m]; Append(~ids,i); M[m]:=ids; else M[m]:=[i]; end if;
 end for; end for;
 L:=[l:l in [1000,10000,100000,1000000]|l lt B]; K:=#L;
 total:=RR!0; diag:=RR!0; absfull:=RR!0;
 A:=[RR!0:k in [1..K]]; C:=A; Change:=A; TE:=A; TD:=A; EEall:=A; XS:=A; TS:=A;
 for m in Keys(M) do
  ids:=M[m]; dm:=RR!0; de:=[RR!0:k in [1..K]];
  for i in ids do
   z:=Kernel(S[i],S[i],m)*W[i]^2; dm+:=z;
   for k in [1..K] do if P[i] le L[k] then de[k]+:=z; end if; end for;
  end for;
  em:=Energy(ids,S,W,m,RR); total+:=em; diag+:=dm; absfull+:=Abs(em-dm);
  for k in [1..K] do
   if P[ids[#ids]] le L[k] then ee:=em; et:=RR!0;
   elif P[ids[1]] gt L[k] then ee:=RR!0; et:=em;
   else
    ee:=Energy([i:i in ids|P[i] le L[k]],S,W,m,RR);
    et:=Energy([i:i in ids|P[i] gt L[k]],S,W,m,RR);
   end if;
   dt:=dm-de[k]; x:=em-ee-et; t:=et-dt;
   assert x^2 le 4*ee*et+tol;
   A[k]+:=Abs(t); C[k]+:=Abs(x); Change[k]+:=Abs(em-dm-ee+de[k]);
   TE[k]+:=et; TD[k]+:=dt; EEall[k]+:=ee; XS[k]+:=x; TS[k]+:=t;
  end for;
 end for;
 assert Abs(diag-ind) lt tol;
 if B eq 10000000 then assert Abs(total-RR!0.62812377687733654534) lt replay; assert Abs(absfull-RR!0.02151626141422242801) lt replay; end if;
 printf "Fourier variance=%o independent=%o signed=%o absolute=%o\n",total,diag,total-diag,absfull;
 for k in [1..K] do
  assert Abs(total-EEall[k]-TE[k]-XS[k]) lt tol;
  assert Change[k] le A[k]+C[k]+tol;
  printf "L=%o tail variance=%o diagonal=%o signed=%o absolute=%o cross signed=%o cross absolute=%o L1=%o\n",L[k],TE[k],TD[k],TS[k],A[k],XS[k],C[k],Change[k];
 end for;
 printf "PASS CPU=%o\n",Cputime(start);
end procedure;
// Select one mode per MagmaCell session.
// Run(1000000,true,false); // PH benchmark
// Run(1000000,false,true); // pairwise CRT
Run(10000000,false,false); // Fourier tails
