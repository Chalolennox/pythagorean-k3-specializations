"""Exhaustive central-order 3/4 certificate for the nP branch. Python 3 + SymPy."""
from math import gcd,isqrt,prod
import sympy as s
x,z=s.symbols('x z')
h=z**6-6*z**5-15*z**4+100*z**3-189*z**2+162*z-54
G=s.resultant(h,(x-1)**2*z*z+(-2*x*x+2*x-4)*z+x*x-4*x+4,z)
P3=3*x**4-8*x**3+12*x*x-4
P4=2*x**6-8*x**5+20*x**4-40*x*x+32*x-16
def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u:
        if (y+v)%p==0:return None
        k=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
    else:k=(v-y)*pow(u-x,-1,p)%p
    X=(k*k+2-x-u)%p
    return X,(k*(x-X)-y)%p
def mul(n,A,p):
    B=None
    while n:
        if n&1:B=add(B,A,p)
        A=add(A,A,p);n//=2
    return B
def eligible(Q,p):
    if Q is None:return False
    t=(1-Q[0])%p
    return (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1
def hasse_order(p):
    P=(1,1);H=isqrt(4*p);lo=p+1-H;hi=p+1+H;B=isqrt(hi-lo)+1
    bab={};V=None
    for j in range(B):
        bab.setdefault(V,[]).append(j);V=add(V,P,p)
    step=mul(B,P,p);V=mul(lo,P,p);found=[]
    for i in range((hi-lo)//B+1):
        neg=(V[0],-V[1]%p) if V else None
        for j in bab.get(neg,[]):
            n=lo+i*B+j
            if n<=hi:found.append(n)
        V=add(V,step,p)
    assert len(found)==1
    N=found[0];r=N
    for q in s.factorint(N):
        q=int(q)
        while r%q==0 and mul(r//q,P,p) is None:r//=q
    assert mul(r,P,p) is None
    assert all(mul(r//int(q),P,p) is not None for q in s.factorint(r))
    return N,r
actual={}
for d,H in [(3,P3),(4,P4)]:
    R=abs(s.resultant(G,H,x));fs=s.factorint(R,limit=100000)
    assert prod(p**e for p,e in fs.items())==R
    # All factors are below 2^64: SymPy's primality test is deterministic here.
    assert all(p<2**64 and s.isprime(p) for p in fs)
    print('d',d,'factor',fs)
    for p in fs:
        p=int(p)
        if p<5:continue
        P=(1,1)
        common=s.gcd(s.Poly(G,x,modulus=p),s.Poly(H,x,modulus=p))
        roots=[]
        for f,e in s.factor_list(common)[1]:
            if f.degree()==1:
                a,b=map(int,f.all_coeffs());roots.append(-b*pow(a,-1,p)%p)
        good=set();checks=[]
        for z in roots:
            if z==0 or pow(z,(p-1)//2,p)!=1:
                checks.append((z,'not square x'));continue
            for y in s.sqrt_mod(z*(z*z-2*z+2)%p,p,all_roots=True):
                V=(z,int(y))
                assert mul(d,V,p) is None and all(mul(d//int(q),V,p) is not None for q in s.factorint(d))
                for sign in [-1,1]:
                    Q=add(V,(1,sign%p),p)
                    if Q is None:continue
                    t=(1-Q[0])%p
                    if (t**6-30*t**4-24*t*t-1)%p:continue
                    ch=pow(2*t*(1-t*t)%p,(p-1)//2,p)
                    checks.append((z,int(y),sign,t,ch))
                    if ch==1:good.add(V)
        print('p',p,'roots',roots,'checks',checks,'eligible central points',sorted(good))
        if not good:continue
        if p<1000000:
            V=None;r=0;inds=[]
            while True:
                V=add(V,P,p);r+=1
                if V is None:break
                if V in good:inds.append(r)
        else:
            N,r=hasse_order(p)
            print('Hasse unique group order',N,'r',r,'factors',s.factorint(r))
            inds=[]
            if r%d==0:
                for k in range(1,d):
                    if gcd(k,d)!=1:continue
                    a=k*r//d;V=mul(a,P,p)
                    print('class',a,'V',V)
                    for u in [-1,1]:
                        Q=add(V,(1,u%p),p)
                        if Q is not None:
                            t=(1-Q[0])%p
                            print('offset',u,'t',t,'D',(t**6-30*t**4-24*t*t-1)%p,'chi',pow(2*t*(1-t*t)%p,(p-1)//2,p))
                    assert (V in good)==(eligible(add(V,P,p),p) or eligible(add(V,(1,p-1),p),p))
                    if V in good:inds.append(a)
        print('exact r',r,'central classes',inds)
        if inds:actual[d,p]=(r,inds)
assert actual=={(3,83):(39,[13,26]),(3,74101):(37248,[12416,24832])}
print('COMPLETE CENTRAL ORDER 3/4 CLASSIFICATION: PASS')
