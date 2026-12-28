"""AI-authored (ChatGPT), 2026-12-05. No human review.
Python 3 standard library. Run beside R1.gmp.raw. Eight modular checks replayed PASS.
Runtime not measured on archive turn. Uses raw division-polynomial values modulo p;
gcd of rational numerator and denominator in the exact construction was 1.
"""
from functools import lru_cache
from pathlib import Path
from itertools import permutations
import hashlib
raw=Path('R1.gmp.raw').read_bytes();length=int.from_bytes(raw[:4],'big',signed=True);assert len(raw)==4+abs(length);R=int.from_bytes(raw[4:],'big')*(1 if length>0 else -1)
digest=hashlib.sha256(raw).hexdigest()
assert digest=='70cc7f4f6d2fe7cafeb62db2f279275e6a14c17333b2c7e6751ac17d801589d7'
assert R>0 and R.bit_length()==111614673
print('raw SHA256',digest,'bits',R.bit_length())
for p in [3,23,101,599,1009,10007,1000003,1000033]:
    def mul(a,b):
        c=[0]*11
        for i in range(6):
            for j in range(6): c[i+j]=(c[i+j]+a[i]*b[j])%p
        for i in range(10,5,-1):
            for j,k in enumerate([54,-162,189,-100,15,6]):c[i-6+j]=(c[i-6+j]+k*c[i])%p
        return tuple(c[:6])
    def sub(a,b):return tuple((x-y)%p for x,y in zip(a,b))
    def con(n):return (n%p,0,0,0,0,0)
    X=(0,1,0,0,0,0);F=(0,8,-8,4,0,0);F2=mul(F,F)
    @lru_cache(None)
    def f(n):
        if n<=4:return [con(0),con(1),con(1),(-4,0,12,-8,3,0),(92,-292,338,-200,50,4)][n]
        k=n//2
        if n%2:
            a=mul(f(k+2),mul(f(k),mul(f(k),f(k))))
            b=mul(f(k-1),mul(f(k+1),mul(f(k+1),f(k+1))))
            return sub(mul(F2,a),b) if k%2==0 else sub(a,mul(F2,b))
        return mul(f(k),sub(mul(f(k+2),mul(f(k-1),f(k-1))),mul(f(k-2),mul(f(k+1),f(k+1)))))
    @lru_cache(None)
    def ps(n):
        if n<=4:return [0,1,2,3,-20][n]%p
        k=n//2
        if n%2:return (ps(k+2)*ps(k)**3-ps(k-1)*ps(k+1)**3)%p
        return ps(k)*(ps(k+2)*ps(k-1)**2-ps(k-2)*ps(k+1)**2)*pow(2,-1,p)%p
    B=ps(5391)**2%p;A=(B-ps(5390)*ps(5392))%p
    den=mul(f(599),f(599));num=sub(mul(X,den),mul(F,mul(f(598),f(600))))
    w=sub(mul(con(B),num),mul(con(A),den));cols=[]
    for i in range(6):cols.append(w);w=mul(w,X)
    d=0
    for perm in permutations(range(6)):
        term=(-1)**sum(perm[i]>perm[j] for i in range(6) for j in range(i+1,6))
        for i in range(6):term=term*cols[i][perm[i]]%p
        d=(d+term)%p
    assert R%p==d,(p,R%p,d)
    print('mod',p,d,'PASS')
