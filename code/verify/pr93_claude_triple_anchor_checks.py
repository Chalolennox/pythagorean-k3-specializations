#!/usr/bin/env python3
"""Independent exact re-checks for the 18-19 Dec 2026 triple notes of PR #93.

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked this script or its output. stdlib only, exact integer /
Fraction arithmetic, no floating point. Runtime: under 1 second (measured 0.07 s).

Notes covered: notes/triple_norm_intersection_invariant.md,
               notes/translated_triple_twist_cancellation.md.
CHECKS (and nothing more):
 A. Anchor t=(-7,31/49,161/961): P_1(t0,t1)=0 and P_2(t0,t2)=0 for the biquadratics
    quoted in the note.
 B. Anchor valuations: v2(1-t^2), v2(1+t), odd unit mod 4 of 1+t, v3(1+t).
 C. Anchor gcd table of F_j=v^6 D(t_j) against U_j=u+v, H_j=v^8 N(t_j) and gcd(F*,T*).
 D. Resultants C_(k,U)=Res_t(D,P_k(t,-1)) and C_(k,H)=Res_t(D,Res_s(N,P_k)) for k=0,1,2
    (compared with the integers printed in the note; sign convention: Sylvester, highest
    degree first, resultant(D,R)).
 E. The mod-83 table in section 3: columns t, t+1, N(t), D(t) mod 83 recomputed from t,
    and the biquadratic relations between consecutive rows (P_1 for lag 1, P_2 for lag 2).
DOES NOT CHECK: that the anchor lies on the stated orbit (the points jP+T are not
reconstructed), the cylinder-stability claims, sigma/Hilbert-symbol/Tame tables,
the density statement, the mod-83 orbit additions, any root-number claim.
Evidence from Claude, not a Certified result.
"""
from fractions import Fraction as Fr
from math import gcd

D=[1,0,-30,0,-24,0,-1]                       # t^6-30t^4-24t^2-1 (highest first)
N=[46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]
def ev(p,x):
    r=0
    for c in p: r=r*x+c
    return r
def P1(t,s): return s*s*t*t-2*s*t+4*s+4*t-3
def P2(t,s): return 16*s*s*t*t-24*s*s*t+9*s*s-24*s*t*t-2*s*t+40*s+9*t*t+40*t
def val(x,p):
    x=Fr(x); n,d=x.numerator,x.denominator; v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v
