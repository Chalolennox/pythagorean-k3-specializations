"""Joint oscillator, vertical checks and a six-slot prediction.
AI-assisted with ChatGPT (GPT-6). Python 3.10+, SymPy and mpmath.
"""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path
import csv
import runpy

from mpmath import mp
from orbit_sample import original, points, F
from verify_gap_two_loop import angular_bounds, xor, edges
from verify_phase_tracking import START, STEP

if not __debug__:
    raise RuntimeError('Assertions required')

ROOT = Path(__file__).resolve().parents[3]


def sharp_angle():
    # For z=2u^2-u^4 or 2u^2-2u^4, z/maxden <= 1/2 on [0,1].
    # Integrate the binomial series termwise with a geometric remainder.
    from math import comb, isqrt
    def series(den):
        total = Q(0)
        for k in range(90):
            moment = sum(Q(comb(k,j)*2**(k-j)*(-1 if den==2 else -2)**j,
                           2*k+2*j+1) for j in range(k+1))
            total += Q(comb(2*k,k),(4*den)**k)*moment
        return total,total+Q(1,2**89)
    scale = 10**32
    a = isqrt(2*scale*scale)
    l,u = series(2)
    L,U = series(1)
    # I0=sqrt(2)*series(2), I1=2*series(1), h=I1/(2*(I0+I1)).
    return L/(Q(a+1,scale)*u+2*U), U/(Q(a,scale)*l+2*L)


