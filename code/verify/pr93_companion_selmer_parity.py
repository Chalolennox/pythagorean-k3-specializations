"""Symbolic and finite F2 checks, not an independent Selmer engine."""
import sympy as s
u,v,x,y=s.symbols('u v x y');a=v*v-u*u;b=u*u+v*v
F=u**6-30*u**4*v*v-24*u*u*v**4-v**6
f=x**3+4*a*b*x-16*u*v*b*b;g=y**3+12*a*F*y-16*F*F
L=3*a*x*x/(2*b)+9*u*v*x+4*a*a;m=9*u*v-3*a*x/(2*b)
N=-27*u*v*F/b;c=3*(a*L-2*F)/(2*b)
assert s.cancel(s.resultant(f,m,x)-N)==0
assert s.cancel(s.rem(m*c-N,f,x))==0
assert s.cancel(g.subs(y,2*F/a)+216*u*u*v*v*b*F*F/a**3)==0
r,h=s.symbols('r h');k=-r-h;A=-(r*r+r*h+h*h)
M=lambda t:s.Matrix([[t,2*t*t+A],[1,-t]])
assert all(s.expand(z)==0 for z in M(r)*M(h)-(h-r)*M(k))
assert all(s.expand(z)==0 for z in M(r)**2-(3*r*r+A)*s.eye(2))
print('norm, companion class, rational point and theta matrices: PASS')
for n in [1,2,3]:
    N=1<<n;mask=N-1;V=range(N*N)
    def q(x):return ((x&mask)&(x>>n)).bit_count()%2
    def pair(x,y):return q(x^y)^q(x)^q(y)
    Ls={frozenset([0])}
    for _ in range(n):
        Ls={frozenset(set(l)|{x^y for y in l}) for l in Ls for x in V
            if x not in l and all(not pair(x,y) for y in l)}
    A=frozenset(range(N))
    Bs=[l for l in Ls if all(not q(x) for x in l)]
    cases=0
    for c in A:
        Cs=[l for l in Ls if all(q(x)==pair(c,x) for x in l)]
        for B in Bs:
            for C in Cs:
                ys=[y for y in C if c^y in B];assert ys
                sig={q(y) for y in ys};assert len(sig)==1
                log=lambda v:len(v).bit_length()-1
                assert (log(A&B)+log(A&C))%2==(n-log(B&C)+sig.pop())%2
                cases+=1
    assert cases=={1:8,2:144,3:7200}[n]
    print('dim',2*n,'parity lemma cases',cases,'PASS')
count=0;neg=0;pos=0
for p in s.primerange(5,500):
    for t in range(p):
        if (t**6-30*t**4-24*t*t-1)%p:continue
        if (t*(1-t*t)*(1+t*t))%p==0:continue
        a0=(1-t*t)%p;b0=(1+t*t)%p
        rd=6*t*b0*pow(a0,-1,p)%p;rs=-2*rd%p
        ms=(9*t-3*a0*rs*pow(2*b0,-1,p))%p
        assert ms==27*t%p
        assert ((rs-rd)*pow(ms,-1,p)+2*b0*pow(3*a0,-1,p))%p==0
        chi=pow((-6*a0*b0)%p,(p-1)//2,p)
        assert chi==pow(2,(p-1)//2,p)
        neg+=chi==p-1;pos+=chi==1;count+=1
assert (count,pos,neg)==(70,34,36)
print('nodal residues',count,'chi+/-',pos,neg,'PASS')
