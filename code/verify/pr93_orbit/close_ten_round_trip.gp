\\ Exact closing computation for 10P. Run with PARI/GP, e.g.
\\ gp -q close_ten_round_trip.gp
\\ This can be expensive: factorint(Q) has not completed in the local research environment.
u = -5801645105015653917;
v = 178248417060236644;
D = 2*u*v*(v*v-u*u);
N = u^6-30*u^4*v^2-24*u^2*v^4-v^6;
Q = 2149588324331168952381234383582830746151739813353825687411724950397481307158392891625584263399;
if(N != 547*2557*12323894684537*Q, error("wrong cofactor"));
F = factorint(Q);
n = matsize(F)[1];
if(prod(i=1,n,F[i,1]^F[i,2]) != Q, error("factor product mismatch"));
for(i=1,n, if(!isprime(F[i,1]), error("unproved prime factor")));
for(i=1,n, if(gcd(F[i,1],D)!=1, error("nonunit D")));
E = select(p -> kronecker(D,p)==1, vector(n,i,F[i,1]));
k = #E;
if(k==0,
  M=matrix(2,2,i,j,Mod(0,3));
  print("hidden matrix: no rows"),
  C=matrix(k,2,i,j,Mod(kronecker(if(j==1,3,1367),E[i]),3));
  M=C~*C;
  print("hidden matrix C = ",C)
);
print("certified factors = ",F);
print("eligible primes = ",E);
print("round trip M = ",M);
print("whole original dimension = ",2+k);
print("W_10 = ",(-1)^(2+k));
if(k==2 && M==Mod(-1,3)*matid(2), print("C^t C = -I; full inverse transfer certified"));
if(k%2==0, print("whole original rotation exists"), print("whole original rotation impossible"));
quit;
