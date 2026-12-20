from fractions import Fraction
from math import gcd, comb
from time import perf_counter
from sympy import kronecker_symbol

def polynomial(k,M):
    if k==1:return [M*M,-6*M,6]
    if k==2:return [0,M*M,-3*M,2]
    if k==4:return [0,-M**4,0,10*M*M,-15*M,6]
    if k==8:return [0,-3*M**8,0,20*M**6,0,-42*M**4,0,60*M*M,-45*M,10]
    raise ValueError(k)

def ev(P,x):
    z=0
    for y in reversed(P):z=z*x+y
    return z

def masked_direct(k,N,chi):
    q=len(chi);P=polynomial(k,N*q)
    return sum(chi[a%q]*ev(P,a) for a in range(N*q) if gcd(a,N)==1)

def masked_fast(k,N,chi):
    q=len(chi);assert gcd(q,N)==1
    P=polynomial(k,N*q);d=len(P)-1
    M=[sum(y*b**j for b,y in enumerate(chi)) for j in range(d+1)]
    choose=[[comb(j,i) for i in range(j+1)] for j in range(d+1)]
    # H_c(a)=sum_b chi(b+c) P(a+N*b); local shift of moments O(d^2).
    H=[];powers=[N**j for j in range(d+1)]
    for c in range(q):
        H.append([sum(P[j]*choose[j][i]*powers[j-i]*M[j-i] for j in range(i,d+1)) for i in range(d+1)])
        M=[sum(choose[j][i]*(-1)**(j-i)*M[i] for i in range(j+1))+
           chi[c]*((q-1)**j-(-1)**j) for j in range(d+1)]
    inv=pow(N,-1,q) if q>1 else 0
    return chi[N%q]*sum(ev(H[(a*inv)%q],a) for a in range(N) if gcd(a,N)==1)

def ch(D):
    if D==1:return [1]
    return [int(kronecker_symbol(D,a)) for a in range(abs(D))]

def B(k,N,D):
    chi=ch(D)
    return Fraction(masked_fast(k,N,chi),N*masked_fast(k,1,chi))

def v2(x):
    n=abs(x.numerator);d=x.denominator
    assert n
    return (n&-n).bit_length()-(d&-d).bit_length()

for D in (1,-4,-8,-12,-28,-168):
    for N in (1,5,7,11,25,35,49,77):
        if gcd(abs(D),N)>1:continue
        for k in ((1,) if D==1 else (2,4,8)):
            chi=ch(D)
            assert masked_fast(k,N,chi)==masked_direct(k,N,chi),(D,N,k)
print("Direct-vs-fast tests all passed")
N=97543
t=perf_counter()
x=B(8,N,-168)/B(4,N,-168)
h=B(1,N,1)*B(2,N,-4)
eta_parity=int(h<0)
m_parity=(v2(x)+eta_parity)%2
print("N:",N,"odd-char slope:",v2(x),"eta parity:",eta_parity,"original m parity:",m_parity,"time:",round(perf_counter()-t,3),"s")
print("X odd-char ratio:",x)
print("flag mod 3:",(2**eta_parity*x.numerator*pow(x.denominator,-1,3))%3)
