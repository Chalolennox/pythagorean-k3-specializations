"""Exact point-annihilator counterexamples and class-order checks.

Run with Python 3, NumPy and SymPy. The optional --scan reproduces the
search through 60000; default verifies the two eligible examples.
No numerical L-functions or endomorphism-ring black box.
"""
import sys
from math import gcd, isqrt, lcm, prod
from sympy import Matrix, primerange, factorint, isprime, sqrt_mod
from sympy.matrices.normalforms import hermite_normal_form

def add(P,Q,p):
    if P is None:return Q
    if Q is None:return P
    x,y=P;z,w=Q
    if x==z and (y+w)%p==0:return None
    m=((w-y)*pow(z-x,-1,p) if x!=z else
       (3*x*x-4*x+2)*pow(2*y,-1,p))%p
    t=(m*m+2-x-z)%p
    return t,(m*(x-t)-y)%p

def times(n,P,p):
    Q=None
    while n:
        if n&1:Q=add(Q,P,p)
        P=add(P,P,p);n//=2
    return Q

def point_order(P,p,N):
    d=N
    for l in factorint(N):
        l=int(l)
        while d%l==0 and times(d//l,P,p) is None:d//=l
    assert times(d,P,p) is None
    assert all(times(d//int(q),P,p) is not None for q in factorint(d))
    return d

def order_mod(a,p):
    e=p-1
    for q in factorint(e):
        q=int(q)
        while e%q==0 and pow(a,e//q,p)==1:e//=q
    return e

def fundamental(D):
    m=-prod(int(q) for q,k in factorint(-D).items() if k%2)
    D0=m if m%4==1 else 4*m
    b=isqrt(D//D0)
    assert D==D0*b*b
    return D0,b

def class_number(D):
    h=0
    for A in range(1,isqrt(-D//3)+1):
        for B in range(-A,A+1):
            if (B*B-D)%(4*A):continue
            C=(B*B-D)//(4*A)
            if C<A or ((abs(B)==A or A==C) and B<0):continue
            if gcd(gcd(A,B),C)==1:h+=1
    return h

def class_orders(p,a,D,indices):
    def mul(u,v):
        x,y=u;z,w=v
        return x*z-p*y*w,x*w+y*z+a*y*w
    def N(u):
        x,y=u
        return x*x+a*x*y+p*y*y
    def ideal_product(A,B):
        return hermite_normal_form(Matrix.hstack(*[
            Matrix(mul(tuple(A[:,i]),tuple(B[:,j])))
            for i in range(2) for j in range(2)]))
    def min_norm(A):
        u,v=(tuple(map(int,A[:,i])) for i in (0,1))
        while True:
            if N(v)<N(u):u,v=v,u
            b=N((u[0]+v[0],u[1]+v[1]))-N(u)-N(v)
            if abs(b)<=N(u):return N(u)
            m=(b+N(u))//(2*N(u))
            v=v[0]-m*u[0],v[1]-m*u[1]
    h=class_number(D);orders=[]
    for n in indices:
        A=Matrix([[n,-1],[0,1]]);B=Matrix.eye(2)
        for k in range(1,h+1):
            B=ideal_product(B,A)
            nn=int(abs(B.det()));m=min_norm(B)
            assert m%nn==0
            if m==nn:
                assert h%k==0
                orders.append(k);break
        else:raise AssertionError("class order not found")
    d,I=indices[-2:]
    A=Matrix([[d,-1],[0,1]]);B=Matrix([[I,-1],[0,1]])
    principal=hermite_normal_form(Matrix([[-1,-p],[1,a-1]]))
    assert ideal_product(A,B)==principal
    return h,orders

examples=[
    (33427,33558,-130,-116808,987,34,17,10660,(22768,1479),
     1,(17797,1030),6902,16,5593,168,[2,42,42,42]),
    (56171,55898,274,-149608,1471,38,19,12565,(43607,16101),
     0,(43607,16101),8210,3,27949,90,[2,45,90,90]),
]
for p,N,a,D,d,I,l,t,Q,eps,U,b,e,o,h,orders in examples:
    assert isprime(p)
    squares={x*x%p for x in range(1,p)}
    assert N==p+1+sum(0 if (z:=(x**3-2*x*x+2*x)%p)==0
                       else (1 if z in squares else -1) for x in range(p))
    assert a==p+1-N and D==a*a-4*p and fundamental(D)==(D,1)
    assert point_order((1,1),p,N)==d and I==N//d==2*l
    assert gcd(d,I)==1 and gcd(l,p-1)==1 and l**4>p
    assert 4*max(d,I)<-D and order_mod(p%l,l)==e
    assert (t**6-30*t**4-24*t*t-1)%p==0
    assert Q[0]==(1-t)%p and Q[1]**2%p==(1-t)*(1+t*t)%p
    assert b*b%p==2*t*(1-t*t)%p and b%p!=0
    assert (add(Q,(0,0),p) if eps else Q)==U
    assert point_order(U,p,N)==o and lcm(d,o)==N//2
    assert times(N//2,U,p) is None and times(N//l,U,p) is not None
    assert class_orders(p,a,D,[2,l,d,I])==(h,orders)
    print(p,"D",D,"N",N,"d",d,"I",I,"class number",h,
          "class orders",orders,"rough projection",times(N//l,U,p),"PASS")

if "--scan" in sys.argv:
    import numpy as np
    stats=[0,0,0,0];hits=[]
    for pp in primerange(5,60000):
        p=int(pp);x=np.arange(p,dtype=np.int64)
        qr=np.zeros(p,dtype=np.int8);qr[(x*x)%p]=1;qr[0]=0
        f=(x*x*x-2*x*x+2*x)%p
        N=p+1+int(np.sum(np.where(f==0,0,2*qr[f]-1),dtype=np.int64))
        a=p+1-N
        if a==0:continue
        stats[0]+=1
        D=a*a-4*p;D0,bmax=fundamental(D)
        d=point_order((1,1),p,N)
        if 4*d>=-D0 or gcd(d,bmax)!=1:continue
        stats[1]+=1
        I=N//d
        if I%2 or (I//2)**4<=p:continue
        ff=factorint(I//2)
        if len(ff)!=1:continue
        l,k=next(iter(ff.items()));l=int(l);k=int(k);r=l**k
        if l<5 or gcd(l,d*(p-1))!=1 or 4*r>=-D0 or l**4<=p or N%4==0:continue
        stats[2]+=1
        for t in range(p):
            if (t**6-30*t**4-24*t*t-1)%p:continue
            yy=(1-t)*(1+t*t)%p;bb=2*t*(1-t*t)%p
            if not yy or not bb or pow(yy,(p-1)//2,p)!=1 or pow(bb,(p-1)//2,p)!=1:continue
            Q=((1-t)%p,int(sqrt_mod(yy,p)))
            for eps in (0,1):
                U=add(Q,(0,0),p) if eps else Q
                if times(N//2,U,p) is None and times(N//r,U,p) is not None:
                    stats[3]+=1;hits.append((p,t,eps))
    assert stats==[6035,1281,25,2]
    assert hits==[(33427,10660,1),(56171,12565,0)]
    print("scan stats",stats,"eligible hits",hits,"PASS")
