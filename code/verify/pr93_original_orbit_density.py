"""Exact modular certificates; numerical quadrature is illustrative only."""
from math import isqrt
p=767397887
r=47965488
ell=12930364
assert all(p%i for i in range(2,isqrt(p)+1))
assert r==16*3*23**2*1889
assert all(1889%i for i in range(2,isqrt(1889)+1))
# Jacobian coordinates for X=z-2/3, y^2=X^3+(2/3)X+20/27.
M=p*p
A=2*pow(3,-1,M)%M
P=((1-2*pow(3,-1,M))%M,1,1)
O=(1,1,0)
def dbl(R):
    X,Y,Z=R
    if Z==0:return O
    S=4*X*Y*Y%M; T=(3*X*X+A*Z**4)%M
    U=(T*T-2*S)%M
    return U,(T*(S-U)-8*Y**4)%M,2*Y*Z%M
def add(R,Q):
    X,Y,Z=R;U,V,W=Q
    if Z==0:return Q
    if W==0:return R
    u=X*W*W%M;v=U*Z*Z%M;s=Y*W**3%M;t=V*Z**3%M
    h=(v-u)%M;b=(t-s)%M
    if h==0:
        if b==0:return dbl(R)
        return O
    g=h*h%M;k=h*g%M;l=u*g%M
    xx=(b*b-k-2*l)%M
    return xx,(b*(l-xx)-s*k)%M,h*Z*W%M
def mul(n):
    R=O
    for b in bin(n)[2:]:
        R=dbl(R)
        assert any(c%p for c in R)
        if b=='1':
            R=add(R,P)
            assert any(c%p for c in R)
    return R
R=mul(r)
assert R[2]%p==0 and R[2]!=0 and R[0]%p and R[1]%p
assert R==(495658588545038583,310891545978419224,158887186277160934)
for q in [2,3,23,1889]:
    assert mul(r//q)[2]%p!=0
for n,y in [(ell,225811493),(r-ell,541586394)]:
    X,Y,Z=mul(n)
    assert Z%p and (X*pow(Z,-2,M)+2*pow(3,-1,M))%p==47990125
    assert Y*pow(Z,-3,M)%p==y and y!=0
assert ell%2==0 and r%2==0
print('order, two residue classes, simple formal lift: PASS')
# Optional numerical evaluation; the integral formula is exact.
if __name__=='__main__':
    import mpmath as mp
    mp.mp.dps=35
    alpha=mp.mpf('-1.0419321145770148');beta=mp.mpf('0.958646949744922')
    g=lambda u:2/mp.sqrt(u**4-2*u*u+2)
    gamma=(mp.quad(g,[mp.sqrt(2),mp.sqrt(1-alpha)])+mp.quad(g,[0,mp.sqrt(1-beta)]))/mp.quad(g,[0,1,mp.inf])
    delta=mp.mpf(2)/r*(1-mp.mpf(1)/(2*(p+1)))
    print('gamma_J',gamma,'delta_J',delta,'opposite density',mp.mpf('.5')-(1-2*gamma)*delta)
