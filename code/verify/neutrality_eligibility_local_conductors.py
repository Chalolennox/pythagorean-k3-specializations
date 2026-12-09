"""Local conductor certificates for degree-six eligibility and first-isogeny factors.
Python 3 + SymPy + NumPy. Repackaging of executed local calculations.
Square-defect test uses the maximal order and ideal-power congruences.
"""
import sympy as s, numpy as np,itertools,math
from sympy.polys.numberfields import round_two,prime_decomp
from sympy.matrices.normalforms import hermite_normal_form
x=s.symbols('x');D=s.Poly(x**6-30*x**4-24*x*x-1,x)
Z,disc=round_two(D);assert disc==24681024
basis=Z.basis_element_pullbacks();ZM=Z.QQ_matrix.to_Matrix()
H={'Y':(1-x)*(1+x*x),'G':2*x*(1-x*x),'YG':(1-x)*(1+x*x)*2*x*(1-x*x)}
def coord(a):return np.array(list(map(int,Z.represent(a).to_Matrix())),dtype=np.int64)
mult=np.array([[coord(a*b) for b in basis] for a in basis])
rad={k:coord(Z.parent.element_from_poly(s.Poly(v,x))) for k,v in H.items()}

def lattice(P,n):
    M=ZM.inv()*(P.as_submodule()**n).QQ_matrix.to_Matrix()
    assert all(i.q==1 for i in M)
    return np.array(hermite_normal_form(s.Matrix(6,6,[int(x) for x in M]))).astype(np.int64)

def reduce(a,M):
    a=a.copy()
    for j in range(5,-1,-1):a-=(a[...,j]//M[j,j])[...,None]*M[:,j]
    return a

def local(P,h):
    mats={}
    def get(n):
        if n not in mats:mats[n]=lattice(P,n)
        return mats[n]
    v=0
    while not np.any(reduce(h,get(v+1))):v+=1
    if v%2:return v,2*P.e+1 if P.p==2 else 1,0
    n=v+(2*P.e+1 if P.p==2 else 1);M=get(n-v//2)
    size=math.prod(M.diagonal());assert size<=2000000,(P,n,size)
    r=np.array(list(itertools.product(*[range(k) for k in M.diagonal()])),dtype=np.int64)
    if v:r=r[~np.any(reduce(r,get(v//2)),axis=1)]
    sq=np.einsum('ni,nj,ijk->nk',r,r,mult,optimize=True)-h
    maxd=0
    for j in range(v+1,n+1):
        if not np.any(~np.any(reduce(sq,get(j)),axis=1)):break
        maxd=j-v
    if P.p!=2:return v,0,1 if maxd else -1
    if maxd>=2*P.e:return v,0,1 if maxd>2*P.e else -1
    assert maxd%2==1
    return v,2*P.e-maxd+1,0

def conductor(h):
    P=s.Poly(h,x,domain=s.QQ)
    norm=s.resultant(D,P.rem(D));assert set(s.factorint(abs(norm)))<={2,3}
    r=coord(Z.parent.element_from_poly(P));Q=disc;loc=[]
    for p in [2,3,23]:
        for pr in prime_decomp(p,ZK=Z,dK=disc):
            v,d,c=local(pr,r);Q*=p**(pr.f*d);loc.append((p,pr.e,pr.f,v,d,c))
    return Q,loc

if __name__=='__main__':
    H2={f'{e}_{k}':2**e*v for e in [0,1] for k,v in [('X',1-x),('U',1+x*x),('V',2*x*(1+x)),('W',2*x*(1-x**4))]}
    expected=[606560845824,909841268736,606560845824,606560845824,394896384,606560845824,56865079296,2369378304,6318342144,606560845824,909841268736]
    for (name,h),q in zip({**H,**H2}.items(),expected):
        Q,loc=conductor(h);assert Q==q
        print(name,Q,loc,flush=True)
    DL=disc*math.prod(expected[:3]);assert s.factorint(DL)=={2:62,3:28,23:8}
    for e in [0,1]:
        DM=DL*math.prod(expected[3+4*e:7+4*e]);assert DM==DL**2
    print('ELIGIBILITY AND FIRST ISOGENY CONDUCTORS PASS')
