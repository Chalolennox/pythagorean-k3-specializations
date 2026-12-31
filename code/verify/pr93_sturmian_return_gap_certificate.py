from fractions import Fraction as F
from math import isqrt
from collections import Counter
import sympy as s

t=s.symbols('t')
N=46647*t**8+11663*t**7-92304*t**6-11634*t**5-54*t**4-11640*t**3+92376*t**2+11665*t-46665
f=s.Poly(N,t,modulus=43).monic()
assert f.degree()==8 and f.is_irreducible
R=int(s.resultant(N,(1-t)*(1+t*t),t))
assert R==1123200 and s.factorint(R)[13]==1 and 46647%13
# root isolation with rational signs (global real root count)
def ev(x):return sum(F(int(c))*x**(8-i) for i,c in enumerate(s.Poly(N,t).all_coeffs()))
aa=(F('-1.041932114578'),F('-1.041932114576'))
bb=(F('0.958646949744'),F('0.958646949746'))
assert s.Poly(N,t).count_roots(-s.oo,s.oo)==2
for lo,hi in (aa,bb):assert ev(lo)*ev(hi)<0

# Interval helpers
def add(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,b):return tuple(sorted((a[0]*b,a[1]*b)))
def div(a,b):
 assert b[0]>0
 return min(x/y for x in a for y in b),max(x/y for x in a for y in b)
def sqrt_bounds(a):
 S=10**13
 lo=isqrt(a[0].numerator*S*S//a[0].denominator)
 hi=isqrt(a[1].numerator*S*S//a[1].denominator)+1
 return F(lo,S),F(hi,S)

# Midpoint quadrature of 2/sqrt(P_j(u)), 0<=u<=U<=1;
# both second derivatives <=2000. Integer square roots
# enclose each sample to 10^-13; no floating-point logic.
M=100000; S=10**13
def quad(U,j):
 assert 0<=U<=1
 D=2*M*U.denominator; d2=D*D;d4=d2*d2
 su=0
 for i in range(M):
  n=(2*i+1)*U.numerator; n2=n*n;n4=n2*n2
  pn=(n4-2*n2*d2+2*d4) if j==0 else (2*n4-2*n2*d2+d4)
  su+=isqrt(4*S*S*d4//pn)
 low=U*F(su,M*S)
 err=F(2000,24*M*M)*U**3
 return low-err,low+U/S+err
def quad_interval(U,j):return quad(U[0],j)[0],quad(U[1],j)[1]
one=(F(1),F(1))
I0=quad(F(1),0);I1=quad(F(1),1);I=add(I0,I1)
den=scale(I,2)
h=div(I1,den)
a=div(quad_interval(sqrt_bounds(div(one,add(one,scale(aa,-1)))),1),den)
c=add((F(1,2),F(1,2)),scale(div(quad_interval(sqrt_bounds(add(one,scale(bb,-1))),0),den),-1))
print('h,a,c interval enclosures (display rounded)',*[tuple(float(x) for x in q) for q in (h,a,c)])

# Six endpoints are affine expressions in a,c,h.
# b=1/2-h and 1-b=1/2+h, so symbolic equality is exact.
E=[(1,0,0,F(0)),(0,0,-1,F(1,2)),(0,1,0,F(0)),(0,-1,0,F(1)),(0,0,1,F(1,2)),(-1,0,0,F(1))]
def enclose(expr):
 i,j,k,d=expr
 return add(add(add(scale(a,i),scale(c,j)),scale(h,k)),(d,d))
def modexpr(e):
 lo,hi=enclose(e)
 assert lo//1==hi//1
 return (*e[:3],e[3]-lo//1)
def partition(L):
 D={}
 for k in range(L):
  for i,j,l,d in E:
   e=modexpr((i,j,l-2*k,d))
   D.setdefault(e,[]).append(k)
 order=sorted(D,key=lambda e:sum(enclose(e)))
 bounds=[enclose(e) for e in order]
 assert all(bounds[i][1]<bounds[i+1][0] for i in range(len(bounds)-1))
 assert bounds[0][0]>0 and bounds[-1][1]<1
 # At x=0 determine word from interval membership independently.
 w=0
 B=[enclose(e) for e in E]
 for k in range(L):
  q=enclose(modexpr((0,0,2*k,F(0))))
  assert all(q[1]<lo or q[0]>hi for lo,hi in B)
  if sum(q[0]>hi for lo,hi in B)%2:w|=1<<k
 first=w; words={w}; cells=[]
 for i,e in enumerate(order):
  for k in D[e]:w^=1<<k
  words.add(w)
  nxt=order[(i+1)%len(order)]
  length=tuple(nxt[j]-e[j]+(1 if j==3 and i==len(order)-1 else 0) for j in range(4))
  cells.append((w,length))
 assert first==w
 maxmesh=max([bounds[i+1][1]-bounds[i][0] for i in range(len(bounds)-1)]+[1+bounds[0][1]-bounds[-1][0]])
 return words,len(order),maxmesh,cells
W,C,mesh,cells=partition(23)
assert C==116
assert all(w&((1<<22)-1) for w in W), '22 zeros possible'
gaps=Counter()
for w in W:
 if w&1:
  assert w>>1
  j=(w&~1 & -(w&~1)).bit_length()-1
  gaps[j]+=1
assert set(gaps)=={5,8,9,17,22}
print('23-block words:',len(W),'cut count:',C,'first return gaps:',dict(sorted(gaps.items())))
masses={}
for w,length in cells:
 if w&1:
  j=(w&~1 & -(w&~1)).bit_length()-1
  masses[j]=tuple(x+y for x,y in zip(masses.get(j,(0,0,0,F(0))),length))
gamma=tuple(sum(m[j] for m in masses.values()) for j in range(4))
assert gamma==(-2,-2,-2,F(2))
# sum length*gap =1 by first return covering (here check affine form)
assert tuple(sum(k*m[j] for k,m in masses.items()) for j in range(4))==(0,0,0,1)
for k,m in sorted(masses.items()):
 prop=div(enclose(m),enclose(gamma))
 print('gap',k,'mass coefficients (a,c,h,1)',m,'conditional frequency interval',tuple(float(x) for x in prop))
W,C,mesh,cells=partition(200)
assert C==1001 and len(W)==1001
B=[enclose(e) for e in E]
min_sep=min([B[i+1][0]-B[i][1] for i in range(5)]+[1+B[0][0]-B[-1][1]])
assert mesh<min_sep
print('200-block exact complexity:',len(W),'mesh upper:',float(mesh),'boundary gap lower:',float(min_sep))
print('CERTIFIED GAP AND COMPLEXITY PASS')
