#!/usr/bin/env python3
"""Cubic norm/discriminant bridge: exact local witnesses and archive coverage.
Uses stdlib and archived jacobi_parity_control / reflection_higher_index helpers.
Counts coverage of distinct accessible classes, not an unrestricted parity law.
"""
import argparse, hashlib, math, zipfile
from collections import defaultdict
from fractions import Fraction
from reflection_higher_index import add, chi
from jacobi_parity_control import modF, dval


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('archive');args=ap.parse_args()
    a,b,c=-30,-24,-1
    disc=a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c
    assert disc==3**9*23
    print('cubic discriminant',disc,'squareclass',69)
    for p,r in ((3,3),(23,10)):
        Q=None; table=[]
        for n in range(1,r+1):
            Q=add(Q,(1,1),p)
            assert (Q is None)==(n==r)
            table.append(1 if Q is None else chi(dval((1-Q[0])%p,p),p))
        print('local signed sextic symbols mod',p,'period',r,'residues 0..r-1',table[-1:]+table[:-1])
    _,t=modF(23,2); ds=[dval(t(n),23**2)//23 for n in (2,12,22)]
    assert ds==[7,20,10] and (ds[2]-2*ds[1]+ds[0])%23==0
    print('p23 first lift n=2,12,22 normalized digits',ds,'unit slope',(ds[1]-ds[0])%23)
    # Lift the same root indefinitely in principle; check first five levels.
    h=2
    for e in range(1,6):
        _,t=modF(23,e+1)
        digits=[dval(t(h+10*23**(e-1)*j),23**(e+1))//23**e for j in range(23)]
        assert sorted(digits)==list(range(23))
        js=[next(j for j,v in enumerate(digits) if chi(v,23)==sgn) for sgn in (1,-1)]
        print('valuation',e,'root class',h,'modulus',10*23**(e-1),'opposite units',[(h+10*23**(e-1)*j,digits[j]) for j in js])
        h+=10*23**(e-1)*digits.index(0)
    # Exact rational orbit checks without factoring any N_n: reciprocity on N_n/23^e.
    from sympy import jacobi_symbol
    def qadd(A,B):
        if A is None:return B
        if B is None:return A
        x,y=A;u,v=B
        if x==u:
            if y+v==0:return None
            s=(3*x*x-4*x+2)/(2*y)
        else:s=(v-y)/(u-x)
        w=s*s+2-x-u
        return w,s*(x-w)-y
    Q=None;P=(Fraction(1),Fraction(1));counts=defaultdict(int)
    for n in range(1,41):
        Q=qadd(Q,P);t=1-Q[0];u,v=t.numerator,t.denominator
        F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
        assert math.gcd(F,6)==1
        e=0;F0=F
        while F0%23==0:F0//=23;e+=1
        sign=int(jacobi_symbol(69,abs(F0)))*(-1)**e
        assert sign==chi(F,3)*chi(F0,23)
        counts[(e,sign)]+=1
    print('PASS exact reciprocity n=1..40',sorted(counts.items()))
    rows=[];seen=set()
    with zipfile.ZipFile(args.archive) as z:
        assert z.testzip() is None
        manifest=[l.split() for l in z.read('SHA256SUMS.txt').decode().splitlines() if l.strip()]
        for sha,name in manifest:
            raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==sha
            if not name.startswith('parity_hits_'):continue
            for l in raw.splitlines():
                p,r,ne,*s=map(int,l.split());nj=s[ne];E=set(s[:ne]);J=set(s[ne+1:]);assert len(E)==ne and len(J)==nj and not E&J and p not in seen
                seen.add(p);rows.append((p,r,ne,nj,chi(69,p)))
    print('PASS archive',len(manifest),'hashes',len(seen),'active primes')
    for L,B in ((0,200000),(0,1000000),(0,5000000),(0,30000000),(200000,30000000),(1000000,30000000),(10000000,30000000)):
        s=[x for x in rows if L<x[0]<=B];total=math.fsum((e+j)/r for p,r,e,j,c in s)
        print('window',L,B,'total',f'{total:.12f}')
        for c in (-1,0,1):
            a=[x for x in s if x[4]==c];E=math.fsum(e/r for p,r,e,j,c in a);J=math.fsum(j/r for p,r,e,j,c in a)
            print('class',c,'primes',len(a),'E',f'{E:.12f}','J',f'{J:.12f}','total share',f'{(E+J)/total:.9f}','signed',f'{J-E:.12f}')
    print('PASS finite diagnostic; discriminant component exact, residual split-cubic parity open')

if __name__=='__main__':main()
