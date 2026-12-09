"""Numerical zero spectrum of the S3 cubic subfield, conductor 621.
Python 3, NumPy, SciPy, SymPy. Numerical sign changes; NOT certified complete zeros.
Run python neutrality_cubic_artin_zeros.py; outputs CSV and arithmetic comparison.
"""
import numpy as np, math, csv
from scipy.special import kv
from scipy.optimize import brentq
from sympy import primerange
N=14000
coef=np.ones(N+1,dtype=np.int64);coef[0]=0
def rootcount(p):
    return sum((a*a*a-6*a-3)%p==0 for a in range(p))
def trace(p,j):
    if p==3:return 0
    if p==23:return 1
    c=rootcount(p)
    return 2 if c==3 else (2 if j%2==0 else 0) if c==1 else (2 if j%3==0 else -1)
for p in primerange(2,N+1):
    typ='ram3' if p==3 else 'ram23' if p==23 else {0:'inert',1:'trans',3:'split'}[rootcount(p)]
    pp=p;j=1
    while pp<=N:
        v=0 if typ=='ram3' else 1 if typ=='ram23' else j+1 if typ=='split' else int(j%2==0) if typ=='trans' else (1,-1,0)[j%3]
        ix=np.arange(pp,N+1,pp);ix=ix[ix%(pp*p)!=0];coef[ix]*=v
        pp*=p;j+=1

def calculate(theta,h,Tmax):
    # Mellin kernel f(u)=4 e^(u/2) sum a_n K0(2pi n exp(u)/sqrt(621)).
    # Shift u -> u+i theta, use even functional equation and real coefficients.
    n=np.arange(1,N+1);nz=coef[1:]!=0;n=n[nz];a=coef[1:][nz]
    U=math.log(50/(2*math.pi/math.sqrt(621)*math.cos(theta)))+.1
    u=np.arange(0,U+h/2,h);f=np.zeros(len(u),complex)
    for j,v in enumerate(u):
        c=2*math.pi/math.sqrt(621)*np.exp(v+1j*theta)
        keep=(c.real*n<47)
        f[j]=4*np.exp((v+1j*theta)/2)*np.dot(a[keep],kv(0,c*n[keep]))
    f[0]/=2
    def z(t):return float(2*h*np.real(np.dot(f,np.exp(1j*t*u))))
    ts=np.arange(0,Tmax+.001,.05);vals=np.array([z(t) for t in ts]);roots=[]
    for i in range(len(ts)-1):
        if vals[i]*vals[i+1]<0:roots.append(brentq(z,ts[i],ts[i+1],xtol=1e-11))
    return np.array(roots)
if __name__=='__main__':
    r=calculate(1.545,.0025,320)
    s=calculate(1.55,.002,320)
    assert len(r)==len(s)==626
    print('count',len(r),'max agreement difference',max(abs(r-s)))
    assert max(abs(r-s))<1e-7
    with open('cubic_artin_zero_ordinates.csv','w') as f:
        w=csv.writer(f);w.writerow(['index','approx_ordinate']);w.writerows((i+1,format(x,'.10f')) for i,x in enumerate(s))
    def wave(x,T):
        rr=s[s<T]
        return -4*np.pi/T*(np.cos(np.outer(np.log(np.asarray(x)),rr))@(1-rr/T))
    for p in [5,7,11,19,23,47,53,73,83,89,113,137,149,151]:
        print(p,trace(p,1)*math.log(p)/math.sqrt(p),*[wave([p],T)[0] for T in [80,160,320]])
    for lim in [20,40,80]:
        pts=[]
        for p in primerange(2,lim+1):
            n=p;j=1
            while n<=lim:
                pts.append((n,trace(p,j)*math.log(p)/math.sqrt(n)));n*=p;j+=1
        xx,yy=map(np.array,zip(*pts))
        print('MAE prime powers <=',lim,[(T,np.mean(abs(wave(xx,T)-yy))) for T in [80,160,320]])
