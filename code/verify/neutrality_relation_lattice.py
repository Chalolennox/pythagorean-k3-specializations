"""Exact arithmetic checks for relation lattices; no L-function computations."""
from itertools import product
from math import gcd
from functools import reduce
from fractions import Fraction as F
from sympy import Matrix, gcdex

checks=0
for b in product(range(-2,3), repeat=3):
    if reduce(gcd,b,0)!=1: continue
    for tail in [(0,0,0),(1,-2,3)]:
        a=b+tail
        U=Matrix.eye(6); c=Matrix([a])
        for j in range(1,6):
            x,y=int(c[0]),int(c[j])
            if x==0 and y==0: continue
            u,v,g=map(int,gcdex(x,y))
            T=Matrix.eye(6)
            T[0,0]=u; T[j,0]=v; T[0,j]=-y//g; T[j,j]=x//g
            U=U*T;c=c*T
        assert c==Matrix([[1,0,0,0,0,0]])
        assert abs(U.det())==1
        A=U[:,1:]
        assert (A.T*A).det()==sum(x*x for x in a)
        for q in (7,11):
            v=[3*x%q for x in a]
            assert all(sum(v[i]*int(A[i,j]) for i in range(6))%q==0 for j in range(5))
        checks+=1
print('orthogonal lattice determinant and mod-7,11 containment:',checks,'PASS')
for q,m in [(31,3),(101,2)]:
    directions=set()
    for a in product(range(-1,2),repeat=m):
        if not any(a):continue
        pivot=next(x for x in a if x)
        directions.add(tuple(x*pow(pivot,-1,q)%q for x in a))
    hit=sum(any(sum(x*y for x,y in zip(v,a))%q==0 for a in directions) for v in product(range(q),repeat=m))
    assert F(hit,q**m)<=F(len(directions),q)
    print('short relation union:',q,m,'lines',len(directions),'hits',hit,'total',q**m,'PASS')
for k,alpha,delta in [(1,F(3,5),F(1,40)),(2,F(1,2),F(1,50)),(3,F(1,2),F(1,30)),(4,F(1,2),F(1,25)),(5,F(1,3),F(1,60)),(5,F(1,2),F(1,20)),(5,F(3,5),F(1,15))]:
    r=k+1
    power=(1-alpha)*(1+F(2,r))+delta*(6+F(2,r))
    assert power<1 and k*delta<1-alpha
    print('exponent check',k,alpha,delta,'count exponent',power,'PASS')
