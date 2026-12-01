// Reconstructed standalone flat-array replay; NOT original source.
// Historical owner run 96.300 CPU seconds; this reconstruction unexecuted.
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

function GramIndex(i,j)
 return i*(i-1) div 2+j;
end function;
function Statistics(V,G,D,F4,h,RR)
 E:=&+[V[i]^2:i in [1..h]];
 tr:=&+[G[GramIndex(i,i)]:i in [1..h]];
 tr2:=&+[(RR!(i eq j select 1 else 2))*G[GramIndex(i,j)]^2:i in [1..h],j in [1..i]];
 assert Abs(tr-D) lt (RR!10)^(-25);
 if D eq 0 then return E,RR!0,RR!0,RR!0; end if;
 var:=2*(tr2-F4);
 assert var ge -(RR!10)^(-25);
 Z:=RR!0;
 if var gt D^2*(RR!10)^(-25) then Z:=(E-D)/Sqrt(var); end if;
 return E,E/D,Z,D^2/tr2;
end function;
procedure RunExperiment()
 RR:=RealField(40); tol:=(RR!10)^(-25); replay:=(RR!10)^(-11);
 M:=[2,3,17,39,51]; B:=[1000,10000,100000,1000000,10000000];
 reps:=[[a:a in [1..m div 2]|GCD(a,m) eq 1]:m in M];
 H:=[#a:a in reps]; assert H eq [1,1,8,12,16];
 T:=[[[(M[k] eq 2 select RR!1 else Sqrt(RR!2))*Cos(2*Pi(RR)*a*r/M[k]):a in reps[k]]:r in [0..M[k]-1]]:k in [1..5]];
 V:=[[RR!0:i in [1..16]]:b in [1..25]];
 G:=[[RR!0:i in [1..136]]:b in [1..25]];
 D:=[RR!0:b in [1..25]]; F4:=D; L:=D;
 LP:=[0:b in [1..25]]; C:=LP;
 active:=0; eligible:=0; coords:=0; examined:=0; brute:=0; checks:=0; mean:=RR!0; start:=Cputime();
 F:=GF(5); E:=EllipticCurve([F!(-1),F!0]); Q:=E![0,0,1]; U:=E![1,0,1];
 assert #PH(Q,[U],5,2) eq 0; assert PH(Q,[Q],5,2) eq {1};
 print "Noncyclic membership: PASS";
 // Exhaustive sign moment check on three real vectors.
 vv:=[[RR!1,RR!2],[RR!(-2),RR!1],[RR!3,RR!1]];
 qq:=[&+[(&+[s[i]*vv[i][j]:i in [1..3]])^2:j in [1..2]]:s in CartesianProduct({-1,1},{-1,1},{-1,1})];
 dd:=&+[&+[x^2:x in v]:v in vv];
 vvvar:=4*&+[(&+[vv[i][k]*vv[j][k]:k in [1..2]])^2:i in [1..2],j in [i+1..3]];
 assert &+qq/8 eq dd; assert &+[(q-dd)^2:q in qq]/8 eq vvvar;
 print "Exact random-sign moments: PASS";
 assert GramIndex(16,16) eq 136;
 print "Flat storage: PASS";
 j:=1;
 histA:=[8,74,642,5123,43693]; histC:=[12,85,737,5947,51070];
 histM:=[RR!0.23841110656452801534,RR!0.34821595860830123378,RR!0.47003741827937231939,RR!0.55915962638504187360,RR!0.63566815562898333391];
 for p in PrimesUpTo(B[5]) do
  if p lt 5 or p eq 23 then continue; end if;
  while p gt B[j] do
   assert active eq histA[j]; assert coords eq histC[j]; assert Abs(mean-histM[j]) lt replay;
   printf "Checkpoint %o PASS\n",B[j]; j+:=1;
  end while;
  examined+:=1; d,A,n,c,t1,t2:=Local(p,false);
  if n gt 0 then eligible+:=1; if p le 1000 then brute+:=1; end if; end if;
  coords+:=c;
  if #A gt 0 then
   active+:=1; mean+:=(RR!#A)/d;
   for k in [1..5] do
    m:=M[k]; if d mod m ne 0 then continue; end if;
    exact:=Kernel(A,A,m); assert exact ge 0;
    v:=[(&+[T[k][(a mod m)+1][i]:a in A])/d:i in [1..H[k]]];
    z:=&+[x^2:x in v]; assert Abs(z-(RR!exact)/d^2) lt tol; checks+:=1;
    if exact eq 0 then continue; end if;
    b:=(j-1)*5+k; C[b]+:=1; D[b]+:=z; F4[b]+:=z^2;
    if z gt L[b] then L[b]:=z; LP[b]:=p; end if;
    row:=V[b]; gr:=G[b];
    for i in [1..H[k]] do
     row[i]+:=v[i];
     for a in [1..i] do gr[GramIndex(i,a)]+:=v[i]*v[a]; end for;
    end for;
    V[b]:=row; G[b]:=gr;
   end for;
  end if;
  if examined mod 100000 eq 0 then printf "p=%o active=%o CPU=%o\n",p,active,Cputime(start); end if;
 end for;
 assert examined eq 664576; assert eligible eq 131581; assert active eq histA[5]; assert coords eq histC[5]; assert Abs(mean-histM[5]) lt replay; assert brute eq 30;
 printf "Support PASS: examined=%o eligible=%o active=%o coords=%o mean=%o brute=%o Ramanujan checks=%o\n",examined,eligible,active,coords,mean,brute,checks;
 print "L,B,m,count,E,D,R,Z,EffDim,MaxShare,largest_prime";
 for j in [5..1 by -1] do
  for k in [1..5] do
   b:=(j-1)*5+k; lo:=j eq 1 select 0 else B[j-1];
   for i in [H[k]+1..16] do assert V[b][i] eq 0; end for;
   for i in [GramIndex(H[k],H[k])+1..136] do assert G[b][i] eq 0; end for;
   if C[b] eq 0 then printf "%o,%o,%o,EMPTY\n",lo,B[j],M[k]; continue; end if;
   e,ratio,z,eff:=Statistics(V[b],G[b],D[b],F4[b],H[k],RR);
   printf "%o,%o,%o,%o,%o,%o,%o,%o,%o,%o,%o\n",lo,B[j],M[k],C[b],e,D[b],ratio,z,eff,L[b]/D[b],LP[b];
  end for;
 end for;
 expectedE:=[RR!7.00276332667E-6,RR!0.000664964083209,RR!0.0140431950155,RR!0.0682663244472,RR!0.0310355430435];
 expectedD:=[RR!0.00142932066146,RR!0.00250009481260,RR!0.0117562110698,RR!0.0670723441112,RR!0.0256371724357];
 expectedC:=[23394,14685,2593,1102,871];
 print "CUMULATIVE m,count,E,D,R,Z,EffDim,MaxShare,largest_prime";
 for k in [1..5] do
  ids:=[(j-1)*5+k:j in [1..5]];
  v:=[&+[V[b][i]:b in ids]:i in [1..16]];
  g:=[&+[G[b][i]:b in ids]:i in [1..136]];
  d:=&+[D[b]:b in ids]; f:=&+[F4[b]:b in ids]; c:=&+[C[b]:b in ids];
  e,ratio,z,eff:=Statistics(v,g,d,f,H[k],RR);
  assert c eq expectedC[k]; assert Abs(e-expectedE[k]) lt replay; assert Abs(d-expectedD[k]) lt replay;
  largest:=Max([L[b]:b in ids]); idx:=[b:b in ids|L[b] eq largest][1];
  printf "%o,%o,%o,%o,%o,%o,%o,%o,%o\n",M[k],c,e,d,ratio,z,eff,largest/d,LP[idx];
 end for;
 print "LATEST DECADE DECAY";
 for k in [1..5] do
  a:=15+k; b:=20+k;
  ea:=&+[x^2:x in V[a]]; eb:=&+[x^2:x in V[b]];
  ratio:=Sqrt(D[b]/D[a]);
  printf "%o,%o,%o,%o,%o,%o,%o\n",M[k],Sqrt(ea),Sqrt(eb),Sqrt(D[a]),Sqrt(D[b]),ratio,-Log(ratio)/Log(RR!10);
 end for;
 printf "ALL RECONSTRUCTED REPLAY ASSERTIONS PASSED; CPU=%o\n",Cputime(start);
end procedure;
RunExperiment();
