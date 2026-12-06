"""Exact first-block rare-hit diagnostic on the original nP orbit (stdlib only).
Regular primes: full finite orbit walk, Hensel target, independent local
logarithm quotient and formal-translation cross-check. Exceptional primes
are reported separately; this is not a full test there if hits exist.
"""
from math import gcd,isqrt
from functools import lru_cache
import sys
B=int(sys.argv[1]) if len(sys.argv)>1 else 20000

def primes(B):
    s=bytearray(b'\1')*(B+1); s[:2]=b'\0\0'
    for i in range(2,isqrt(B)+1):
        if s[i]: s[i*i::i]=b'\0'*((B-i*i)//i+1)
    return (p for p in range(5,B+1) if s[p] and p!=23)

def D(t):return ((t*t-30)*t*t-24)*t*t-1
def dD(t):return 6*t**5-120*t**3-48*t

def add(Q,A,M):
    if Q is None:return A
    x,y=Q;u,v=A
    if Q==A: a,b=3*x*x-4*x+2,2*y
    else:a,b=v-y,u-x
    s=a*pow(b,-1,M)%M
    X=(s*s+2-x-u)%M
    return X,(s*(x-X)-y)%M

def final_param(A,m,p):
    M=p*p;Q=A;j=1
    for bit in bin(m)[3:]:
        if 2*j==m:
            x,y=Q; return 2*y*pow((3*x*x-4*x+2)%M,-1,M)%M
        Q=add(Q,Q,M);j*=2
        if bit=='1':
            if j+1==m:
                x,y=Q;u,v=A;return (u-x)*pow((v-y)%M,-1,M)%M
            Q=add(Q,A,M);j+=1
    raise AssertionError((A,m,p))

def check_exact_mod(n,p,k=2):
    M=p**k
    # Division-polynomial recurrence, with 2 invertible modulo p^k.
    inv2=pow(2,-1,M)
    @lru_cache(None)
    def w(j):
        if j<5:return [0,1,2,3,-20][j]%M
        m=j//2
        if j%2:return (w(m+2)*w(m)**3-w(m-1)*w(m+1)**3)%M
        return w(m)*(w(m+2)*w(m-1)**2-w(m-2)*w(m+1)**2)*inv2%M
    t=w(n-1)*w(n+1)*pow(w(n)**2%M,-1,M)%M
    return D(t)%M

cnt=reg=ex=targets=negative=first=firstneg=0
for p in primes(B):
    M=p*p;P=(1,1);Q=P;h=1;hits=[];cnt+=1
    while True:
        x,y=Q;t=(1-x)%M
        if D(t)%p==0: hits.append((h,x,y,t))
        if x%p==1 and y%p==p-1:
            r=h+1;z=(1-x)*pow((1-y)%M,-1,M)%M;break
        Q=add(Q,P,M);h+=1
    assert z%p==0 and r%p
    if z==0:
        ex+=1;print('EXCEPTIONAL',p,r,'hits',len(hits),flush=True);continue
    reg+=1
    assert final_param(P,r,p)==z
    for h,x,y,t in hits:
        targets+=1
        neg=pow((-2*t)%p,(p-1)//2,p)==p-1;negative+=neg
        T=(t-p*((D(t)//p)*pow(dD(t)%p,-1,p)%p))%M
        X=(1-T)%M
        Y=(y+p*((X*(X*X-2*X+2)-y*y)//p*pow(2*y%p,-1,p)%p))%M
        assert D(T)%M==0 and (Y*Y-X*(X*X-2*X+2))%M==0
        m=r//gcd(h,r)
        za=final_param((X,Y),m,p)
        assert za%p==0
        a=(r//m)*(za//p)*pow(z//p,-1,p)%p
        k=(a-h)*pow(r,-1,p)%p;n=h+r*k
        assert D((t-2*y*k*z)%M)%M==0,(p,h,k,n)
        if n<p:
            first+=1;firstneg+=neg
            assert check_exact_mod(n,p)==0
            print('FIRST_BLOCK',p,r,h,m,a,n,'negative',neg,flush=True)
            print('MOD_P3',check_exact_mod(n,p,3),flush=True)
print('TOTAL',cnt,'regular',reg,'exceptional',ex,'target_hits',targets,'negative_target_hits',negative,'first_block',first,'negative_first_block',firstneg)
