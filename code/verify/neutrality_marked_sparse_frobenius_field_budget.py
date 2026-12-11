"""Exact elementary checks for the sparse Frobenius-field budget.
Requires SymPy. These are NOT class polynomial or prime distribution computations.
"""
from math import gcd,isqrt
from sympy import factorint

checks=0
for D in range(-400,-2):
    if D%4 not in (0,1):
        continue
    for a in range(1,51):
        m=4*a
        roots=sum((b*b-D)%m==0 for b in range(m))
        upper2=(2**(len(factorint(m))+1))**2*gcd(m,abs(D))
        assert roots**2<=upper2,(D,a,roots,upper2)
        checks+=1
print('Quadratic congruence root bounds:',checks,'PASS')

for Y in (100,1000,10000):
    fs=[]
    for d in range(3,Y+1):
        if (-d)%4==1:
            fund=all(v==1 for v in factorint(d).values())
        elif d%4==0 and (-(d//4))%4 in (2,3):
            fund=all(v==1 for v in factorint(d//4).values())
        else:
            fund=False
        if fund:
            fs.append(d)
    seen={}
    for d in fs:
        for f in range(1,isqrt(Y//d)+1):
            D=d*f*f
            assert D not in seen
            seen[D]=(d,f)
    expected={D for D in range(3,Y+1) if (-D)%4 in (0,1)}
    assert set(seen)==expected
    for Z in (3,10,30,100,Y):
        s=sum(isqrt(D)+1 for D,(d,f) in seen.items() if d<=Z)
        assert s<=4*Y*(isqrt(Z)+1)
    print('discriminant decomposition',Y,len(seen),'and 5 sparse budgets PASS')
