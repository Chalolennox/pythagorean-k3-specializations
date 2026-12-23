"""Independent stdlib re-check of notes/untwisted_256.csv (PR #93).
Written by Claude (a language model), independent of the PR author's
scripts/verify_untwisted_256.py (which needs cypari2). No human has checked it.
Runtime: under 1 second in pure Python (stdlib only, exact integer arithmetic).

Checks, for each of the 256 rows (side,offset,p,m,t) of the CSV:
  * p and m prime (deterministic Miller-Rabin), p = 3 mod 8, 1050000<=p<=2060000,
    128 < m < 1050000, p and m all distinct across rows and p != any m.
  * the 256 (side,offset) slots are exactly {0,1} x {0..127}.
  * P=(1,1) lies on E: y^2 = x^3 - 2x^2 + 2x; mP = infinity; hence ord(P)=m;
    #E(F_p) = 2m (rigorous: Hasse + ord(P)=m + the single 2-torsion point (0,0)).
  * D(t)=t^6-30t^4-24t^2-1 vanishes at t mod p; D has exactly ONE root t' mod p
    with (1-t')(1+t'^2) a nonzero square (all roots of D mod p found exactly via gcd(x^p-x, D) and Cantor-Zassenhaus splitting), D'(t) != 0 mod p.
  * Q=(1-t, y), y^2=x^3-2x^2+2x, y!=0; mQ is infinity iff side==0 and equals
    T=(0,0) iff side==1 (side == [1-t is a non-residue]).
  * x(hP) != x(2Q) for 1<=h<128.
  * (m-1)P != -P modulo p^2 (affine formulas, all denominators units).
It does NOT check the proofs in the note (formal-group argument, Part (2)),
does not re-derive the search, and is not a Certified result.
"""
import random, sys
from pathlib import Path

def is_prime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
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

def add(Pt,Qt,p):
    if Pt is None: return Qt
    if Qt is None: return Pt
    x1,y1=Pt; x2,y2=Qt
    if x1==x2:
        if (y1+y2)%p==0: return None
        lam=(3*x1*x1-4*x1+2)*pow(2*y1,-1,p)%p
    else:
        lam=(y2-y1)*pow(x2-x1,-1,p)%p
    x3=(lam*lam+2-x1-x2)%p
    return x3,(lam*(x1-x3)-y1)%p

def mul(n,Pt,p):
    R=None
    while n:
        if n&1: R=add(R,Pt,p)
        Pt=add(Pt,Pt,p); n>>=1
    return R

def pmul(a,b,f,p):  # polys as lists low->high, mod monic f
    r=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b): r[i+j]=(r[i+j]+u*v)%p
    return pmod(r,f,p)
def pmod(a,f,p):
    a=a[:]; df=len(f)-1
    while len(a)-1>=df and a:
        c=a[-1]
        if c:
            s=len(a)-1-df
            for i,v in enumerate(f): a[s+i]=(a[s+i]-c*v)%p
        a.pop()
    while a and a[-1]==0: a.pop()
    return a
def pgcd(a,b,p):
    while b:
        b,a=pmod(a,b,p) if len(b)>1 else [],b
        if len(b)==0 and False: pass
    return a
def pgcd2(a,b,p):
    while b:
        inv=pow(b[-1],-1,p); bm=[c*inv%p for c in b]
        a,b=bm,pmod(a,bm,p)
    inv=pow(a[-1],-1,p); return [c*inv%p for c in a]

