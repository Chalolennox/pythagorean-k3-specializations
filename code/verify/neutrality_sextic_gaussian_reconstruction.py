"""Run with cubic_artin_zero_ordinates.csv and sextic_hecke_zero_ordinates.csv.
Requires mpmath, NumPy, SciPy, SymPy, matplotlib. Outputs combined ordinates and plot.
Numerical, not certified error bounds.
"""
import numpy as np,math,csv,mpmath as mp,matplotlib.pyplot as plt
from scipy.special import digamma
from sympy import Poly,symbols,factor_list,primerange
from sympy.polys.numberfields import round_two,prime_decomp
x=symbols('x');D=Poly(x**6-30*x**4-24*x*x-1,x);C=Poly(x**3-6*x-3,x)
def read(path):return np.array([float(r['approx_ordinate']) for r in csv.DictReader(open(path))])
R=read('sextic_hecke_zero_ordinates.csv');A=read('cubic_artin_zero_ordinates.csv');A=A[A<240]
mp.mp.dps=18;Z=[]
for j in range(1,200):
    t=float(mp.im(mp.zetazero(j)))
    if t>=240:break
    Z.append(t)
Z=np.array(Z);assert (len(Z),len(A),len(R))==(102,448,707)
zeros=np.concatenate([R,A,Z])
with open('sextic_combined_zero_ordinates.csv','w') as f:
    w=csv.writer(f);w.writerow(['factor','approx_ordinate']);w.writerows(sorted([('Riemann',t) for t in Z]+[('cubic_Artin',t) for t in A]+[('sextic_quadratic_Hecke',t) for t in R],key=lambda a:a[1]))
Q=24681024;sigma=48.;t=np.arange(0,8*sigma+.025,.05)
integrand=np.exp(-t*t/(2*sigma*sigma))*(np.log(Q)-6*np.log(np.pi)+np.real(4*digamma((.5+1j*t)/2)+2*digamma((1.5+1j*t)/2)))
integrand[0]/=2;integrand[-1]/=2
def spectral(xs):
    y=np.log(np.asarray(xs));scale=np.sqrt(2*np.pi)/sigma
    s=-2*scale*(np.cos(np.outer(y,zeros))@np.exp(-zeros**2/(2*sigma*sigma)))
    pole=scale*2*np.exp(1/(8*sigma*sigma))*np.cosh(y/2)
    arch=scale*.05/np.pi*(np.cos(np.outer(y,t))@integrand)
    return s,pole+arch+s
ram={}
for f in [C,D]:
    ZK,d=round_two(f)
    for p in [2,3,23]:ram[f,p]=[a.f for a in prime_decomp(p,ZK=ZK,dK=d)]
def deg(f,p):return ram[f,p] if (f,p) in ram else [a.degree() for a,e in factor_list(f,modulus=p)[1] for _ in range(e)]
def points(B):
    l=[]
    for p in primerange(2,B+1):
        ds,cs=deg(D,p),deg(C,p);j=1;n=p
        while n<=B:
            d=sum(a for a in ds if j%a==0);c=sum(a for a in cs if j%a==0);h=math.log(p)/math.sqrt(n)
            l.append((n,h,(c-1)*h,(d-c)*h,d*h));n*=p;j+=1
    return np.array(sorted(l))
pts=points(400)
def blurred(xs):
    y=np.log(np.asarray(xs));n=np.log(pts[:,0])
    return (np.exp(-sigma*sigma*(y[:,None]-n[None,:])**2/2)+np.exp(-sigma*sigma*(y[:,None]+n[None,:])**2/2))@pts[:,4]
xx=np.linspace(2,90,8000)
raw,corrected=np.concatenate([np.stack(spectral(a)) for a in np.array_split(xx,32)],axis=1);expected=blurred(xx)
print('Gaussian corrected mean/max error',np.mean(abs(corrected-expected)),max(abs(corrected-expected)))
print('raw mean error',np.mean(abs(raw-expected)))
fig,ax=plt.subplots(figsize=(12,4.8),layout='constrained');ax.plot(xx,raw,label='Zeros only',alpha=.65);ax.plot(xx,corrected,label='Zeros + pole and gamma terms');ax.plot(xx,expected,'--',label='Independent Gaussian-smoothed arithmetic',color='black');ax.legend();ax.set(xlabel='x',ylabel='Gaussian spike height',title='Complete sextic spectrum: explicit-formula correction');ax.grid(alpha=.15);fig.savefig('sextic_gaussian_corrected_spectrum.png',dpi=160)
def wave(xs,r,U):
    r=r[r<U];return -4*np.pi/U*(np.cos(np.outer(np.log(np.asarray(xs)),r))@(1-r/U))
for B in [20,40,80]:
    p=points(B);xx=p[:,0]
    print('triangular MAE',B,[(U,np.mean(abs(wave(xx,R,U)-p[:,3])),np.mean(abs(wave(xx,Z,U)+wave(xx,A,U)+wave(xx,R,U)-p[:,4]))) for U in (80,160,240)])
