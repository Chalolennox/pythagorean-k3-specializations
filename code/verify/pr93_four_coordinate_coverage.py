from sympy import primerange,primitive_root
from math import gcd,isqrt

def add(A,B,p):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x-4*x+2)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l+2-x-u)%p;return z,(l*(x-z)-y)%p

def orbit(p):
    A=None; pts=[None]
    while True:
        A=add(A,(1,1),p)
        if A is None:break
        pts.append(A)
    return pts

def getsets(p,pts):
    r=len(pts); idx={}
    for i in range(1,2*r,2):
        a=pts[i%r]
        if a and a[0] and a[1]:idx.setdefault(a[0],i)
    L=(p-1)//2; g=pow(int(primitive_root(p)),2,p);logs={};x=1
    for j in range(L):logs[x]=j;x=x*g%p
    assert all(x in logs for x in idx)
    mask=sum(1<<j for j in {logs[x] for x in idx}); full=(1<<L)-1
    def rot(s,k):return ((s<<k)|(s>>(L-k)))&full
    diff=0
    for x in idx:diff|=rot(mask,(-logs[x])%L)
    def sums(S):
        out=0
        for i in range(L):
            if S>>i&1:out|=rot(S,i)
            if out==full:break
        return out
    four=sums(diff)
    M=sum(1 for i in range(1,2*r,2) if pts[i%r] and pts[i%r][0] and pts[i%r][1])
    if r%2==0:M//=2
    assert 2*len(idx)>=M>=len(idx)
    return idx,logs,diff,four,M

def bval(t,p):return (-t*(t**3-30*t+2))%p

def D(t):return t**6-30*t**4-24*t*t-1

def witness(idx,b,p):
    quot={a*pow(c,-1,p)%p:(i,j) for a,i in idx.items() for c,j in idx.items()}
    for a,(i,j) in quot.items():
        target=b*pow(a,-1,p)%p
        if target in quot:return i,j,*quot[target]

if __name__=='__main__':
    for p in [307,12281,2089,2477,1229,12113,11369]:
        pts=orbit(p);idx,logs,two,four,M=getsets(p,pts);L=(p-1)//2
        print('case',p,len(pts),M,len(idx),two.bit_count(),four.bit_count(),L,'criterion4',M**3>2*L*(2*(isqrt(p)+1)+2)**2)
    total=cert=bad=hits=fail2=fail4=0;examples=[]; general=[]
    for p in primerange(5,2000):
        if p==23:continue
        pts=orbit(p);idx,logs,two,four,M=getsets(p,pts);L=(p-1)//2
        total+=1
        if M**3>2*L*(2*(isqrt(p)+1)+2)**2:
            cert+=1; assert four.bit_count()==L
        for x,n in idx.items():
            t=(1-x)%p;b=bval(t,p)
            if D(t)%p or b not in logs:continue
            hits+=1;j=logs[b]
            if not(two>>j&1):
                fail2+=1
                if not(four>>j&1):fail4+=1
                elif len(examples)<8:
                    w=witness(idx,b,p);examples.append((p,n,b,len(pts),w))
        if four.bit_count()!=L:bad+=1
        if two.bit_count()<L and four.bit_count()==L and len(general)<5:
            j=next(i for i in range(L) if not(two>>i&1));b=next(x for x,i in logs.items() if i==j);general.append((p,b,len(pts),two.bit_count(),L,witness(idx,b,p)))
    print('scan',total,cert,bad,hits,fail2,fail4,'examples',examples,'general',general)
