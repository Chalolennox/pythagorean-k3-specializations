#!/usr/bin/env python3
"""Replay known factor products on fixed four-state curve; from repo root."""
import contextlib,io,runpy,sys
from pathlib import Path
from math import prod
from sympy import primerange,isprime,jacobi_symbol
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path(str(Path(__file__).with_name("four_state_qrt.py")))
known=[[7,181,1151],[149],[83,9859,75347,4155743],[7,83,149,1601],[7],[149,171469]]
residual_digits=[430,437,1301,3064,5699,9196]
for i,(t,ps) in enumerate(zip(g["seq"],known),1):
    u,v=t.numerator,t.denominator
    F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert (u-v)%144==0 and ((u*u+v*v)//2)%8==1
    N=abs(F)//54;assert abs(F)==54*N and N%23!=0
    assert all(isprime(p) for p in ps)
    R=N//prod(ps);assert R*prod(ps)==N
    assert all(R%p for p in ps)
    assert all(R%int(p) for p in primerange(2,1000001))
    elig=[p for p in ps if jacobi_symbol(2*u*v*(v*v-u*u),p)==1]
    assert len(str(R))==residual_digits[i-1]
    if i==2:
        assert R==13902876169114973803318692875893809769988137883107952450952043991023095094564504844318062727558882910165971841503906702402894804971592211436346354453522903064199241802432182696425168307143135972799326697735799500534123121595001314081160348776501945252208679776867453222015684509090025553446131679176609701247642954080880226087893857209018470994752240471827687823362869913608982806196487662095557843819156850263678684778045381205705077789
        assert isprime(R) and jacobi_symbol(2*u*v*(v*v-u*u),R)==1
        print("Step 2 probable prime ONLY")
    print(i,len(str(N)),ps,elig,(-1)**len(elig),len(str(R)))
print("PASS partial factorization; rigorous step 2 primality still required")
