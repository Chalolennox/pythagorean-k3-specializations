"""Relative order and conductor calculation for the final level-two isogeny.
Usage: python neutrality_level2_final_conductors.py [branch [k delta]]
Depends on neutrality_eligibility_local_conductors.py, SymPy, NumPy.
Repackaged from executed local scripts; last factor was replayed separately
after the full run reached the execution limit. Integer array arithmetic.
"""
import sympy as s,numpy as np,itertools,math,sys
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.numberfields import prime_decomp
from sympy.polys.numberfields.modules import PowerBasis
from sympy.polys.matrices import DomainMatrix
from neutrality_eligibility_local_conductors import D,Z,disc,coord as kcoord,mult as kmult,x,rad,lattice as klattice
one=kcoord(Z.parent.element_from_rational(1));tt=kcoord(Z.parent.element_from_poly(s.Poly(x,x)))
u=kcoord(Z.parent.element_from_poly(s.Poly(1+x*x,x)))
def kmul(a,b):return np.einsum('...i,...j,ijk->...k',a,b,kmult,optimize=True)
def pmul(a,b,H):
    a0,a1=a[...,:6],a[...,6:];b0,b1=b[...,:6],b[...,6:]
    return np.concatenate((kmul(a0,b0)+kmul(kmul(a1,b1),H),kmul(a0,b1)+kmul(a1,b0)),axis=-1)
def order(e):
    H=2**e*u;target=7 if e==0 else 8;C=s.eye(12);den=1
    vs=np.array(list(itertools.product(range(2),repeat=12)),dtype=np.int64)
    while s.Rational(den**12,abs(C.det()))<2**target:
        v=vs@np.array(C).astype(np.int64).T;a,b=v[:,:6],v[:,6:]
        v=v[np.all(a%den==0,axis=1)];a,b=v[:,:6],v[:,6:]
        n=kmul(a,a)-kmul(kmul(b,b),H)
        v=v[np.all(n%(4*den*den)==0,axis=1)];assert len(v)>1
        C=hermite_normal_form((2*C).row_join(s.Matrix(v.T.tolist())));den*=2
        idx=s.Rational(den**12,abs(C.det()));print('order',e,'index',idx,'den',den,flush=True)
        assert idx<=2**target
    assert s.Rational(den**12,abs(C.det()))==2**target
    zp=np.concatenate((tt,one));p=np.concatenate((one,np.zeros(6,dtype=np.int64)));powers=[]
    for i in range(12):powers.append(p.tolist());p=pmul(p,zp,H)
    P=s.Matrix(powers).T;t=s.Symbol('t')
    f=s.Poly(s.resultant(D.as_expr().subs(x,t),(x-t)**2-2**e*(1+t*t),t),x)
    assert f.is_irreducible
    assert P*s.Matrix([int(v) for v in f.all_coeffs()[1:][::-1]])+s.Matrix(p.tolist())==s.zeros(12,1)
    PB=PowerBasis(f);M=P.inv()*C/den
    dd=s.ilcm(*[v.q for v in M]);M=hermite_normal_form(s.Matrix(12,12,[int(v*dd) for v in M]))
    ZK=PB.submodule_from_matrix(DomainMatrix.from_Matrix(M).convert_to(s.ZZ),denom=int(dd))
    DK=abs(f.discriminant())*s.Rational(M.det(),dd**12)**2
    assert DK==disc*[394896384,6318342144][e]
    ZK.compute_mult_tab();print('field',e,'disc',DK,'order',ZK,flush=True)
    return ZK,DK,P,H
