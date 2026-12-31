"""Check the designated impulse and the orbit sample. No full-tail estimate."""
from math import lcm, isqrt
from fractions import Fraction as Q
from orbit_local import xcoord, rows, extra, display
from verify_single_flip import check_flip
from orbit64 import residues
from orbit_sample import original

def check_translation():
    S,D,H,L,affected=check_flip()
    # Only the 16 split primes (including the anchor) enter the
    # designated correction here. Other primes remain in the remainder.
    data=[(p,r) for p,r,*_ in rows+extra if p%4==1]+[(12281,1534)]
    def eligible(p,i):
        x,v=xcoord(i,p)
        u=v-x
        f=(u**6-30*u**4*v**2-24*u**2*v**4-v**6)%p
        return f==0 and pow(2*u*v*(v*v-u*u),(p-1)//2,p)==1
    def fixedbit(i):
        return sum(eligible(p,i%r) for p,r in data)%2
    changed={}
    for p,r in data:
        if H%r==0: continue
        assert all(r%d for d in range(2,isqrt(r)+1))
        E={k for k in range(r) if eligible(p,k)}
        G=E^{(k-H)%r for k in E}
        assert 0<len(G)<r and L%r==0
        changed[r]=G
        print('Prime',p,'period',r,'H mod period',H%r,'change residues',sorted(G))
    assert len(changed)==5 and changed==residues
    # Each changing component has a distinct prime period. A period
    # of their XOR must be divisible by each r. Indeed all other
    # components can be held fixed by multiplying that period by
    # their periods. Doubling the increment is invertible mod each r.
    assert lcm(*changed)==289929574115403092333
    def diff(i):
        return sum(i%r in G for r,G in changed.items())%2
    def vector(center):
        return sum(diff(center+j*D+2*k-3)<<(5*j+k) for j in range(3) for k in range(5))
    for i in (1,3,5,7,9):
        assert fixedbit(i)==fixedbit(i+H)==int(i==5)
    print('Ordinary start and constructed start under addition of 2P')
    for k in range(6):
        print(k,display(vector(2*k)),display(vector(S+2*k)))
    assert all(vector(2*k)==0 for k in range(742))
    assert vector(2*742)==1<<9
    assert all(vector(S+2*k)==1<<(4-k) for k in range(5))
    assert all(vector(S+2*k)==0 for k in range(5,1225))
    assert vector(S+2*1225)==1<<9
    for t in range(-3,2460,2):
        for j in range(3):
            n=S+j*D+t
            assert diff(n)==fixedbit(n)^fixedbit(n+H)
    W=[original(k) for k in range(1,10,2)]
    assert W==[1,-1,-1,1,1]
    sample=[]
    x=y=Q(1)
    print('index, Wtilde, Vtilde, W, V, correction, designated, remaining')
    for n in range(1,10):
        if n%2:
            t=1-x
            A=(1-t*t)/(1+t*t)
            B=2*t/(1+t*t)
            X=144-6*B/A
            d=X**3+4*A*X-8*B
            f=t**6-30*t**4-24*t**2-1
            w0=1 if f<0 else -1
            w=W[n//2]
            r=1 if d>0 else -1
            b=(-1)**fixedbit(n)
            row=(w0,r*w0,w,r*w,w*w0,b,w*w0*b)
            sample.append(row)
            print(n,*row)
        slope=Q(1,2) if n==1 else (y-1)/(x-1)
        x=slope*slope+1-x
        y=slope*(1-x)-1
    words=[''.join('+' if s==1 else '-' for s in column) for column in zip(*sample)]
    assert words == ['+++-+', '++--+', '+--++', '+-+++', '+---+', '++-++', '+-+-+']
    print('PASS')
if __name__=='__main__':
    check_translation()
