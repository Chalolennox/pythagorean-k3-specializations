"""Sampled gap-two phase models. AI-assisted with ChatGPT (GPT-6).
Exact polynomial checks and numerical illustrations of hypothetical tracking.
No computation of the omitted correction primes at the large indices.
"""
from mpmath import mp
from sympy import symbols, expand, Rational, diff, simplify
from orbit_sample import F, points

if not __debug__:
    raise RuntimeError('Assertions required')

START, STEP = 172831, 19033609371972


def identities():
    x, t, d, k = symbols('x t d k', positive=True)
    X = 4*x-Rational(8,3)
    assert expand(X**3+Rational(32,3)*X+Rational(1280,27)
                  -64*(x**3-2*x**2+2*x)) == 0
    z = d/(1+2*k*d**2*t)**Rational(1,2)
    assert simplify(diff(z,t)+k*z**3) == 0


def sample(precision):
    with mp.workdps(precision):
        def integral(a):
            return mp.quad(lambda z: 2/mp.sqrt((2*z-1)**2+(1-z)**4), [a,1])
        total = integral(0)
        omega = integral(mp.mpf('0.5'))/(2*total)
        r = mp.findroot(lambda t: t**6-30*t**4-24*t**2-1,(5,6))
        b = mp.sqrt(1+r)
        ell = integral(b/(1+b))/total
        assert abs(omega-mp.mpf('0.29567987352534367')) < mp.mpf('1e-16')
        assert abs(ell-mp.mpf('0.20386731291947445')) < mp.mpf('1e-16')
        def negative(z):
            return abs(z-mp.nint(z)) < ell/2
        for n,q in enumerate(points(25),1):
            if n%2:
                assert negative(n*omega) == (F(1-q[0])>0)
        step = mp.frac(STEP*omega)
        shifts = [mp.frac((START+2*i)*omega) for i in range(6)]
        k = [0,1,1,0,0,1]
        d0 = mp.mpf('0.1')
        counts = [0,0,0]
        marks = []
        # Count blocks whose five required edge outputs have any error.
        for j in range(10000):
            phase = mp.frac(j*step)
            offsets = (d0*mp.exp(-j), d0/mp.sqrt(1+2*d0**2*j), d0)
            def edges(d):
                v = [int(negative(phase+a+d))^b for a,b in zip(shifts,k)]
                return tuple(x^y for x,y in zip(v,v[1:]))
            exact = edges(0)
            for i,d in enumerate(offsets):
                counts[i] += int(edges(d)!=exact)
            if j+1 in (100,1000,10000):
                marks.append((j+1,*counts))
        return marks


if __name__ == '__main__':
    identities()
    marks = sample(45)
    assert marks == sample(70)
    print('Model only. Blocks, mismatches with linear decay, cubic decay, fixed offset:')
    for row in marks:
        print(*row)
    print('PASS')
