#!/usr/bin/env python3
"""pr93_claude_dilated_support_checks.py

Written by Claude (a language model), independent of the PR #93 author's scripts.
No human has checked it.  Stdlib only, exact integer arithmetic.  Runtime: well under 1 second.

Checks (notes/dilated_sextic_private_support_separation.md, notes/correction_laplace_finite_parameter_mean.md,
notes/matched_sextic_square_conductor_controls.md, notes/genuine_common_twist_transfer_square.md):
  A. D(t)=t^6-30t^4-24t^2-1 mod 11 at t=0..10 equals [10,1,4,7,2,3,3,2,7,4,1]; the 11-adic subgroup of
     <P> mod 11 (J: y^2=z^3-2z^2+2z, P=(1,1)) and the residues t=1-z in {inf,0,9}.
  B. G = a^6-30a^4q^2-24a^2q^4-q^6 (doubling formula) and Res_t(D,G) by exact Sylvester/Bareiss;
     compared with the note's value and factorization (Miller-Rabin on each factor, product check).
  C. For each odd prime p in the note's table: gcd(D,G) over F_p is linear t-r with the stated r
     (after the note's convention), and Legendre symbols of y^2=(1-r)(1+r^2), gamma(t)=2t(1-t^2),
     gamma(t(2Q)) as tabulated.
  D. p=229: ord(P)=36 and the list z(nP), n=1..18; 1-r=53 absent.  p=609613: ord(P)=304516,
     [152258]P=(140491,0), [4]P=(309381,606339), [42950]P=(508622,603262).
  E. Orders of P mod each prime 5..79 (excluding 2,3) as tabulated, and which of these primes divide
     some F_n, i.e. D has a root t=1-z at a nonidentity point of <P> mod p (note: only 23).
It does NOT check: irreducibility of D over Q, canonical-height/Neron-Tate arguments, the 2-isogeny
descent exclusion of 1386618529213 (only the Legendre symbol quoted there), 23-adic equidistribution,
any Fourier/mean/Laplace-product statement, or any numerical (floating-point) value.
Evidence from Claude only, not a human check and not a Certified result.
"""
import sys

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

# ---- polynomial helpers (low->high integer lists)
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def pneg(a): return [-x for x in a]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def ppow(a,k):
    r=[1]
    for _ in range(k): r=pmul(r,a)
    return r
def pscale(a,c): return [c*x for x in a]
def trim(a):
    a=a[:]
    while a and a[-1]==0: a.pop()
    return a

D = [-1,0,-24,0,-30,0,1]
z = [1,-1]                                  # z = 1-t
z2 = pmul(z,z)
q = pscale(pmul(z, padd(padd(z2, pscale(z,-2)), [2])), 4)   # 4z(z^2-2z+2)
w = ppow(padd(z2,[-2]),2)                    # (z^2-2)^2
a = padd(q, pneg(w))
G = trim(padd(padd(padd(ppow(a,6), pscale(pmul(ppow(a,4),pmul(q,q)),-30)),
                   pscale(pmul(ppow(a,2),ppow(q,4)),-24)), pneg(ppow(q,6))))

def sylvester(a_hi, b_hi):
    m,n=len(a_hi)-1,len(b_hi)-1; N=m+n
    M=[[0]*N for _ in range(N)]
    for i in range(n):
        for j,c in enumerate(a_hi): M[i][i+j]=c
    for i in range(m):
        for j,c in enumerate(b_hi): M[n+i][i+j]=c
    return M
def bareiss(M):
    M=[r[:] for r in M]; n=len(M); sign=1; prev=1
    for k in range(n-1):
        if M[k][k]==0:
            s=next((r for r in range(k+1,n) if M[r][k]!=0),None)
            if s is None: return 0
            M[k],M[s]=M[s],M[k]; sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev=M[k][k]
    return sign*M[n-1][n-1]

ok_all = True
def report(name, cond, extra=""):
    global ok_all
    ok_all = ok_all and cond
    print(f"[{'OK' if cond else 'FAIL'}] {name} {extra}")

# ---- elliptic curve J: y^2 = z^3 - 2 z^2 + 2 z  over F_p
def ec_add(P1,P2,p):
    if P1 is None: return P2
    if P2 is None: return P1
    x1,y1=P1; x2,y2=P2
    if x1==x2 and (y1+y2)%p==0: return None
    if P1==P2: lam=(3*x1*x1-4*x1+2)*pow(2*y1,-1,p)%p
    else: lam=(y2-y1)*pow(x2-x1,-1,p)%p
    x3=(lam*lam+2-x1-x2)%p
    return (x3,(lam*(x1-x3)-y1)%p)
def mul(k,P1,p):
    R=None; B=P1
    while k:
        if k&1: R=ec_add(R,B,p)
        B=ec_add(B,B,p); k>>=1
    return R
def order_and_multiples(p):
    P1=(1,1); pts=[]; R=P1; 
    while R is not None:
        pts.append(R); R=ec_add(R,P1,p)
    return len(pts)+1, pts   # order, [P,2P,...,(ord-1)P]
def Dmod(t,p): return (t**6-30*t**4-24*t**2-1)%p

