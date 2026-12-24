"""64-bit orbit coordinates for J: y^2=x^3-2x^2+2x, P=(1,1).
Python 3.10+, standard library. Run with assertions enabled.
Recomputes the archived nine-point CSV in memory and checks it.

Encode Q=nP using the local parameter z=-x/y at 2Q, divided by 2.
The result labels n modulo 2**64. It does not determine the original
rational point or the entire five-prime horizontal impulse sequence.
"""
import csv
from fractions import Fraction as Q
from math import prod

M = 1 << 64
P = (Q(1), Q(1))
if not __debug__:
    raise RuntimeError('Run without -O')

def rational_add(A,B):
    if A is None: return B
    if B is None: return A
    x,y=A
    u,v=B
    if x==u and y==-v: return None
    slope=(3*x*x-4*x+2)/(2*y) if A==B else (v-y)/(u-x)
    X=slope*slope+2-x-u
    return X,slope*(x-X)-y

def encode(A):
    B=rational_add(A,A)
    if B is None: return 0
    x,y=B
    q=-x/(2*y)
    assert q.denominator%2
    return q.numerator*pow(q.denominator,-1,M)%M

def wcoord(z):
    # In projective coordinates [z:-1:w], the equation is
    # w=z^3-2*z^2*w+2*z*w^2. For even z the iteration contracts.
    w=0
    for _ in range(65):
        v=(z**3-2*z*z*w+2*z*w*w)%M
        if v==w: return w
        w=v
    raise ArithmeticError("Iteration failed")

def add64(a,b):
    """Sum of two codes. All modular divisions have odd denominators."""
    z,t=2*a%M,2*b%M
    w,v=wcoord(z),wcoord(t)
    # Write the secant (or tangent) as w = s*z + h.
    # Use the divided difference of the curve equation to avoid
    # division by t-z. This works also when a=b.
    s=(t*t+t*z+z*z-2*(t+z)*w+2*w*w)*pow(1+2*t*t-2*t*(v+w),-1,M)%M
    h=(w-s*z)%M
    assert (s*t+h-v)%M==0
    # Sum the roots after substituting the line. The group inverse
    # negates z, and the stored coordinate is z/2.
    return (a+b-h*(1-2*s)*pow(1-2*s+2*s*s,-1,M))%M

def multiple(n):
    v=encode(P)
    a=0
    if n<0: v=(-v)%M
    for bit in bin(abs(n))[2:]:
        a=add64(a,a)
        if bit=='1': a=add64(a,v)
    return a

# Residues where the five-prime designated correction changes under
# H, in the original odd orbit index n. From verify_orbit_translation.py.
residues={
    5749:{1810,1816,2234,2240,3515,3521,3939,3945},
    10273:{2050,4123},11927:{3280,6858},12473:{3684,11245},
    32999:{6997,7003,25990,25996}}
def impulse(n):
    assert n%2
    return sum(n%r in E for r,E in residues.items())%2

def main():
    A=[None]
    for _ in range(64):
        A.append(rational_add(A[-1],P))
    C=[encode(a) for a in A]
    assert C[1]==pow(5,-1,M)
    for i,x in enumerate(C):
        assert multiple(i)==x and multiple(-i)==-x%M
        assert add64(x,-x%M)==0
        for j in range(len(C)-i):
            assert add64(x,C[j])==C[i+j]
    assert multiple(M)==0 and multiple(M//2)==M//2
    assert len({x%512 for x in (multiple(i) for i in range(512))})==512
    assert prod(residues).bit_length()==68
    assert multiple(1+70*M)==C[1] and impulse(1+70*M)!=impulse(1)
    # Each bit in the last column samples one odd index, earliest first.
    # It is a different object from the 64-bit local coordinate.
    out=[]
    for i in range(1,10):
        x,y=A[i]
        window=''.join(str(impulse(i+2*j)) for j in range(64)) if i%2 else ''
        if i%2: assert window=='0'*64
        out.append([i,str(x),str(y),str(1-x),f'{C[i]:016X}',f'{C[i]:064b}',window])
        print(str(i)+'P',out[-1][3],out[-1][4],out[-1][5])
    from io import StringIO
    from pathlib import Path
    with StringIO(newline='') as f:
        dest=csv.writer(f)
        dest.writerow(['n','x_n','y_n','t_n','code_hex','code_binary_msb_first','odd_impulse_64_earliest_first'])
        dest.writerows(out)
        expected=Path(__file__).resolve().parents[3]/'notes/data/pr93_orbit64.csv'
        assert expected.read_text()==f.getvalue().replace('\r\n','\n')
    print("PASS. Exact rational and coded additions agree for i,j >= 0, i+j <= 64.")
if __name__=='__main__': main()
