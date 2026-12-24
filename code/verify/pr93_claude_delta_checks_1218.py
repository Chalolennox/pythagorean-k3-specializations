#!/usr/bin/env python3
"""Independent exact re-checks for the 18 Dec 2026 notes on PR #93.

Written by Claude (a language model), independent of the PR author's scripts.
No human has checked this script or its output. stdlib only, exact integer /
Fraction arithmetic, no floating point claims. Runtime: under 1 second (measured 0.25 s).

CHECKS (and nothing more):
 A. resultant(D,1+t)=-54; Sylvester resultant(D,H) and its stated factorisation
    (notes/selective_ramification_gap2_resultant_obstruction.md);
    G from D and resultant(D,G) factorisation
    (notes/torsion_coordinate_horizontal_resultant.md).
 B. adjacent_nodal_cross_character_example.md: factorisations, Legendre pairs.
 C. sextic_odd_order_doubling_counterexample.md: p=8849 witness.
 D. sextic_joint_character_cyclic_scan_3000.md: re-run of the scan, table printed
    next to the note's table (columns defined in my own reading, see below).
 E. nodal_joint_four_position_inert_escape.md: the 12 listed masses sum to 1 and
    the stated minimum-over-c tail masses follow from them.
DOES NOT CHECK: the three 263-498-bit bivariate resultants, real endpoints
a,b (floating point inherited), H=3 mod 4, the 3-adic mask, genus counts,
any root-number statement. It is evidence from Claude, not a Certified result.
"""
from fractions import Fraction
from itertools import product

def det(M):
    n=len(M); M=[[Fraction(x) for x in r] for r in M]; d=Fraction(1)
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

def res(a,b):  # coefficient lists, highest degree first
    m=len(a)-1; n=len(b)-1; N=m+n; S=[]
    for i in range(n): S.append([0]*i+a+[0]*(N-m-1-i))
    for i in range(m): S.append([0]*i+b+[0]*(N-n-1-i))
    return det(S)

def is_prime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True

def factor(n):
    n=abs(n); f={}; p=2
    while p*p<=n and p<10**7:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1 if p==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f

def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1

print("== A. resultants")
D=[1,0,-30,0,-24,0,-1]
print("D(-1) =",sum(c*(-1)**(6-i) for i,c in enumerate(D)),"(note: resultant(D,1+t)=-54)")
H=[46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]
r=res(D,H); print("res(D,H) =",r)
print(" note value matches:",r==16495818200862523668617040619300251576576)
print(" 2^8*3^42*767397887^2 =",2**8*3**42*767397887**2==abs(r)," 767397887 prime:",is_prime(767397887))
# G = sum c_i (t+1)^i (t-1)^(6-i), c_i coefficient of t^i
def pmul(a,b):
    o=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): o[i+j]+=x*y
    return o
def ppow(a,k):
    o=[1]
    for _ in range(k): o=pmul(o,a)
    return o
G=[0]*7
for i in range(7):
    c=D[6-i]
    term=pmul(ppow([1,1],i),ppow([1,-1],6-i))
    term=[0]*(7-len(term))+term
    G=[g+c*x for g,x in zip(G,term)]
print("G =",G,"(note: -54,0,54,64,54,0,-54)")
rg=res(D,G); print("res(D,G) =",rg,"factor:",factor(rg))
print(" 2^17*7*103*519521^2 matches:",2**17*7*103*519521**2==abs(rg),"519521 prime:",is_prime(519521))

print("== B. adjacent nodal example")
F2,F3=-97543,44442
print(" F2 factor",factor(F2)," F3 factor",factor(F3))
d2=Fraction(16125433152,8575); d3=Fraction(184185193,64)
print(" d2 num",factor(d2.numerator)," den",factor(d2.denominator))
print(" d3 num",factor(d3.numerator)," den",factor(d3.denominator),"184185193 prime:",is_prime(184185193))
def legq(q,p): return leg(q.numerator*pow(q.denominator,-1,p),p)
for p in (23,4241,823):
    print(" p=%d (d2/p,d3/p)=(%d,%d)"%(p,legq(d2,p),legq(d3,p)),"p prime:",is_prime(p))

print("== C/D. orbit scan on y^2=x^3-2x^2+2x, P=(1,1)")
def scan(p):
    """return (order, {t: [indices]}) for D(t)=0 hits, x finite."""
    hits={}
    X,Y=1,1; n=1
    while True:
        t=(1-X)%p
        if (((((t*t-30)*t*t-24)*t*t-1))%p)==0: hits.setdefault(t,[]).append(n)
        # add P
        if X==1:
            if Y%p==0: return n+1,hits
            s=(3*X*X-4*X+2)*pow(2*Y,-1,p)%p
        else:
            s=(1-Y)*pow(1-X,-1,p)%p   # slope between (X,Y) and P=(1,1)
        X3=(s*s+2-X-1)%p; Y3=(s*(X-X3)-Y)%p
        n+=1; X,Y=X3,Y3
        if X==1 and (Y-(-1))%p==0: return n+1,hits   # reached -P => next is infinity
def order_from(p):
    return scan(p)
# order: n counts index of current point; reaching -P at index n means order n+1
w=scan(8849); print(" p=8849 order:",w[0],"1 mod 4:",8849%4==1,"prime:",is_prime(8849))
for t,idx in w[1].items():
    if 1116 in idx: print(" t=%d at n=1116; leg(1-t)=%d leg(1+t^2)=%d"%(t,leg(1-t,8849),leg(1+t*t,8849)))
rows={}
for p in range(5,3000):
    if p==23 or not is_prime(p): continue
    order,hits=scan(p)
    key0=(leg(-1,p),leg(69,p))
    for t in range(p):
        if (((((t*t-30)*t*t-24)*t*t-1))%p)!=0: continue
        if not (leg(1-t,p)==1 and leg(1+t*t,p)==1): continue
        key=key0+(leg(t,p),)
        r=rows.setdefault(key,[0,0,0,0,0]); r[0]+=1
        if t in hits:
            r[1]+=1
            idx=hits[t]
            if order%2==1: r[2]+=1
            par={i%2 for i in idx}
            if order%2==1: par={0,1}   # adding the odd order switches parity
            if 0 in par: r[3]+=1
            if 1 in par: r[4]+=1
print(" key (leg(-1),leg(69),leg(t)) : necessary, actual, odd-order, even-idx, odd-idx")
for k in sorted(rows,reverse=True): print("  ",k,rows[k])

print("== E. masses")
m={"0001":".0717412698662","0011":".0717412698662","0101":".1490659565186251","0110":".1776059616382622","0111":".0051135324631126","1000":".0717412698662","1010":".1490659565186251","1011":".1109782242351751","1100":".0717412698662","1101":".1109782242351749","1110":".0051135324631127","1111":".0051135324631126"}
m={k:Fraction(v) for k,v in m.items()}
print(" sum of listed masses =",float(sum(m.values())),"(1 expected up to the 13-16 digit rounding of the inputs)")
for k in range(1,5):
    best=min(sum(v for s,v in m.items() if sum(a!=b for a,b in zip(s,c))>=k) for c in product("01",repeat=4) for c in ["".join(c)])
    print(" min_c mass(d>=%d) = %.15f"%(k,float(best)))
print(" missing configs:",[ "".join(s) for s in product("01",repeat=4) if "".join(s) not in m])
