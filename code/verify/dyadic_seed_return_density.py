# python3 -B code/verify/dyadic_seed_return_density.py notes/data/pr92_dyadic_seed_return_scan.txt
# Python 3.10+, NumPy, assertions enabled. Observed runtime about 0.2 s.
"""Count surviving exponents and bound pair density for the finite dyadic scan. Input is the scan output in argv[1]."""
from math import lcm
from fractions import Fraction
import numpy as np
import sys
rows=[]
for line in open(sys.argv[1]):
 p,start,period,h,*xs=map(int,line.split());rows.append((p,start,period,xs[:h],xs[h:]))
assert len(rows) == len({row[0] for row in rows}) == 79
assert (83, 0, 6, [2], []) in rows
assert all(not trans and h and 0 not in h and 1 % period not in h
           for p,start,period,h,trans in rows)
print('active',len(rows),'cyclic',sum(bool(r[3]) for r in rows),'transient',[(r[0],r[4]) for r in rows if r[4]])
L=lcm(*(r[2] for r in rows));print('LCM',L,'digits',len(str(L)),'max active preperiod',max(r[1] for r in rows))
print('0,1 hits',[(p,h) for p,start,period,h,trans in rows if 0 in h or 1%period in h])
K=1000000;s=np.ones(K+1,dtype=bool)
for p,start,period,h,trans in rows:
 for a in h:s[start+(a-start)%period::period]=False
 for a in trans:s[a]=False
pair=s[:-1]&s[1:];print('singles',s.sum(),'pairs',pair.sum(),'first starts',np.flatnonzero(pair)[:20])
assert (int(s.sum()), int(pair.sum())) == (743856, 538020)
mu=sum((Fraction(len(set(h)|{(a-1)%period for a in h}),period) for p,start,period,h,trans in rows),Fraction(0));print('pair union bound',float(mu),'lower',float(1-mu))
L0=1;sel=[]
for row in sorted(rows,key=lambda r:-len(r[3])/r[2]):
 p,start,period,h,trans=row
 if lcm(L0,period)<=10**7:L0=lcm(L0,period);sel.append(row)
v=np.ones(L0,dtype=bool)
for p,start,period,h,trans in sel:
 for a in h:v[a::period]=False
v=v&np.roll(v,-1);up=Fraction(int(v.sum()),L0)
lo=up-sum((Fraction(len(set(h)|{(a-1)%period for a in h}),period) for p,start,period,h,trans in rows if (p,start,period,h,trans) not in sel),Fraction(0));print('sel',[(r[0],r[2]) for r in sel],'period',L0,'up',up,float(up),'lo',float(lo))

assert up == Fraction(878057,1494675) and lo > Fraction(4957,10000)