D=[-1%1,0,-24,0,-30,0,1]  # t^6-30t^4-24t^2-1 low->high
D=[-1,0,-24,0,-30,0,1]
def roots(p):
    f=[c%p for c in D]
    # x^p mod f
    r=[1]; base=[0,1]; e=p
    while e:
        if e&1: r=pmul(r,base,f,p)
        base=pmul(base,base,f,p); e>>=1
    xp=r+[0]*(2-len(r)) if len(r)<2 else r
    h=xp[:]+[0]*max(0,2-len(xp)); h[1]=(h[1]-1)%p
    while h and h[-1]==0: h.pop()
    g=pgcd2(f,h,p) if h else f
    # g = product of (x-r) over distinct roots, degree<=6: find roots by trial via splitting
    rs=[]
    def split(g):
        if len(g)==1: return
        if len(g)==2: rs.append((-g[0]*pow(g[1],-1,p))%p); return
        while True:
            a=random.randrange(p)
            e=(p-1)//2
            r=[1]; base=[a,1]
            while e:
                if e&1: r=pmul(r,base,g,p)
                base=pmul(base,base,g,p); e>>=1
            r=r+[0]*(1-len(r)) if not r else r
            r=r[:]; 
            if not r: r=[0]
            r[0]=(r[0]-1)%p
            while r and r[-1]==0: r.pop()
            if not r: continue
            d=pgcd2(g,r,p)
            if 1<len(d)<len(g):
                q=pdiv(g,d,p); split(d); split(q); return
    split(g)
    return sorted(rs)
def pdiv(a,b,p):
    a=a[:]; q=[0]*(len(a)-len(b)+1); inv=pow(b[-1],-1,p)
    for k in range(len(q)-1,-1,-1):
        c=a[k+len(b)-1]*inv%p; q[k]=c
        for i,v in enumerate(b): a[k+i]=(a[k+i]-c*v)%p
    return q

def leg(a,p): return pow(a%p,(p-1)//2,p)

def affine_p2(n,p):
    M=p*p
    if n==1: return 1,1
    x,y=affine_p2(n//2,p)
    s=(3*x*x-4*x+2)*pow(2*y,-1,M)%M
    a=(s*s+2-2*x)%M; b=(s*(x-a)-y)%M
    if n%2==0: return a,b
    s=(b-1)*pow(a-1,-1,M)%M
    x=(s*s+1-a)%M
    return x,(s*(1-x)-1)%M

def main():
    path=Path(__file__).resolve().parents[2]/'notes/untwisted_256.csv'
    rows=[tuple(map(int,l.split(','))) for l in path.read_text().splitlines()[1:]]
    assert len(rows)==256
    assert {(s,o) for s,o,_,_,_ in rows}=={(i,j) for i in (0,1) for j in range(128)}
    ps=[r[2] for r in rows]; ms=[r[3] for r in rows]
    assert len(set(ps))==256 and len(set(ms))==256 and not set(ps)&set(ms)
    for side,off,p,m,t in rows:
        assert is_prime(p) and p%8==3 and 1050000<=p<=2060000
        assert is_prime(m) and 128<m<1050000
        assert (1*1)%p==(1-2+2)%p
        P=(1,1)
        assert mul(m,P,p) is None
        # N multiple of m (ord P=m), even (point (0,0)), |N-p-1|<=2sqrt p < m  => N=2m
        # N is a multiple of m, even, in the Hasse interval; so N=2m iff m and 3m are outside it
        h=2*p**0.5
        assert abs(2*m-(p+1))<=h and abs(m-(p+1))>h and abs(3*m-(p+1))>h
        rs=roots(p)
        assert all(pow(r,6,p)-30*pow(r,4,p)-24*r*r-1==0 or (pow(r,6,p)-30*pow(r,4,p)-24*r*r-1)%p==0 for r in rs)
        good=[r for r in rs if leg((1-r)*(1+r*r),p)==1]
        assert good==[t%p], (p,good,t)
        assert (6*t**5-120*t**3-48*t)%p!=0
        x=(1-t)%p; rhs=(x**3-2*x*x+2*x)%p
        y=pow(rhs,(p+1)//4,p); assert y*y%p==rhs and y!=0
        Q=(x,y)
        assert (leg(1-t,p)==p-1)==bool(side)
        mQ=mul(m,Q,p)
        if side==0: assert mQ is None
        else: assert mQ==(0,0)
        tx=mul(2,Q,p)[0]
        R=P
        for h in range(1,128):
            assert R[0]!=tx
            R=add(R,P,p)
        assert affine_p2(m-1,p)!=(1,p*p-1)
    print('PASS: 256 rows; primes<=',max(ps),'; all stdlib checks passed')
main()
