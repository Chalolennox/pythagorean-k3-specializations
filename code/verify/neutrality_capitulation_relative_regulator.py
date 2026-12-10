"""Verify relative unit regulator coordinates and formal exponent cancellations.
Requires SymPy. Does not compute actual unit groups or class numbers.
"""
from sympy import Matrix, eye, zeros
from fractions import Fraction
nchecks=0
for r in range(9):
    for s in range(9):
        if not r+s: continue
        groups=[[i] for i in range(r)]+[[r+2*j,r+2*j+1] for j in range(s)]
        n=r+2*s
        omit=groups[-1][0]
        keep=[i for i in range(n) if i!=omit]
        emb=zeros(n,n-1)
        for j,i in enumerate(keep):
            emb[i,j]=1
            emb[omit,j]=-1
        rows=[]
        for group in groups[:-1]:
            rows.append([sum(emb[i,j] for i in group) for j in range(n-1)])
        for group in groups[r:]:
            rows.append([emb[group[1],j] for j in range(n-1)])
        T=Matrix(rows) if rows else zeros(0,0)
        assert abs(T.det())==1
        for k,group in enumerate(groups[r:]):
            vec=[0]*n
            vec[group[1]]=1
            vec[group[0]]=-1
            assert T*Matrix([vec[i] for i in keep])==eye(n-1)[:,r+s-1+k]
        nchecks+=1
assert nchecks==80
print("80 signature coordinate determinants and kernel bases PASS")
for l in (3,5,7,11,13,17,19,23):
    D=(l*l-1)*(l*l-l)
    for a,b,c,d in [(1,2,3,4),(2,3,4,5),(7,1,1,8)]:
        idxF=4*l-2+a
        idxL=4-2+b
        idxM=-1+c
        idxB=-1+d
        assert Fraction(-idxF+idxL)+Fraction(-idxM+idxB,D)==-4*(l-1)-a+b+Fraction(-c+d,D)
print("24 formal exponent cancellations PASS")
