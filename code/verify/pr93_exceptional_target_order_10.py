"""Target-order 7..10 exclusion. Python 3 + SymPy. No probabilistic primality checks.
Pocklington certificates are fixed data; replay uses modular powers and trial division.
"""
import sympy as S
from functools import lru_cache
x=S.symbols('x')
D=S.Poly((1-x)**6-30*(1-x)**4-24*(1-x)**2-1,x,domain=S.ZZ)
H=S.Poly(4*x*(x*x-2*x+2),x,domain=S.ZZ)%D; H2=H*H%D
@lru_cache(None)
def f(n):
    if n==0: return S.Poly(0,x,domain=S.ZZ)
    if n in (1,2): return S.Poly(1,x,domain=S.ZZ)
    if n==3: return S.Poly(3*x**4-8*x**3+12*x*x-4,x,domain=S.ZZ)%D
    if n==4: return S.Poly(2*x**6-8*x**5+20*x**4-40*x*x+32*x-16,x,domain=S.ZZ)%D
    m=n//2
    if n%2:
        a=f(m+2)*f(m)**3; b=f(m-1)*f(m+1)**3
        return ((H2*a-b) if m%2==0 else (a-H2*b))%D
    return (f(m)*(f(m+2)*f(m-1)**2-f(m-2)*f(m+1)**2))%D

def outside_bad(n):
    a=abs(int(D.resultant(f(n))))
    for p in (2,3,23):
        while a%p==0:a//=p
    return a

from math import gcd, isqrt, prod
CERT = {
88292501651: [(18461, 1, 2), (2333, 1, 2)],
11476259364596981: [(88292501651, 1, 2)],
21511976847593: [(682511, 1, 2), (2693, 1, 2)],
3931415079776115590201910516196765699638707: [(11476259364596981, 1, 2), (21511976847593, 1, 2)],
1037893581060894515813304376275946144704618649: [(3931415079776115590201910516196765699638707, 1, 2)],
1010829362033: [(384889, 1, 2), (179, 1, 2)],
2167419563: [(20789, 1, 2), (677, 1, 2)],
65022586891: [(2167419563, 1, 2)],
428260636844434126373: [(65022586891, 1, 2)],
54454196496043488036579697: [(428260636844434126373, 1, 2)],
544541964960434880365796971: [(54454196496043488036579697, 1, 2)],
14158091088971306889510721247: [(544541964960434880365796971, 1, 2)],
1812235659388327281857372319617: [(14158091088971306889510721247, 1, 2)],
151893463: [(33179, 1, 2)],
101039657659174291: [(151893463, 1, 2), (569, 1, 2)],
3102978440134999: [(4525187, 1, 2), (1656311, 1, 2)],
2069097053666418683191: [(3102978440134999, 1, 2)],
20690970536664186831911: [(2069097053666418683191, 1, 2)],
72277095054741040649628533271663331: [(20690970536664186831911, 1, 2)],
258626502684745576467148573105093805071851461: [(72277095054741040649628533271663331, 1, 2)],
423146173: [(35262181, 1, 2)],
129482728939: [(423146173, 1, 2)],
31295764021: [(14097191, 1, 2)],
312662297: [(215927, 1, 2)],
1242519968279: [(312662297, 1, 2)],
9940159746233: [(1242519968279, 1, 2)],
157554773: [(13099, 1, 2)],
9608635386179: [(157554773, 1, 2)],
42206017258801513715024452701017: [(9608635386179, 1, 2), (520361, 1, 2)]
}
FACTORS = {
7: {1037893581060894515813304376275946144704618649:1},
8: {7:1,103:1,239:1,257:1,96001:1,1010829362033:1,1812235659388327281857372319617:1},
9: {19:3,229:2,797:1,7351:1,101039657659174291:1,258626502684745576467148573105093805071851461:1},
10: {1303:1,2621:1,109453:1,337949:1,109386611:1,129482728939:1,31295764021:1,9940159746233:1,42206017258801513715024452701017:1}
}
@lru_cache(None)
def prove(n):
    if n<=10**9:
        assert n>=2 and all(n%d for d in range(2,isqrt(n)+1)); return
    fs=CERT[n]; F=prod(q**e for q,e,a in fs)
    assert len({q for q,e,a in fs})==len(fs) and F*F>n and (n-1)%F==0
    for q,e,a in fs:
        assert e>=1 and q<n
        prove(q)
        assert pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1
for n,fs in FACTORS.items():
    assert outside_bad(n)==prod(p**e for p,e in fs.items())
    for p in fs:prove(p)
    repeated={p:e for p,e in fs.items() if e>1}
    assert repeated==({19:3,229:2} if n==9 else {})
    print('ORDER',n,'factors',fs,'all prime by certificates')
for p in (19,229):
    roots=[]
    for a in range(p):
        if D.eval(a)%p or f(9).eval(a)%p:continue
        assert D.diff().eval(a)%p
        b=(a-p*((int(D.eval(a))//p)*pow(int(D.diff().eval(a))%p,-1,p)%p))%(p*p)
        y2=a*(a*a-2*a+2)%p
        z=int(f(9).eval(b)%(p*p));chi=pow(y2,(p-1)//2,p)
        roots.append((a,b,z,chi))
        assert chi==p-1 or z!=0
    assert roots
    print('ORDER 9 LIFTS',p,roots)
assert all(20353%d for d in range(2,isqrt(20353)+1))
print('20353 prime by trial division')
print('TARGET ORDERS 7..10 EXCLUDED; all checks passed')
