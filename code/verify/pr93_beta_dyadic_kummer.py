"""Exact beta dyadic reciprocity and mixed Kummer strata; Python + SymPy."""
from sympy import factorint, primerange, sqrt_mod
from math import prod,isqrt
from collections import Counter

def W(n): return n if n%4 else -5*n
for m in range(128):
    assert (W(m+2)*W(m)**3-W(m-1)*W(m+1)**3-W(2*m+1))%64==0
    assert (W(m)*(W(m+2)*W(m-1)**2-W(m-2)*W(m+1)**2)-2*W(2*m))%128==0
    if m%2==0:
        assert (W(m+2)*W(m-1)**2-W(m-2)*W(m+1)**2)%32==(4 if m%4==0 else 12)
print('Ward residue checks and even doubling PASS')
w=[0,1,2,3,-20]
for n in range(5,201):
    m=n//2
    w.append(w[m+2]*w[m]**3-w[m-1]*w[m+1]**3 if n%2 else w[m]*(w[m+2]*w[m-1]**2-w[m-2]*w[m+1]**2)//2)
def vp(x,p):
    k=0
    while x%p==0:x//=p;k+=1
    return k
def ch2(x):return 1 if x%8 in (1,7) else -1
def strip(x):return abs(x)//(2**vp(x,2)*3**vp(x,3))
for n in range(1,201):
    k=vp(n,2);u=n//2**k
    assert vp(w[n],2)==k and vp(w[n],3)==vp(n,3)
    assert (w[n]//2**k)%8==u*(3 if k>=2 else 1)%8
    assert ch2(strip(w[n]))==(-1 if k>=2 else 1)*ch2(strip(w[u]))
print('exact normalized EDS indices 1..200 PASS')
for m in range(1,19):
    f=factorint(abs(w[m]));assert prod(p**e for p,e in f.items())==abs(w[m])
    bit=sum(e for p,e in f.items() if p%8==5)%2
    assert bit==int(m%4==0)
    print(m,bit,[(int(p),e) for p,e in f.items() if p%8==5])
print('p=5 mod8 weighted parity through index 18 PASS')

def add(A,B,p,a,b):
    if A is None:return B
    if B is None:return A
    x,y=A;u,v=B
    if x==u and (y+v)%p==0:return None
    l=((3*x*x+2*a*x+b)*pow(2*y,-1,p) if x==u else (v-y)*pow(u-x,-1,p))%p
    z=(l*l-a-x-u)%p
    return z,(l*(x-z)-y)%p
def order(P,p,a,b):
    h=p+1+2*(isqrt(p)+1);k=isqrt(h)+1
    D={};A=None
    for j in range(k):
        if j and A is None:return j
        D[A]=j;A=add(A,P,p,a,b)
    B=A
    for i in range(1,h//k+2):
        if B in D:return i*k-D[B]
        B=add(B,A,p,a,b)
    raise AssertionError
def mult(n,P,p,a,b):
    A=None
    while n:
        if n&1:A=add(A,P,p,a,b)
        P=add(P,P,p,a,b);n//=2
    return A
def ch(a,p):return 1 if pow(a%p,(p-1)//2,p)==1 else -1
C=Counter(); ex={};total=0
for p in primerange(5,100000):
    if p%8!=1:continue
    p=int(p);total+=1
    r=order((1,1),p,-2,2);s=order((2,4),p,4,-4)
    for t,P,a,b in ((r,(1,1),-2,2),(s,(2,4),4,-4)):
        assert mult(t,P,p,a,b) is None
        assert all(mult(t//int(q),P,p,a,b) is not None for q in factorint(t))
    assert s in (r,2*r)
    k=1 if p%16==1 else -1
    l=1 if pow(2,(p-1)//4,p)==1 else -1
    d=int(sqrt_mod(2,p));assert ch(2+d,p)==k and ch(d,p)==l
    if r%2:
        if s==r:typ='B';assert k==1
        else:typ='C';assert l==1
    elif r%4==2:
        if mult(r//2,(1,1),p,-2,2)==(0,0):typ='T';assert s==r
        else:typ='G';assert s==2*r
        assert k==l
    else:typ='higher'
    if k!=l:assert r%2==1 and typ==('B' if k==1 else 'C')
    if k==l==-1:assert r%2==0
    C[p%16,l,typ]+=1;ex.setdefault((p%16,l,typ),(p,r,s))
print('checked',total)
for a in (1,9):
    for b in (1,-1):
        print(a,b,[(t,C[a,b,t],ex.get((a,b,t))) for t in ('B','C','T','G','higher')])