def check_intervals():
    with redirect_stdout(StringIO()):
        cert = runpy.run_path(str(ROOT/'code/verify/pr93_sturmian_return_gap_certificate.py'))
    a,h,c = (cert[key] for key in ('a','h','c'))
    add,scale = cert['add'],cert['scale']
    def sub(x,y):
        return add(x,scale(y,-1))
    def const(n):
        return (Q(n),Q(n))
    def invert(x):
        return sub(const(1),x)
    b = sub(const('0.5'),h)
    v = sub(const(3),scale(h,10))
    _,_,lo,hi = angular_bounds()
    e = (lo/2,hi/2)
    arcs = [(a,b),(c,invert(c)),(invert(b),invert(a))]
    bounds = sorted([x for pair in arcs for x in pair]+[e,invert(e)])
    assert min(y[0]-x[1] for x,y in zip(bounds,bounds[1:]+[add(bounds[0],const(1))]))>Q(1,500)
    # Intersect A with A-v, allowing wraparound.
    for i,(l,r) in enumerate(arcs):
        for j,(L,R) in enumerate(arcs):
            left,right = sub(L,v),sub(R,v)
            assert 0<left[0]<right[1]<1
            if i==j==1:
                assert left[1]<l[0]<l[1]<right[0]<right[1]<r[0]
            else:
                assert r[1]<left[0] or right[1]<l[0]
    hi_end = sub(invert(c),v)
    mass = sub(hi_end,c)
    assert Q('0.028539')<mass[0]<mass[1]<Q('0.028541')
    sharp = sharp_angle()
    assert h[0]<sharp[0]<sharp[1]<h[1]
    for s in range(30):
        n = START+s*STEP
        x,y = scale(sharp,n)
        assert x//1 == y//1
        x,y = x%1,y%1
        if s<29:
            assert y<c[0] or x>hi_end[1]
        else:
            assert c[1]<x<y<hi_end[0]
            assert Q('0.47951257')<x<y<Q('0.47951258')
            print('First trigger on the 467 progression: s, n, phase bounds',s,n,float(x),float(y))
    for i in range(6):
        l,r = add((c[0],hi_end[1]),scale(h,2*i))
        assert l//1 == r//1
        l,r = l%1,r%1
        if i==1:
            assert r+Q('0.017') < e[0]
        else:
            assert e[1]+Q('0.017') < l < r < 1-e[1]-Q('0.017')
        if i:
            assert all(r<left[0] or right[1]<l for left,right in arcs)
    print('Two opposition readings. Density bounds:',*(float(z) for z in mass))
    print('Reference sign margin > 0.017 turns. Six-slot bits: 010000, 110000')
    # Minimality among consecutive past windows ending at this start.
    # At most one opposition in five slots. Find two distinct output words
    # for every one of the six possible histories, with strict intervals.
    examples = {}
    for j in range(1000):
        phases = [add(const(Q(j,1000)),scale(h,2*i)) for i in range(-4,6)]
        if any(l//1!=r//1 for l,r in phases):
            continue
        phases = [(l%1,r%1) for l,r in phases]
        if any(not (r<B[0] or l>B[1]) for l,r in phases for B in bounds):
            continue
        history = ''.join(str(int(any(u[1]<l and r<w[0] for u,w in arcs))) for l,r in phases[:5])
        g = ''.join(str(int(r<e[0] or l>1-e[0])) for l,r in phases[4:])
        examples.setdefault(history,set()).add(edges(g))
    assert len(examples)==6 and all(len(v)>1 for v in examples.values())
    print('All five-reading histories ambiguous:',sorted(examples))


def check_signs():
    with (ROOT/'notes/period9_global_signs.csv').open() as f:
        table = {(int(row['n']),row['q']):int(row['Wq'])
                 for row in csv.DictReader(f) if row['branch']=='0'}
    pairs = []
    known = {}
    for n,(x,y) in enumerate(points(59),1):
        if n%2==0:
            continue
        t = 1-x
        A,B = (1-t*t)/(1+t*t),2*t/(1+t*t)
        X = 144-6*B/A
        d = X**3+4*A*X-8*B
        assert d and F(t)
        R,G = (1 if d>0 else -1),(1 if F(t)<0 else -1)
        known[n] = (R,G)
        if n<=9:
            W = original(n)
            if n>1:
                assert table[n,'base']==W and table[n,'octic']==W*R
            pairs.append((W,W*R))
    assert pairs == [(1,1),(-1,-1),(-1,1),(1,1),(1,1)]
    changes = [(a!=b,c!=d) for (a,c),(b,d) in zip(pairs,pairs[1:])]
    assert len(set(changes))==4
    print('Archived odd pairs through 9 (factor assumptions):',pairs)
    assert [n for n in range(11,50,2) if known[n][0]==known[n-10][0]==-1]==[49]
    block = [known[n] for n in range(49,60,2)]
    r,g = (''.join(str(int(row[i]<0)) for row in block) for i in (0,1))
    assert (r,g)==('100000','010000')
    k = '011001'
    u = xor(g,k)
    assert u=='001001' and xor(u,'111111')=='110110'
    assert edges(u)=='01101' and edges(xor(u,r))=='11101'
    for a in range(64):
        tail = format(a,'06b')
        w = xor(u,tail)
        v = xor(w,r)
        assert (len(set(w))==1)==(edges(tail)=='01101')
        assert (len(set(v))==1)==(edges(tail)=='11101')
    print('First trigger at n=49. On the 467 progression: flat W requires 01101, flat V requires 11101.')


def experiment(digits):
    with mp.workdps(digits):
        def integral(a):
            return mp.quad(lambda z: 2/mp.sqrt((2*z-1)**2+(1-z)**4), [a,1])
        total = integral(0)
        def phase(x):
            return integral(mp.sqrt(x)/(1+mp.sqrt(x)))/(2*total)
        def H(t):
            A,B = (1-t*t)/(1+t*t),2*t/(1+t*t)
            X = 144-6*B/A
            return X**3+4*A*X-8*B
        def octic(t):
            return H(t)*(t*t-1)**3*(1+t*t)
        alpha = mp.findroot(octic,(-1.05,-1.03))
        beta = mp.findroot(octic,(.95,.96))
        omega = phase(1)
        e = phase(1+mp.findroot(lambda t:t**6-30*t**4-24*t*t-1,(5,6)))
        a,b,c = phase(1-alpha),mp.mpf('0.5')-omega,phase(1-beta)
        def signals(z):
            z = abs(z-mp.nint(z))
            return z<e, a<z<b or z>c
        s0,ds = mp.frac(START*omega),mp.frac(STEP*omega)
        shifts = [mp.frac(2*i*omega) for i in range(6)]
        size = 10000
        d0 = mp.mpf('0.1')
        results = [[0]*4 for _ in range(3)]
        for j in range(size):
            x = mp.frac(s0+j*ds)
            offsets = (d0*mp.exp(-j),d0/mp.sqrt(1+2*d0*d0*j),d0)
            for beta_i in shifts:
                z = x+beta_i
                g,r = signals(z)
                for i,d in enumerate(offsets):
                    G,R = signals(z+d)
                    # category 2*W_error+V_error, shared correction held fixed
                    results[i][2*(G!=g)+((G^R)!=(g^r))] += 1
        return results


if __name__=='__main__':
    check_intervals()
    check_signs()
    counts = experiment(45)
    assert counts==experiment(70)
    print('Phase models only. 60000 vertices each. Neither, V only, W only, both:')
    for name,row in zip(('linear','cubic','fixed'),counts):
        print(name,*row)
    print('PASS')
