"""Exact proof of the final gap-two obstruction, using owner factors."""
from math import prod,gcd
import sympy as s
C=18724463851963152156266079366447759200824376227831616125218257083102457483705246439720278914727
p1=18388247496629
p2=585239074882692309867765137
p3=1739945861985964713922159477883248286470222120571082299
assert prod([p1,p2,p3])==C
# Recursive Lucas certificates. Factor discovery is not a primality assumption:
# every smaller factor is proved recursively, and all witnesses checked exactly.
known={p3:{2:1,29:1,31:1,18688705268533:1,6560657690576262724387:1,7892588394422881:1},p2:{2:4,2657:1,4639:1,6659:1,18097:1,24625315549:1},6560657690576262724387:{2:1,3:3,13:1,1263659:1,7395718485677:1}}
cert={2:{}}
def prove(n):
    if n in cert:return
    f=known.get(n)
    if f is None:f={int(q):int(e) for q,e in s.factorint(n-1).items()}
    assert prod(q**e for q,e in f.items())==n-1
    for q in f:prove(q)
    witnesses={}
    for q in f:
        for a in range(2,1000):
            if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1:
                witnesses[q]=a;break
        else:raise ValueError(n,q)
    cert[n]={'factors':f,'witnesses':witnesses}
for p in [p1,p2,p3,3,5,17,23,29,61,197,3581,1185819221]:prove(p)
print('Recursive Lucas proof PASS:',len(cert),'primes')
for p in [p1,p2,p3,6560657690576262724387]:print(p,cert[p])
x,w,t=s.symbols('x w t')
co=[46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]
N=sum(c*t**(8-i) for i,c in enumerate(co));G=N.subs(t,1-x).expand()
q=(4*x-1)**2*w*w-2*(4*x*x+17*x+8)*w+(x-8)**2
R=s.resultant(q,G.subs(x,w),w)
D=int(s.resultant(G,R,x))
assert D==2**42*3**37*5**6*17*23**2*29**2*61*197**2*3581*1185819221*C*C
assert (p1%4,p2%4,p3%4)==(1,1,3)
g=s.gcd(s.Poly(G,x,modulus=p3),s.Poly(R,x,modulus=p3)).monic()
r1=419064334791665718838607367988796736371860683274776494
r2=331028992914564561785860773603405741770292552920214140
assert g==s.Poly((x-r1)*(x-r2),x,modulus=p3)
assert 46647%p3!=0
for r in [r1,r2]:assert pow(r,(p3-1)//2,p3)==p3-1
print('Resultant and nonsquare common roots PASS')
def dbl(P,m):
    x,z=P;return ((x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m)
def add(P,Q,m):
    x,z=P;y,w=Q;return ((x*y-2*z*w)**2%m,(x*w-y*z)**2%m)
def mul(n,m):
    a,b=(1,0),(1,1)
    for bit in bin(n)[2:]:
        c=add(a,b,m)
        if bit=='0':a,b=dbl(a,m),c
        else:a,b=c,dbl(b,m)
    assert gcd(gcd(*a),m)==1
    return a
def H(n,m):
    x,z=mul(n,m);u=(z-x)%m
    return sum(c*pow(u,8-i,m)*pow(z,i,m) for i,c in enumerate(co))%m
assert mul(10,23)[1]==0 and all(mul(n,23)[1]!=0 for n in range(1,10))
assert all(H(n,23)!=0 for n in range(10))
print('23 orbit exclusion PASS')
def v(n,e):
    h=H(n,3**e)
    if not h:return e
    a=0
    while h%3==0:a+=1;h//=3
    return a
fixed=[];unc=[]
for n in range(81):
    e=5 if n%3==0 else 4;f=5 if (n+2)%3==0 else 4
    a,b=v(n,e),v(n+2,f)
    if (a<e and a%2==0) or (b<f and b%2==0):continue
    if a<e and b<f:fixed.append(n)
    else:unc.append((n,a,b,e,f))
assert len(fixed)==30 and unc==[(4,1,5,4,5),(6,5,3,5,4),(73,3,5,4,5),(75,5,1,5,4)]
print('Ternary finite check PASS')