# ---- A
vals=[Dmod(t,11) for t in range(11)]
report("A D mod 11 values", vals==[10,1,4,7,2,3,3,2,7,4,1], str(vals))
o,pts=order_and_multiples(11)
report("A ord(P) mod 11 = 5", o==5)
print("   <P> mod 11:", pts, " t=1-z residues:", sorted({(1-x)%11 for x,_ in pts}))
report("A subgroup coordinates (1,1),(3,9),(3,2),(1,10)", pts==[(1,1),(3,9),(3,2),(1,10)])
report("A t residues {0,9} plus infinity (identity)", sorted({(1-x)%11 for x,_ in pts})==[0,9])

# ---- B
res = bareiss(sylvester(G[::-1], D[::-1]))
note_res = 62797644024401756790605084920608973921437531450884055105536
fac = [(2,36),(19,1),(229,1),(797,1),(7351,1),(12113,1),(363773,1),(609613,1),(9624457993,1),(1386618529213,1)]
prod=1
for pr,e in fac: prod*=pr**e
print("   deg G =", len(G)-1, "; Res(D,G) =", res)
report("B |Res(D,G)| equals note value", abs(res)==note_res)
report("B note factorization multiplies to note value", prod==note_res)
report("B all factors prime", all(is_prime(pr) for pr,_ in fac))

# ---- C : gcd over F_p
def trimp(a,p):
    a=[x%p for x in a]
    while a and a[-1]==0: a.pop()
    return a
def pmodp(a,b,p):
    a=trimp(a,p); inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        c=a[-1]*inv%p; s=len(a)-len(b)
        for i,y in enumerate(b): a[s+i]=(a[s+i]-c*y)%p
        a=trimp(a,p)
    return a
def gcdp(a,b,p):
    a=trimp(a,p); b=trimp(b,p)
    while b: a,b=b,pmodp(a,b,p)
    inv=pow(a[-1],-1,p); return [x*inv%p for x in a]
def leg(x,p):
    x%=p
    if x==0: return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1
table = {19:(2,-1,1,1),229:(177,1,1,1),797:(579,-1,-1,-1),7351:(3057,-1,-1,-1),12113:(7804,1,-1,1),
         363773:(601,1,-1,-1),609613:(100992,1,1,1),9624457993:(2327185928,1,1,-1),1386618529213:(70179983667,1,1,1)}
for p,(r_note,l1,l2,l3) in table.items():
    g=gcdp(D,G,p)
    lin = len(g)==2
    r = (-g[0])%p if lin else None
    x=(1-r_note)%p
    x2=(x*x-2)**2*pow(4*x*(x*x-2*x+2),-1,p)%p
    got=(leg((1-r_note)*(1+r_note*r_note),p), leg(2*r_note*(1-r_note**2),p), leg(2*(1-x2)*(1-(1-x2)**2),p))
    report(f"C p={p}: gcd linear, r={r_note}", lin and r==r_note and got==(l1,l2,l3), f"gcd root={r} symbols={got} note={(l1,l2,l3)}")
report("C 1-r mod 1386618529213 nonresidue (descent exclusion input)", leg(1-70179983667,1386618529213)==-1)

# ---- D
o,pts=order_and_multiples(229)
zs=[x for x,_ in pts[:18]]
note_zs=[1,172,209,169,36,103,56,159,129,184,192,203,16,134,228,97,121,108]
report("D p=229 ord(P)=36 and z(nP) n=1..18", o==36 and zs==note_zs)
report("D p=229: 1-r=53 absent from <P> x-values", 53 not in {x for x,_ in pts})
p=609613
report("D p=609613 ord(P)=304516=4*76129", mul(304516,(1,1),p) is None and is_prime(76129) and
       all(mul(304516//f,(1,1),p) is not None for f in (2,76129)))
report("D [152258]P=(140491,0)", mul(152258,(1,1),p)==(140491,0))
report("D [4]P=(309381,606339)", mul(4,(1,1),p)==(309381,606339))
report("D [42950]P=(508622,603262)", mul(42950,(1,1),p)==(508622,603262))
report("D r=100992 lifts to x=1-r=508622 mod p", (1-100992)%p==508622)

# ---- E
note_ord={5:4,7:6,11:5,13:8,17:5,19:11,23:10,29:12,31:8,37:24,41:6,43:25,47:7,53:8,59:37,61:32,67:39,71:30,73:15,79:22}
got_ord={}; dividing=[]
for p in note_ord:
    o,pts=order_and_multiples(p); got_ord[p]=o
    hit=[n+1 for n,(x,_) in enumerate(pts) if Dmod((1-x)%p,p)==0]
    if hit: dividing.append((p,hit))
report("E orders of P for p=5..79", got_ord==note_ord, "" if got_ord==note_ord else str({k:(got_ord[k],note_ord[k]) for k in note_ord if got_ord[k]!=note_ord[k]}))
print("   primes<83 with D(t(nP))=0 mod p for some n:", dividing)
report("E only 23, at n=2,8 mod 10", [p for p,_ in dividing]==[23] and dividing[0][1]==[2,8])
t23=[(1-x)%23 for x,_ in order_and_multiples(23)[1]]
print("   t mod 23 at n=2,8:", t23[1], t23[7], " D'(18) mod 23 =", (6*18**5-120*18**3-48*18)%23)

print("ALL OK" if ok_all else "SOME CHECKS FAILED")
sys.exit(0 if ok_all else 1)
