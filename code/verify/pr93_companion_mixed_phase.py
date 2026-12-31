"""Independent exact replay of six clocks and mixed-compensation bounds."""
from fractions import Fraction as F
from math import gcd,lcm
from collections import Counter
from itertools import product
rows=[(83,39,[12,16,23,27]),(631,338,[67,271]),(1187,611,[40,571]),
      (2549,416,[202,214]),(5639,2886,[367,2519]),(7867,3913,[636,3277])]
A=169;parts=[]
for p,r,hs in rows:
    x=y=1;i=1;got=[]
    while True:
        t=(1-x)%p
        if (t**6-30*t**4-24*t*t-1)%p==0 and pow(2*t*(1-t*t)%p,(p-1)//2,p)==1:
            got.append(i)
        if x==1:
            if (y+1)%p==0:break
            lam=(3*x*x-4*x+2)*pow(2*y,-1,p)%p
        else:lam=(y-1)*pow(x-1,-1,p)%p
        z=(lam*lam+1-x)%p;y=(lam*(x-z)-y)%p;x=z;i+=1
    assert (i+1,got)==(r,hs)
    a=1;b=r
    while b%13==0:a*=13;b//=13
    masks=[0]*b
    for j in hs:masks[j%b]^=sum(1<<x for x in range(j%a,A,a))
    parts.append((b,masks))
K=lcm(*(b for b,m in parts));assert K==50250144
S=6
priv=[b//gcd(b,S) for b,m in parts]
assert all(gcd(a,b)==1 for i,a in enumerate(priv) for b in priv[i+1:])
H=Counter()
for h in range(1,S,2):
    ds=[]
    for b,m in parts:
        g=gcd(b,S);ds.append(Counter(m[j] for j in range(h%g,b,g)))
    for z in product(*(d.items() for d in ds)):
        mask=0;cnt=1
        for a,c in z:mask^=a;cnt*=c
        H[mask.bit_count()]+=cnt
assert sum(H.values())==K//2
assert H=={15:15931776,28:8759184,2:431808,41:2304}
f=F(sum(k*v for k,v in H.items()),A*sum(H.values()))
V=F(sum(4*k*(A-k)*v for k,v in H.items()),A*A*sum(H.values()))
assert f==F(10108164,88461191) and V==F(851666384,2135705897)
lo=F('0.07685480232828');hi=F('0.07685480233128')
for g in [lo,hi]:
    W=4*g*(1-g)*V
    mix=f+g-2*f*g
    no_interaction=sum(min(F(k,A),g)*v for k,v in H.items())/sum(H.values())
    assert F('.1131694160085')<W<F('.1131694160127')
    assert F('.1735575712041')<mix<F('.1735575712065')
    assert F('.0757373382813')<no_interaction<F('.0757373382843')
    print(float(W),float(mix),float(no_interaction))
print('PASS')
