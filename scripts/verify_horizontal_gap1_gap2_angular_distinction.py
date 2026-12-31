from fractions import Fraction as F
from math import isqrt
N=20000
S=10**7
A=2*N*N*S
lo=[0];hi=[0]
for j in range(N):
    x=N-2*j;y=N-2*(j+1)
    min_sq=0 if y<=0<=x else min(x*x,y*y)
    max_sq=max(x*x,y*y)
    hmin=min_sq*N*N+j**4
    hmax=max_sq*N*N+(j+1)**4
    assert hmin>0
    lo.append(lo[-1]+isqrt(A*A//hmax))
    hi.append(hi[-1]+isqrt(A*A//hmin)+1)
def D(t):return t**6-30*t**4-24*t**2-1
def d_at(j):
    w=F(j,N)
    return D(1-((1-w)/w)**2)
a,b=1,N//2
assert d_at(a)>0>d_at(b)
while b-a>1:
    m=(a+b)//2
    if d_at(m)>0:a=m
    else:b=m
alpha=(F(lo[N//2],2*hi[N]),F(hi[N//2],2*lo[N]))
beta=(F(lo[a],2*hi[N]),F(hi[b],2*lo[N]))
print('w bracket',a,b)
print('alpha',*[float(z) for z in alpha],alpha)
print('beta',*[float(z) for z in beta],beta)
assert F(295,1000)<alpha[0]<alpha[1]<F(296,1000)
assert F(101,1000)<beta[0]<beta[1]<F(103,1000)
# All relevant boundary positions are affine forms c+a*alpha+b*beta.
from dataclasses import dataclass
@dataclass(frozen=True)
class L:
    c:F=F(0);a:F=F(0);b:F=F(0)
    def __add__(self,o):return L(self.c+o.c,self.a+o.a,self.b+o.b)
    def __neg__(self):return L(-self.c,-self.a,-self.b)
    def __sub__(self,o):return self+-o
    def times(self,k):return L(self.c*k,self.a*k,self.b*k)
    def val(self,a,b):return self.c+self.a*a+self.b*b
    def bounds(self):
        v=[self.val(a,b) for a in alpha for b in beta]
        return min(v),max(v)
    def mod1(self):
        l,h=self.bounds()
        fl=l//1
        assert h<fl+1 or l==h==fl+1
        return self-L(fl)
    def __str__(self):return f'{self.c} + ({self.a})a + ({self.b})b'
O=L();I=L(F(1));aa=L(F(0),F(1));bb=L(F(0),F(0),F(1))
cuts={O,I,aa,I-aa.times(2)}
for k in (1,2):
    h=aa.times(k)
    cuts.update(((I-h).times(F(1,2)),I-h.times(F(1,2))))
    for q in (O,aa,I-aa,bb,I-bb):
        cuts.update((q,(q-h).mod1()))
A0=sum(alpha)/2;B0=sum(beta)/2
cuts=sorted(cuts,key=lambda x:x.val(A0,B0))
for l,r in zip(cuts,cuts[1:]):
    assert (r-l).bounds()[0]>0,(l,r,(r-l).bounds())
print('certified ordered cut count',len(cuts))
def t_sign(q):
    q=q%1
    return 1 if A0<q<1-A0 else -1
def f_sign(q):
    q=q%1
    return 1 if q<B0 or q>1-B0 else -1
def diff_sign(q,k):
    return 1 if q<(1-k*A0)/2 or q>1-k*A0/2 else -1
def G(q,k):
    t=t_sign(q);u=t_sign(q+k*A0);d=diff_sign(q,k)
    v=f_sign(q)*f_sign(q+k*A0)
    e=int(t*u*d<0)
    if k==1:
        ee=-1 if q<A0 or q>1-2*A0 else 1
        return d*((-v)**e)*ee
    return v**e
merged=[]
for l,r in zip(cuts,cuts[1:]):
    q=(l.val(A0,B0)+r.val(A0,B0))/2
    signs=(G(q,1),G(q,2))
    if merged and merged[-1][2]==signs:merged[-1]=(merged[-1][0],r,signs)
    else:merged.append((l,r,signs))
print('merged')
for l,r,s in merged:print(str(l),'to',str(r),s)
assert merged==[(O,bb,(-1,-1)),(bb,I-aa+bb,(1,1)),(I-aa+bb,I-bb,(-1,1)),(I-bb,I,(-1,-1))]
print('PASS angular partition')
# Exact common anchor for both gaps. These checks determine the finite factors.
from math import gcd
def add(P,R):
    if P is None:return R
    if R is None:return P
    x,y=P;z,w=R
    if x==z and y==-w:return None
    m=(y-w)/(x-z) if x!=z else (3*x*x-4*x+2)/(2*y)
    v=m*m+2-x-z
    return v,m*(x-v)-y
P=(F(1),F(1));T=[None,P]
for i in range(2,6):T.append(add(T[-1],P))
ts=[None]+[1-x for x,y in T[1:]]
def hom(t):
    u,v=t.numerator,t.denominator
    return u**6-30*u**4*v*v-24*u*u*v**4-v**6
def jac(a,n):
    assert n>0 and n%2
    a%=n;b=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):b=-b
        a,n=n,a
        if a%4==n%4==3:b=-b
        a%=n
    return b if n==1 else 0
def edge(i,j):
    t,s=ts[i],ts[j]
    u,v=t.numerator,t.denominator;a,b=s.numerator,s.denominator
    L=a*v-u*b;N=abs(hom(t)*hom(s))
    c=s/t*(s-t)
    return gcd(N,u*v*a*b*L),jac(c.numerator,N)*jac(c.denominator,N)
assert edge(2,3)==(1,1) and edge(2,4)==(1,1)
assert 2*alpha[0]>beta[1] and 2*alpha[1]<(I-aa+bb).bounds()[0]
print('anchor t2,t3,t4:',ts[2:5], 'both raw-unit positive')
print('PASS all checks')