def det(M):
    n=len(M); M=[[Fr(x) for x in r] for r in M]; d=Fr(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return 0
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            if f:
                for c in range(i,n): M[r][c]-=f*M[i][c]
    return int(d)
def res(a,b):
    while a and a[0]==0: a=a[1:]
    while b and b[0]==0: b=b[1:]
    m=len(a)-1; n=len(b)-1; S=[]
    for i in range(n): S.append([0]*i+list(a)+[0]*(n-1-i))
    for i in range(m): S.append([0]*i+list(b)+[0]*(m-1-i))
    return det(S)
def interp(xs,ys):   # Lagrange -> coefficient list highest first
    n=len(xs); coef=[Fr(0)]*n          # coef[k] = coefficient of x^k (lowest first)
    for i in range(n):
        poly=[Fr(1)]; den=Fr(1)
        for j in range(n):
            if j==i: continue
            new=[Fr(0)]*(len(poly)+1)
            for k,c in enumerate(poly):
                new[k+1]+=c; new[k]-=xs[j]*c
            poly=new; den*=xs[i]-xs[j]
        for k in range(n): coef[k]+=ys[i]*poly[k]/den
    return coef[::-1]
ok=True
def chk(name,c):
    global ok; ok&=bool(c); print(("PASS " if c else "FAIL ")+name)

T=[Fr(-7),Fr(31,49),Fr(161,961)]
print("== A"); chk("P_1(t0,t1)=0",P1(T[0],T[1])==0); chk("P_2(t0,t2)=0",P2(T[0],T[2])==0)
print("== B")
print(" v2(1-t^2):",[val(1-t*t,2) for t in T]," v2(1+t):",[val(1+t,2) for t in T]," v3(1+t):",[val(1+t,3) for t in T])
chk("v2(1-t^2)=4,5,6",[val(1-t*t,2) for t in T]==[4,5,6])
chk("v2(1+t)=1,4,1",[val(1+t,2) for t in T]==[1,4,1]); chk("v3(1+t)=1,0,1",[val(1+t,3) for t in T]==[1,0,1])
def unit4(x):
    x=Fr(x); v=val(x,2); y=x/Fr(2)**v; return (y.numerator*pow(y.denominator,-1,4))%4
chk("odd unit of 1+t mod 4 = 1,1,1",[unit4(1+t) for t in T]==[1,1,1])
print("== C")
F=[];U=[];H=[]
for t in T:
    u,v=t.numerator,t.denominator
    F.append(int(v**6*ev(D,t)));U.append(u+v);H.append(int(v**8*ev(N,t)))
tab=[[ (gcd(F[j],U[i]),gcd(F[j],H[i])) for i in range(3)] for j in range(3)]
for r in tab: print(" ",r)
chk("gcd table as in note",tab==[[(6,54),(2,54),(6,54)],[(6,54),(2,54),(6,54)],[(6,54),(2,54),(6,162)]])
Fs=F[0]*F[1]*F[2]; Ts=1
for i in range(3): Ts*=U[i]*H[i]
chk("gcd(F*,T*)=472392=2^3*3^10",gcd(Fs,Ts)==472392==2**3*3**10)
print("== D")
notes={(0,'U'):-54,(0,'H'):16495818200862523668617040619300251576576,
 (1,'U'):-2399868,(1,'H'):-2739985889200508437971984875706816191108761487180579216075901428800342351004402630720368124648448,
 (2,'U'):11471456056356,(2,'H'):-718029995234714591404596370076013023868342995516200824229673210977763681557699266307383592656096228726779132307181051717627934177968118956152818171904}
for k in (0,1,2):
    # U: B(s)=s+1; Res_s(s+1,P_k(t,s)) = +/- P_k(t,-1); compute as polynomial in t by interpolation
    pk={0:lambda t,s:s-t,1:P1,2:P2}[k]
    xs=[Fr(i) for i in range(-9,11) if i!=0]  # avoid t=0 where the formal leading coefficient t^2 of P_1 vanishes
    # Res_s(B,P_k(t,.)) with P_k as polynomial in s of degree dk
    def sres(B,t):
        if k==0: P=[1,-t]
        elif k==1: P=[t*t-0 if False else t*t, -2*t+4, 4*t-3]
        else: P=[16*t*t-24*t+9, -24*t*t-2*t+40, 9*t*t+40*t]
        P=[Fr(c) for c in P]
        if k==1: P=[Fr(t*t),Fr(-2*t+4),Fr(4*t-3)]
        return res([Fr(c) for c in B],P)
    for nm,B in (('U',[1,1]),('H',N)):
        vals=[sres(B,x) for x in xs]
        R=interp(xs,vals)
        while R and R[0]==0: R=R[1:]
        assert all(c.denominator==1 for c in R)
        C=res(D,[int(c) for c in R])
        print(f" k={k} {nm}: computed C={C}")
        chk(f"C_({k},{nm}) equals note up to sign",abs(C)==abs(notes[(k,nm)]))
        print("   sign equal to note:",C==notes[(k,nm)])
print("== E")
rows={2:(76,77,53,37),3:(65,66,44,0),4:(12,13,50,10),8:(38,39,36,67),9:(18,19,59,0),10:(41,42,11,8)}
for m,(t,U_,N_,D_) in rows.items():
    chk(f"row {m}: t+1,N,D mod 83",(t+1)%83==U_ and ev(N,t)%83==N_ and ev(D,t)%83==D_)
for a,b,c,P in ((2,3,None,P1),(3,4,None,P1),(8,9,None,P1),(9,10,None,P1),(2,4,None,P2),(8,10,None,P2)):
    chk(f"P_{1 if P is P1 else 2}(t_{a},t_{b}) = 0 mod 83",P(rows[a][0],rows[b][0])%83==0)
print("ALL PASS" if ok else "SOME FAIL")
