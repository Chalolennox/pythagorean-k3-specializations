"""Twin-prime divisors at twelve consecutive odd indices on J, P=(1,1).

Run with Python 3.10+ and SymPy. No factorization of any orbit sextic.
The finite checks certify congruence classes. For each class intersect
with an open interval of real phases using irrational rotation. The
statement about the remaining signs is conditional on eventual W=-1.
The indices n and n+2 need not themselves be primes.
"""
from math import gcd, lcm, isqrt
from itertools import product
from sympy import symbols, Poly, resultant, isprime
if not __debug__:
    raise RuntimeError('Run with assertions enabled')
from orbit_local import choices, xcoord, combine

def F(t):
    return t**6-30*t**4-24*t**2-1

def sextic(i,m):
    x,v=xcoord(i,m)
    if gcd(v,m)!=1: return None,None
    t=(1-x*pow(v,-1,m))%m
    return F(t)%m,2*t*(1-t*t)%m

def check_gap():
    # Biquadratic addition with x(2P)=1/4. Monicity excludes an
    # infinite x-coordinate at any prime dividing the sextic.
    x,y=symbols('x y')
    B=(4*x-1)**2*y**2-2*((4*x+1)*(x+8)-16*x)*y+(x-8)**2
    G=resultant(F(1-y),B,y)
    R=resultant(F(1-x),G,x)
    big=2325076196570957
    assert R==2**42*3**27*47**2*947**2*18637*36997**2*big**2
    for p,r in [(47,7),(947,467),(18637,9368),(36997,18336)]:
        assert isprime(p) and xcoord(r,p)[1]==0
        assert all(sextic(i,p)[0]!=0 for i in range(1,r,2))
    assert isprime(big)
    D=Poly(F(1-x),x,modulus=big).gcd(Poly(G,x,modulus=big))
    assert D.degree()==2 and D.is_irreducible
    print("Adjacent odd sextics have disjoint support above 3.")

def lifted(p,r,h,label,k):
    assert isprime(p) and xcoord(r,p)[1]==0
    a,e=sextic(h,p*p)
    assert a%p==0 and pow(e,(p-1)//2,p)==(1 if label=='A' else p-1)
    for j in range(0,24,2):
        if j!=k:
            assert sextic((h+j-k)%r,p)[0]!=0
    # Demand F(t) = p mod p^2. Verify the lift by direct evaluation.
    b=sextic(h+r,p*p)[0]
    delta=(b-a)//p
    w=h+r*((1-a//p)*pow(delta,-1,p)%p)
    assert sextic(w,p*p)[0]==p
    # [r]P lies in the kernel of reduction. Multiplication by p
    # puts it in the kernel modulo p^2 by the formal group law.
    assert xcoord(r*p,p*p)[1]==0
    return (w-k)%(r*p),r*p

def check_neutral():
    # omega=I/(2(I+J)), after substituting x=s^(-2) in the
    # real integral and inverting s on (1,infinity). Integrate
    # (1-2s^2+2s^4)^(-1/2) and (2-2s^2+s^4)^(-1/2) on [0,1].
    # Bound each polynomial term separately on every mesh interval.
    N,S=2000,10**10
    def bounds(a,b,c):
        lo=hi=0
        for i in range(N):
            low=a*N**4-b*(i+1)**2*N**2+c*i**4
            high=a*N**4-b*i**2*N**2+c*(i+1)**4
            assert low>0
            lo+=isqrt(S*S*N**4//high)
            hi+=isqrt(S*S*N**4//low)+1
        return lo,hi
    il,ih=bounds(1,2,2)
    jl,jh=bounds(2,2,1)
    assert 1000*il>294*2*(il+jh) and 1000*ih<297*2*(ih+jl)
    # a=1/2-omega, 0.203<a<0.206. x=2 at a and x=1/4 at 2a.
    # U>0 requires phase in (a,1-a), step -2a mod 1. Two
    # successive hits require phase >3a. Three require 6a<1.
    assert 6*203>1000
    # With phase .640 to .650, both distances lie in (a,2a).
    assert 206<1000-650<1000-640<406
    assert 206<640-412<650-406<406
    # Thus -1<t<3/4 at both positions. F<0, U>0, H<0 since
    # X=144-12t/(1-t^2)>120 and d=X^3+4AX-8B>0.
    # On odd n, u=0 and v=1 mod 4. Then F,U,H are 3,1,3 mod 4.
    # The final two inert signs split off the 3-adic parity of H.
    octic=(46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665)
    assert xcoord(3,3)[1]==0
    for i,e in [(17,2),(19,4)]:
        x,v=xcoord(i,3**6)
        u=v-x
        h=sum(c*u**(8-j)*v**j for j,c in enumerate(octic))
        assert h%3**e==0 and h%3**(e+1)!=0
    print("Two neutral states recur at gap two. Three are impossible.")

def verify():
    assert len(choices)==12
    assert len(set(p for row in choices for p in (row[0],row[4])))==24
    rows=[]
    for j,(s,r,x,c,q,d,y,z) in enumerate(choices):
        k=2*j
        assert abs(s-q)==2 and s%4==1 and q%4==3
        b,m=lifted(s,r,x,c,k)
        options={}
        for h,label in [(y,'A'),(z,'I')]:
            # Two eligible or zero eligible gives +, exactly one gives -.
            sign='+' if c==label else '-'
            options[sign]=combine(b,m,*lifted(q,d,h,label,k))
        assert len(options)==2
        rows.append(options)
    words={}
    moduli=set()
    for word in product('+-',repeat=12):
        b,m=17,2*3**6
        for row,t in zip(rows,word):
            b,m=combine(b,m,*row[t])
        assert 0<=b<m and gcd(b*(b+2),m)==1
        assert all(b%d==c for row,t in zip(rows,word) for c,d in [row[t]])
        words[b]=''.join(word)
        moduli.add(m)
    assert len(moduli)==1 and len(words)==4096
    assert len(set(words.values()))==4096
    print("4096 classes, common modulus",m)
    print("Each pair divides its assigned sextic once, all other slots avoided.")
    print("For each assigned p, F(t) = p mod p^2 in every class.")
    print("Both n and n+2 are coprime to the common modulus.")
    for u in product('+-',repeat=2):
        b,m=17,2*3**6
        for row,t in zip(rows,u): b,m=combine(b,m,*row[t])
        print(''.join(u),b,'mod',m)

if __name__=='__main__':
    check_neutral()
    check_gap()
    verify()
