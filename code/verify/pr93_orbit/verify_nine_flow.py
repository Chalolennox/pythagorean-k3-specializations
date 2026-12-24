"""Compact elliptic flow with two sign outputs, nP branch.
AI-assisted with ChatGPT (GPT-6). Python 3.10+, mpmath and SymPy.
The common-sign threshold is a finite sample fit. Archived primalities assumed.
"""
import csv
from fractions import Fraction as Q
from pathlib import Path

from mpmath import mp
from sympy import symbols, expand, cancel
from orbit_sample import F, original, points

if not __debug__:
    raise RuntimeError('Assertions required')

ROOT = Path(__file__).resolve().parents[3]
EXCEPTIONAL_ORDER = 47965488
EXCEPTIONAL_INDEX = 12930364


def sign(x):
    assert x != 0
    return 1 if x > 0 else -1


def quartic(r):
    return (1-r*r)*(1-2*r+5*r*r)


def sextic(r):
    u,v = -2*r,1-r
    return u**6-30*u**4*v**2-24*u**2*v**4-v**6


def octic(r):
    u,v = -2*r,1-r
    return (46647*u**8+11663*u**7*v-92304*u**6*v**2-11634*u**5*v**3
            -54*u**4*v**4-11640*u**3*v**5+92376*u**2*v**6+11665*u*v**7-46665*v**8)


def outputs(n,r):
    """Readout for samples outside the exceptional p-adic classes."""
    if n%EXCEPTIONAL_ORDER in (EXCEPTIONAL_INDEX, EXCEPTIONAL_ORDER-EXCEPTIONAL_INDEX):
        raise ValueError('Apply the exceptional local sign before using this sample')
    parity = (-1)**n
    g = parity*sign(sextic(r))
    common = parity*sign(9*r*r-1)
    transfer = -parity*sign((3*r-1)*octic(r))
    w = g*common
    v = transfer*w
    assert v == -parity*sign((3*r+1)*sextic(r)*octic(r))
    return g,common,transfer,w,v


def identities():
    r = symbols('r')
    x = (1+r)/(1-r)
    t = 1-x
    assert cancel(16*x*(x*x-2*x+2)/(x+1)**4-quartic(r)) == 0
    assert expand(quartic(r).diff(r)/2-(-1+4*r+3*r*r-10*r**3)) == 0
    assert cancel(9*r*r-1-4*(2*x-1)*(x-2)/(x+1)**2) == 0
    A,B = (1-t*t)/(1+t*t),2*t/(1+t*t)
    X = 144-6*B/A
    d = X**3+4*A*X-8*B
    assert cancel(d*(t*t-1)**3*(1+t*t)*(1-r)**8-64*octic(r)) == 0


def integrate():
    # Time 1 starts at P. No orbit samples or signs are supplied to the RK4 flow.
    k = mp.quad(lambda z: 1/mp.sqrt(1-2*z*z+2*z**4),[0,1])
    subdivisions = 512
    dt = mp.mpf(1)/subdivisions
    def field(q):
        r,v = q
        return k*v, k*(-1+4*r+3*r*r-10*r**3)
    def add(q,u,scale):
        return tuple(x+y*scale for x,y in zip(q,u))
    q = mp.mpf(0),mp.mpf(-1)
    for n in range(1,13):
        yield q
        if n==12:
            break
        for _ in range(subdivisions):
            a = field(q)
            b = field(add(q,a,dt/2))
            c = field(add(q,b,dt/2))
            d = field(add(q,c,dt))
            q = tuple(x+dt*(A+2*B+2*C+D)/6 for x,A,B,C,D in zip(q,a,b,c,d))


def check():
    identities()
    with (ROOT/'notes/period9_global_signs.csv').open() as f:
        table = {(int(row['n']),row['q']):int(row['Wq'])
                 for row in csv.DictReader(f) if row['branch']=='0'}
    inside,outside = [],[]
    print('n, compact coordinate, control, fitted correction, exact transfer, model W, model V')
    with mp.workdps(32):
        for n,((x,y),approx) in enumerate(zip(points(12),integrate(),strict=True),1):
            r,v = (x-1)/(x+1),-4*y/(x+1)**2
            assert -1<r<1 and v*v==quartic(r)
            for z,Z in zip(approx,(r,v)):
                assert abs(z-mp.mpf(Z.numerator)/Z.denominator)<mp.mpf('1e-7')
            g,c,R,w,V = outputs(n,r)
            assert outputs(n,approx[0]) == (g,c,R,w,V)
            t = 1-x
            A,B = (1-t*t)/(1+t*t),2*t/(1+t*t)
            X = 144-6*B/A
            assert R==(-1)**(n+1)*sign(X**3+4*A*X-8*B)
            assert g==(-1)**n*sign(F(t))
            if n<=9:
                actual = original(n)
                assert w==actual
                if n>1:
                    assert (actual,V)==(table[n,'base'],table[n,'octic'])
                else:
                    assert w==V==1
                (inside if actual*sign(F(t))<0 else outside).append(abs(r))
            elif n==12:
                assert w==original(n)
            print(n,format(float(r),'.9f'),g,c,R,w,V,
                  'fit' if n<=9 else ('model only' if n<12 else 'W checked, V by transfer'))
    assert max(inside)<Q(1,3)<min(outside)
    print('Admissible open threshold interval:',max(inside),min(outside))
    print('PASS')


if __name__=='__main__':
    check()
