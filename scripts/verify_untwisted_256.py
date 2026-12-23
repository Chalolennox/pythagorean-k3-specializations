"""Certify 256 independently switchable q=1 correction bits. Python and cypari2.
The certificate needs no orbit index realizing an individual residue.
"""
from cypari2 import Pari
from collections import Counter
from pathlib import Path
from sys import argv
pari=Pari()
W=128
lo,hi=1050000,2060000

def affine(n,p):
    # Only called for 1 <= n < m (the prime order of P mod p).
    if n==1:
        return 1,1
    x,y=affine(n//2,p)
    M=p*p
    slope=(3*x*x-4*x+2)*pow(2*y,-1,M)%M
    a=(slope*slope+2-2*x)%M
    b=(slope*(x-a)-y)%M
    if n%2==0:
        return a,b
    slope=(b-1)*pow(a-1,-1,M)%M
    x=(slope*slope+1-a)%M
    return x,(slope*(1-x)-1)%M

def certify(p,m,t,side):
    assert pari(p).isprime() and p%4==3 and lo<=p<=hi
    assert pari(m).isprime() and W<m<lo
    E=pari.ellinit([0,-2,0,2,0],p)
    P=[1,1]
    assert E.ellcard()==2*m and len(E.ellmul(P,m))==1
    assert affine(m-1,p)!=(1,p*p-1)
    assert (6*t**5-120*t**3-48*t)%p
    assert roots(p)==[t]
    x=1-pari.Mod(t,p)
    y=(x**3-2*x*x+2*x).sqrt()
    assert (t**6-30*t**4-24*t*t-1)%p==0
    assert y!=0 and int(x.lift().kronecker(p)==-1)==side
    assert pari(2).kronecker(p)==-1
    Q=[x,y]
    assert (len(E.ellmul(Q,m))!=1)==bool(side)
    target=E.ellmul(Q,2)[0]
    R=P
    for j in range(1,W):
        if R[0]==target:
            return False
        R=E.elladd(R,P)
    return True

def roots(p):
    return [int(t) for t in pari.polrootsmod('x^6-30*x^4-24*x^2-1',p)
            if ((1-t)*(1+t*t)).lift().kronecker(p)==1]

def search():
    used=set()
    count=Counter()
    for pp in pari.primes([lo,hi]):
        p=int(pp)
        if p%8!=3:
            continue
        E=pari.ellinit([0,-2,0,2,0],p)
        m=int(E.ellcard())//2
        if m>=lo or m in used or not pari(m).isprime() or len(E.ellmul([1,1],m))!=1:
            continue
        ts=roots(p)
        if len(ts)!=1:
            continue
        t=ts[0]
        side=int(pari(1-t).kronecker(p)==-1)
        if count[side]>=W or not certify(p,m,t,side):
            continue
        used.add(m)
        print(side,count[side],p,m,t,sep=',')
        count[side]+=1
        if len(used)==2*W:
            break
    assert count[0]==count[1]==W
def replay():
    path=Path(__file__).resolve().parents[1]/'notes/untwisted_256.csv'
    slots=set()
    orders=set()
    primes=set()
    for line in path.read_text().splitlines()[1:]:
        side,offset,p,m,t=map(int,line.split(','))
        assert (side,offset) not in slots and p not in primes and m not in orders
        assert certify(p,m,t,side)
        slots.add((side,offset))
        orders.add(m)
        primes.add(p)
    assert slots=={(i,j) for i in (0,1) for j in range(W)}
    assert not orders & primes and max(primes)==1835027
    print('PASS',len(slots),'slots, max prime',max(primes))

if __name__=='__main__':
    if '--search' in argv:
        print('branch,offset,p,m,t')
        search()
    else:
        replay()
