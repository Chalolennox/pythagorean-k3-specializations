"""Exact finite replay; no Galois-image or prime-tail certification."""
from itertools import product
from fractions import Fraction as F
from math import gcd

def check(m):
    vectors=list(product(range(m),repeat=2))
    primitive=[(x,y) for x,y in vectors if gcd(gcd(x,y),m)==1]
    G=0
    fixed=0
    rankcounts=[0,0,0]
    for a,b,c,d in product(range(m),repeat=4):
        if gcd(a*d-b*c,m)!=1:
            continue
        G+=1
        # stabilizer of the primitive row (1,0)
        fixed+=a==1 and b==0
        if m in (3,5,7,11):
            rank=0 if (a,b,c,d)==(1,0,0,1) else (1 if ((a-1)*(d-1)-b*c)%m==0 else 2)
            rankcounts[rank]+=1
    assert fixed*len(primitive)==G
    assert all(sum((x*u+y*v)%m==0 for u,v in vectors)==m for x,y in primitive)
    assert F(len(primitive)*fixed,G*m)==F(1,m)
    print("m",m,"GL2",G,"primitive rows",len(primitive),"E c_m",F(1,m),flush=True)
    if m in (3,5,7,11):
        q=m
        assert rankcounts[0]==1 and rankcounts[1]==q**3-2*q-1
        joint=F(rankcounts[1],G*q*q)+F(1,G)*(1-F(1,q*q))/q+F(1,G*q**4)
        assert joint==(q**3-q-1-F(1,q)+F(1,q*q))/(G*q*q)
        print("joint local probability",joint,flush=True)

def orders(q,a,b):
    counts=[0]*(b+1)
    for x,y in product(range(q**a),range(q**b)):
        order=1
        k=0
        while (order*x)%q**a or (order*y)%q**b:
            order*=q
            k+=1
        counts[k]+=1
    for k in range(b+1):
        assert sum(counts[:k+1])==q**(min(a,k)+min(b,k))
    print("quotient",q,a,b,"order counts",counts,flush=True)

if __name__=="__main__":
    print("EXACT CHARACTER-ORDER REPLAY",flush=True)
    for m in (3,5,7,9,11,15,21,25,27):
        check(m)
    for q in (3,5,7):
        for b in range(1,4):
            for a in range(b+1):
                orders(q,a,b)
    print("PASS",flush=True)
