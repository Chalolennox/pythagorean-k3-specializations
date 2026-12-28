#!/usr/bin/env python3
"""Hit-prime eligibility scan (stdlib). For every prime 23<p<=B and every degree-one root theta of D mod p with delta=(1-theta)(1+theta^2) a square, find the first n with nP = (1-theta, +-sqrt(delta)) mod p (hit index l, order r of P), record chi_p=(2 theta(1-theta^2)/p), and tabulate chi against r parity, v2(r), l parity, p mod 8/3, l mod 3/4. Usage: python3 pr92_hit_eligibility_scan.py 60000"""
import sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 60000
def sqrt_mod(a,p):
    a%=p
    if a==0:return 0
    if pow(a,(p-1)//2,p)!=1:return None
    if p%4==3:return pow(a,(p+1)//4,p)
    q=p-1;s=0
    while q%2==0:q//=2;s+=1
    z=2
    while pow(z,(p-1)//2,p)!=p-1:z+=1
    m=s;c=pow(z,q,p);t=pow(a,q,p);r=pow(a,(q+1)//2,p)
    while t!=1:
        i=0;tt=t
        while tt!=1:tt=tt*tt%p;i+=1
        b=pow(c,1<<(m-i-1),p);m=i;c=b*b%p;t=t*c%p;r=r*b%p
    return r
def primes(n):
    s=bytearray([1])*(n+1);s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]:s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
rows=[]
for p in primes(B):
    if p<=23:continue
    roots=[t for t in range(p) if (pow(t,6,p)-30*pow(t,4,p)-24*t*t-1)%p==0]
    if not roots:continue
    # walk multiples of P
    pts={}
    x,y=1,1;P=(1,1);cur=P;n=1;seq={}
    # affine add mod p
    def add(A,Bq):
        x1,y1=A;x2,y2=Bq
        if x1==x2:
            if (y1+y2)%p==0:return None
            s=(3*x1*x1-4*x1+2)*pow(2*y1,-1,p)%p
        else:s=(y2-y1)*pow(x2-x1,-1,p)%p
        x3=(s*s+2-x1-x2)%p;return x3,(s*(x1-x3)-y1)%p
    want={}
    for th in roots:
        d=(1-th)*(1+th*th)%p
        yy=sqrt_mod(d,p)
        if yy is None or d==0:continue
        want[((1-th)%p,yy)]=th;want[((1-th)%p,(-yy)%p)]=th
    if not want:continue
    cur=P;n=1;found={}
    while cur is not None:
        if cur in want and want[cur] not in found:found[want[cur]]=n
        cur=add(cur,P);n+=1
        if len(found)==len(set(want.values())) :break
    r=n if cur is None else None
    # compute order if not done
    if r is None:
        while cur is not None:
            cur=add(cur,P);n+=1
        r=n
    for th,l in found.items():
        gam=2*th*(1-th*th)%p
        chi=0 if gam==0 else (1 if pow(gam,(p-1)//2,p)==1 else -1)
        rows.append((p,r,l,chi,th))
print(len(rows),"hits")
import collections
def tab(name,f):
    c=collections.Counter((f(*r),r[3]) for r in rows)
    keys=sorted(set(k for k,_ in c),key=str)
    print(name,{k:(c[(k,1)],c[(k,-1)]) for k in keys},"  # (eligible, inert)")
tab("r parity",lambda p,r,l,chi,th:r%2)
tab("v2(r)",lambda p,r,l,chi,th:(r&-r).bit_length()-1)
tab("l parity",lambda p,r,l,chi,th:l%2)
tab("p mod 8",lambda p,r,l,chi,th:p%8)
tab("p mod 3",lambda p,r,l,chi,th:p%3)
tab("(r%2,l%2)",lambda p,r,l,chi,th:(r%2,l%2))
tab("r mod 3",lambda p,r,l,chi,th:r%3)
tab("l mod 3",lambda p,r,l,chi,th:l%3)
tab("l mod 4",lambda p,r,l,chi,th:l%4)
print("total eligible",sum(1 for r in rows if r[3]==1),"inert",sum(1 for r in rows if r[3]==-1))
