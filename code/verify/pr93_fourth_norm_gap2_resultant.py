"""Gap-two H/H overlap: exact resultant and ternary residue replay."""
from math import prod,gcd
import sympy as s
x,w,t=s.symbols('x w t')
co=[46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]
N=sum(c*t**(8-i) for i,c in enumerate(co))
G=N.subs(t,1-x).expand()
q=(4*x-1)**2*w*w-2*(4*x*x+17*x+8)*w+(x-8)**2
R=s.resultant(q,G.subs(x,w),w)
D=int(s.resultant(G,R,x))
C=18724463851963152156266079366447759200824376227831616125218257083102457483705246439720278914727
fac={2:42,3:37,5:6,17:1,23:2,29:2,61:1,197:2,3581:1,1185819221:1}
assert D==prod(p**a for p,a in fac.items())*C*C
assert all(s.isprime(p) for p in fac)
assert gcd(C,prod(fac))==1
assert C%4==3 and pow(2,C-1,C)!=1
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
def v(n,e):
    h=H(n,3**e)
    if not h:return e
    a=0
    while h%3==0:a+=1;h//=3
    return a
fixed=[];unc=[]
for n in range(81):
    e=5 if n%3==0 else 4
    f=5 if (n+2)%3==0 else 4
    a,b=v(n,e),v(n+2,f)
    if (a<e and a%2==0) or (b<f and b%2==0):continue
    if a<e and b<f:fixed.append(n)
    else:unc.append((n,a,b,e,f))
assert len(fixed)==30
assert unc==[(4,1,5,4,5),(6,5,3,5,4),(73,3,5,4,5),(75,5,1,5,4)]
print('Resultant, prime factors, composite witness, mod23 and ternary residue checks PASS')
print('30 fixed odd-pair residues mod81:',fixed)
print('4 simple ternary tails:',unc)
