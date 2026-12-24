"""Stdlib exact local checks for the PR93 review follow-up. Not default CI-wired."""
from math import gcd,isqrt

def D(t):return t**6-30*t**4-24*t*t-1
p=23
roots=[t for t in range(p) if D(t)%p==0];assert roots==[5,18]
for t in roots:
    A=(1-t*t)*pow(1+t*t,-1,p)%p;B=2*t*pow(1+t*t,-1,p)%p
    a=pow(A*B%p,11,p);b=pow(-6912*B%p,11,p)
    assert a==b and a in (1,22)
    print('p23',t,A,B,a,b)
for u,v,ps in [(3,4,(23,4241)),(5,12,(19,953261)),(1,24,(1747,113957))]:
    f=u**6-30*u**4*v*v-24*u*u*v**4-v**6
    assert f==-ps[0]*ps[1] and ps[0]!=ps[1]
    for q in ps:assert q>1 and all(q%d for d in range(2,isqrt(q)+1))
    print('squarefree seed',u,v,f,'PASS')
co=[46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665]
def H(n,m):
    def dbl(P):
        x,z=P;return ((x*x-2*z*z)**2%m,4*x*z*(x*x-2*x*z+2*z*z)%m)
    def add(P,Q):
        x,z=P;y,w=Q;return ((x*y-2*z*w)**2%m,(x*w-y*z)**2%m)
    a,b=(1,0),(1,1)
    for bit in bin(n)[2:]:
        c=add(a,b)
        if bit=='0':a,b=dbl(a),c
        else:a,b=c,dbl(b)
    x,z=a;assert gcd(gcd(x,z),m)==1
    u=(z-x)%m
    return sum(c*pow(u,8-i,m)*pow(z,i,m) for i,c in enumerate(co))%m
# Check n=0 separately: O has homogeneous H=46647 (v_3=2).
assert H(0,3**5)==46647%3**5
def val(n,e):
    h=H(n,3**e)
    if not h:return e
    a=0
    while h%3==0:a+=1;h//=3
    return a
fixed=[];unc=[]
for n in range(81):
    e=5 if n%3==0 else 4;f=5 if (n+2)%3==0 else 4
    a,b=val(n,e),val(n+2,f)
    if (a<e and a%2==0) or (b<f and b%2==0):continue
    if a<e and b<f:fixed.append(n)
    else:unc.append((n,a,b,e,f))
assert len(fixed)==30 and unc==[(4,1,5,4,5),(6,5,3,5,4),(73,3,5,4,5),(75,5,1,5,4)]
print('81 classes',len(fixed),unc,'PASS')
for n,a,b,e,f in unc:
    h=n if n%3==0 else n+2
    vals=[val(h+81*j,10) for j in range(3**5)]
    assert all(z>=5 for z in vals)
    for d in range(5):assert vals.count(5+d)==2*3**(4-d)
    assert vals.count(10)==1
    print('3-adic root disc',n,[vals.count(d) for d in range(5,11)],'PASS')
