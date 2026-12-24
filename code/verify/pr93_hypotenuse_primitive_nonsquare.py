"""Exact finite replay of fixed-cofactor primitive hypotenuse extraction.
Python 3 + SymPy; no large-factorization or primality assertions.
Not CI-wired. Run from any directory.
"""
from math import gcd,isqrt
from fractions import Fraction
from sympy import divisors,mobius,primerange

def eds(N,w,norm=False):
    for n in range(5,N+1):
        m=n//2
        if norm:
            a=(8*w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if m%2==0 else w[m+2]*w[m]**3-8*w[m-1]*w[m+1]**3) if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)
        else:
            a=w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2
        w.append(a)
    return w
N=105;w=eds(2*N,[0,1,2,3,-20]);g=eds(2*N,[0,1,1,1,-2],True)
H={}
for n in range(1,N+1,2):
    den=2*abs(g[2*n]);num=abs(w[2*n]);assert num%den==0
    H[n]=num//den;assert H[n]%16==n*n%16
assert H[1]==1

def core(m):
    z=Fraction(1)
    for d in divisors(m):z*=Fraction(H[d])**int(mobius(m//d))
    assert z.denominator==1
    c=z.numerator
    while (v:=gcd(c,m))>1:c//=v
    return c

rows=[]
for a in (1,3,5,7,9,15):
    for q in primerange(max(5,a+1),N//a+1):
        q=int(q)
        if H[a]%q==0:continue
        m=a*q;c=core(m)
        z=Fraction(1)
        for d in divisors(a):z*=Fraction(H[q*d],H[d])**int(mobius(a//d))
        assert z==c
        assert c%16==(q*q%16 if a==1 else 1)
        assert isqrt(c)**2!=c,(a,q)
        rows.append((a,q,c.bit_length(),c%16))
print('packet cases',len(rows),'all nonsquare, extraction and mod16 PASS')
for a in sorted({r[0] for r in rows}):
    print('a',a,'q values',[r[1] for r in rows if r[0]==a])
for i,(a,q,*_) in enumerate(rows):
    for b,p,*_ in rows[:i]:
        if a*q!=b*p:assert gcd(core(a*q),core(b*p))==1
print('pairwise coprimality PASS')
for m in (3,5,7,9,11):
    print('m',m,'primitive H',core(m))
