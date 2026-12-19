#!/usr/bin/env python3
"""Exact replay of the unweighted adjacent split-cubic parity reduction.

Uses the original-root replay helper and archived factors, no new
factorization. The proof of the reduction is in
notes/horizontal_split_cubic_unweighted_progressions.md.
Standard library mode: python scripts/verify_horizontal_split_character_progression.py --stdlib-only
Archived prime factors are premises in this mode; see helper docstring.
Measured runtime under 1 s in stdlib mode.
"""
from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
import json
from verify_horizontal_original_sign_replay import add, F, jac, signs, S2, primality_scope

p = 23

def add_mod(R, P):
    if R is None:
        return P
    x,y = R
    z,w = P
    if x == z and (y+w)%p == 0:
        return None
    m = ((3*x*x-4*x+2)*pow(2*y,-1,p) if x==z
         else (w-y)*pow(z-x,-1,p))%p
    X = (m*m+2-x-z)%p
    return X,(m*(x-X)-y)%p

def main():
    print(primality_scope())
    R = None
    table = {}
    print('m mod 10, point mod 23, F(t) class, (F/23), C_m')
    for m in range(1,11):
        R = add_mod(R,(1,1))
        f = 1 if R is None else F(Q((1-R[0])%p))%p
        ch = jac(f,p)
        table[m%10] = (-1)**m*ch
        print(m%10,R,f,ch,table[m%10])
        assert (R is None) == (m==10)
    assert table == {0:1,1:1,2:0,3:-1,4:-1,5:1,6:-1,7:-1,8:0,9:1}
    data = json.loads((Path(__file__).resolve().parents[1]/
                       'data/factorizations.json').read_text())
    rows = {r['n']:r for r in data['entries']
            if r['orbit']=='nP' and r['status']=='complete'}
    Z = {}
    W = {}
    R = None
    count = 0
    for m in range(1,36):
        R = add(R,(Q(1),Q(1)))
        if m == 1:
            continue
        t = 1-R[0]
        u,v=t.numerator,t.denominator
        f=F(t)
        assert gcd(f,6)==1
        assert jac(f,23)*(-1)**m == table[m%10]
        if f%23==0:
            continue
        N=abs(f)
        d=gcd(gcd(v*v-u*u,2*u*v),v*v+u*u)
        a,b,c=(v*v-u*u)//d,2*u*v//d,(v*v+u*u)//d
        a9,b9=a*pow(c,-1,9)%9,b*pow(c,-1,9)%9
        a16,b16=a*pow(c,-1,16)%16,b*pow(c,-1,16)%16
        w2=-1 if (a16,b16) in S2 else 1
        w3=-1 if (a9,b9)==(3,8) else 1
        f_local=-w2*w3*jac(2,c)
        eps=f_local*jac(a*b,N)
        assert eps==(1 if m%6 in (0,1,5) else -1)
        C=eps*jac(69,N)
        assert C==table[m%10]==f_local*jac(-414*u*v,N)
        count+=1
        if m in rows:
            W[m]=signs(t,rows[m])[0]
            ps=list(map(int,rows[m]['primes']))
            # Archived complete values tested here are squarefree (b_m=0).
            Z[m]=(-1)**sum(jac(69,q)==1 for q in ps)
            assert W[m]==C*Z[m]
            print('archived m, C, Z, W:',m,C,Z[m],W[m])
    print('Exact character checks:',count)
    print('First-branch archived adjacent comparisons:')
    for m in sorted(Z):
        if m+1 in Z:
            cp=table[m%10]*table[(m+1)%10]
            zp=Z[m]*Z[m+1]
            print(m,'C pair',cp,'Z pair',zp,'W pair',W[m]*W[m+1])
            assert W[m]*W[m+1]==cp*zp
    assert Z[5]*Z[6]==1 and table[5]*table[6]==-1
    print('PASS')

if __name__ == '__main__':
    main()
