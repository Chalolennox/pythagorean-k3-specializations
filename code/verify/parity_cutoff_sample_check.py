#!/usr/bin/env python3
"""Independent Python/SymPy cross-check of selected C++ hit-class records."""
import argparse,random
from sympy import nextprime
from modular_parity_dynamics import eligible_points,hit_classes
from jacobi_parity_control import targets

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('files',nargs='+');ap.add_argument('--bound',type=int,required=True);ap.add_argument('--sample',type=int,default=64);a=ap.parse_args();rng=random.Random(20261205);rows={}
    for name in a.files:
        with open(name) as f:
            for line in f:
                p,r,k,*s=map(int,line.split());e=set(s[:k]);j=set(s[k+1:]);assert len(j)==s[k] and p not in rows;rows[p]=(r,e,j)
    active=rng.sample(sorted(rows),min(a.sample,len(rows)));inactive=set()
    while len(inactive)<a.sample:
        p=int(nextprime(rng.randrange(5,a.bound)))
        if p<=a.bound and p not in rows:inactive.add(p)
    for p in sorted(set(active)|inactive):
        E,J=eligible_points(p),targets(p)
        if E or J:
            r,e=hit_classes(p,E);r2,j=hit_classes(p,J);assert r==r2
        else:r=0;e=j=set()
        if p in rows:assert (r,e,j)==rows[p],(p,r,e,j,rows[p])
        else:assert not(e or j),(p,r,e,j)
    print('PASS independent Python/SymPy hit-class sample:',len(active),'active and',len(inactive),'inactive primes; bound',a.bound)
if __name__=='__main__':main()