def make(e,only=None):
    ZK,DK,Pmat,H=order(e);M=ZK.QQ_matrix.to_Matrix();inv=M.inv()
    C=Pmat*M;den=s.ilcm(*[v.q for v in C]);Ci=s.Matrix(12,12,[int(v*den) for v in C]);Cinv=Ci.inv()*den
    def coord(v):
        r=Cinv*s.Matrix(list(map(int,v)));assert all(a.q==1 for a in r)
        return np.array(list(map(int,r)),dtype=np.int64)
    Ci_np=np.array(Ci).astype(np.int64);mult=[]
    for i in range(12):
        line=[]
        for j in range(12):
            r=Cinv*s.Matrix(pmul(Ci_np[:,i],Ci_np[:,j],H).tolist())/(den*den)
            assert all(a.q==1 for a in r);line.append(list(map(int,r)))
        mult.append(line)
    mult=np.array(mult,dtype=np.int64)
    def mul(a,b):return np.einsum('...i,...j,ijk->...k',a,b,mult,optimize=True)
    one12=coord(np.concatenate((one,np.zeros(6,dtype=np.int64))))
    t=coord(np.concatenate((tt,np.zeros(6,dtype=np.int64))))
    v=coord(np.concatenate((np.zeros(6,dtype=np.int64),one)))
    w=2*(v-t) if e==0 else 2*mul(one12-t,one12+t+v)
    def Lmat(gens):
        I=np.eye(12,dtype=np.int64);a=np.concatenate([mul(I,g).T for g in gens],axis=1)
        return np.array(hermite_normal_form(s.Matrix(a.tolist())),dtype=np.int64)
    def from_sympy(p):
        ans=[]
        for pr in prime_decomp(p,ZK=ZK,dK=DK):
            Bm=inv*pr.as_submodule().QQ_matrix.to_Matrix();assert all(a.q==1 for a in Bm)
            Bm=hermite_normal_form(s.Matrix(12,12,[int(a) for a in Bm]))
            ans.append((pr.e,pr.f,np.array(Bm,dtype=np.int64)))
        return ans
    primes={}
    for p in [2,23]:
        primes[p]=from_sympy(p);print('primes',e,p,[(ee,f) for ee,f,L in primes[p]],flush=True)
    p=3;ls=[]
    for pr in prime_decomp(p,ZK=Z,dK=disc):
        G=klattice(pr,1)
        gs=[coord(np.concatenate((G[:,i],np.zeros(6,dtype=np.int64)))) for i in range(6)]
        if e==0:ls.append((3,2,Lmat(gs)))
        else:
            for v0 in [1,-1]:ls.append((3,1,Lmat(gs+[v-v0*one12])))
    primes[3]=ls
    for p,ls in primes.items():
        assert sum(ee*f for ee,f,L in ls)==12
        for ee,f,L in ls:assert math.prod(L.diagonal())==p**f
    def reduce(a,L):
        a=a.copy()
        for j in range(11,-1,-1):a-=(a[...,j]//L[j,j])[...,None]*L[:,j]
        return a
    def powmod(a,k,L):
        r=one12
        while k:
            if k&1:r=reduce(mul(a,r),L)
            a=reduce(mul(a,a),L);k//=2
        return r
    def liftroot(h,p,ee,f,L):
        mats={0:np.eye(12,dtype=np.int64),1:L}
        def get(n):
            if n not in mats:
                M=get(n-1);a=np.concatenate([mul(M.T,g).T for g in L.T],axis=1)
                mats[n]=np.array(hermite_normal_form(s.Matrix(a.tolist())),dtype=np.int64)
                assert math.prod(mats[n].diagonal())==p**(n*f)
            return mats[n]
        val=0
        while not np.any(reduce(h,get(val+1))):val+=1
        if val%2:return val,2*ee+1 if p==2 else 1,0
        if p!=2 and val==0:
            c=powmod(reduce(h,L),(p**f-1)//2,L)
            assert not np.any(reduce(c-one12,L)) or not np.any(reduce(c+one12,L))
            return val,0,1 if not np.any(reduce(c-one12,L)) else -1
        limit=val+(2*ee+1 if p==2 else 1);roots=np.zeros((1,12),dtype=np.int64);maxd=0
        for j in range(1,limit+1):
            M=get(j);Mprev=get(j-1);D=s.Matrix(Mprev.tolist()).inv()*s.Matrix(M.tolist())
            assert all(a.q==1 for a in D)
            D=np.array(hermite_normal_form(s.Matrix(12,12,[int(a) for a in D])),dtype=np.int64)
            rep=np.array(list(itertools.product(*[range(k) for k in D.diagonal()])),dtype=np.int64)@Mprev.T
            z=(roots[:,None,:]+rep[None,:,:]).reshape(-1,12);sq=mul(z,z)-h
            roots=reduce(z[~np.any(reduce(sq,M),axis=1)],M)
            if not len(roots):break
            maxd=j-val
        if p!=2:return val,0,1 if maxd else -1
        if maxd>=2*ee:return val,0,1 if maxd>2*ee else -1
        assert maxd%2==1,(val,maxd,ee)
        return val,2*ee-maxd+1,0
    exps=[[(32,12),(38,14),(20,16),(38,14),(32,12),(38,14),(32,16),(26,14)],[(36,14),(42,12),(40,14),(42,16),(40,14),(42,12),(36,14),(42,16)]]
    for k in [0,1]:
        for j,(name,delta) in enumerate([('1',one),*rad.items()]):
            if only is not None and (k,name)!=only:continue
            h=2**k*mul(w,coord(np.concatenate((delta,np.zeros(6,dtype=np.int64)))))
            Q=int(DK);loc=[]
            for p,ls in sorted(primes.items()):
                for ee,f,L in ls:
                    val,d,c=liftroot(h,p,ee,f,L);Q*=p**(f*d);loc.append((p,ee,f,val,d,c))
            a,b=exps[e][4*k+j];assert Q==2**a*3**b*23**4
            for p,v0 in [(2,12+12*k+4*e+2*{'1':0,'Y':7,'G':8,'YG':15}[name]),(3,12*e+2*{'1':0,'Y':3,'G':6,'YG':9}[name])]:
                assert sum(f*v for pp,ee,f,v,d,c in loc if pp==p)==v0
            print('factor',e,k,name,'conductor',Q,s.factorint(Q),'locals',loc,flush=True)
if __name__=='__main__':
    branches=[int(sys.argv[1])] if len(sys.argv)>1 else [0,1]
    for e in branches:make(e,(int(sys.argv[2]),sys.argv[3]) if len(sys.argv)>3 else None)
