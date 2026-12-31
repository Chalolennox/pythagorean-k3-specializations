"""The period-six comparison on positive odd indices. AI-assisted with ChatGPT (GPT-6).
Exact rational enclosures, finite-prime witnesses and archived sample checks.
"""
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from verify_vertical_observer import sharp_angle
from verify_dyadic_levels import walk, value, prime
from verify_nine_flow import outputs
from orbit_sample import original, points

if not __debug__:
    raise RuntimeError('Assertions required')


def half_coordinate(h):
    # q(1/2) = 1/2 - (1-2h) * I(1/sqrt(2))/(2*I(1)).
    # I(U) = integral from 0 to U of 2/sqrt(z^4-2z^2+2).
    def series(B):
        s = Q(0)
        for k in range(72):
            moment = sum(Q(comb(k,j)*2**(k-j)*(-1)**j,2*k+2*j+1)
                         * B**(k+j) for j in range(k+1))
            s += Q(comb(2*k,k),8**k)*moment
        return s,s+Q(1,2**71)
    s,t = series(Q(1,2))
    S,T = series(Q(1))
    scale = 10**24
    a = isqrt(scale**2//2)
    return (Q(1,2)-(1-2*h[0])*Q(a+1,scale)*t/(2*S),
            Q(1,2)-(1-2*h[1])*Q(a,scale)*s/(2*T))


def check_arcs():
    h = sharp_angle()
    q = half_coordinate(h)
    # Each cut has the form i*h + j*q + d. Keep symbolic coincidences.
    def bounds(e):
        i,j,d = e
        return (d+min(i*z for z in h)+min(j*z for z in q),
                d+max(i*z for z in h)+max(j*z for z in q))
    D = {}
    endpoints = [(-1,0,Q(1,2)),(0,1,0),(0,-1,1),(1,0,Q(1,2))]
    for k in range(8):
        for i,j,d in endpoints:
            i -= 2*k
            x,y = bounds((i,j,d))
            assert x//1 == y//1
            D.setdefault((i,j,d-x//1),[]).append(k)
    order = sorted(D,key=bounds)
    assert bounds(order[0])[0]>0 and bounds(order[-1])[1]<1
    assert all(bounds(a)[1]<bounds(b)[0] for a,b in zip(order,order[1:]))
    initial = []
    for k in range(8):
        l,r = bounds((2*k,0,0))
        assert l//1 == r//1
        l,r = l%1,r%1
        assert all(r<bounds(z)[0] or bounds(z)[1]<l for z in endpoints)
        initial.append(1 ^ (sum(bounds(z)[1]<l for z in endpoints)%2))
    w = initial.copy()
    cells = []
    for a,b in zip(order,order[1:]+order[:1]):
        for k in D[a]:
            w[k] ^= 1
        cells.append((a,b,''.join(map(str,w))))
    assert w==initial
    target = '011100'*3
    for size in (5,6):
        matches = [(a,b) for a,b,s in cells if s[:size]==target[:size]]
        assert matches and matches[0][0]==(-8,-1,3) and matches[-1][1]==(0,1,0)
        assert all(a[1]==b[0] for a,b in zip(matches,matches[1:]))
    lengths = [max(i for i in range(9) if any(s[:i]==target[k:k+i]
                   for _,_,s in cells)) for k in range(6)]
    assert lengths==[6,5,4,3,2,7]
    l,r = bounds((8,2,-3))
    assert Q('0.09600436854')<l<r<Q('0.09600436856')
    print('Model density for aligned 01110 and 011100:',float(l),float(r))
    print('Maximum consecutive matches by starting phase:',lengths)


def check_primes():
    modulus = 12
    for i,p in enumerate((1483,1811,2131,2267,2339,2851,3083,3539)):
        assert prime(p) and p%4==3
        r,H = walk(p)
        assert prime(r) and gcd(p*r,modulus)==1 and r!=p
        modulus *= p*r
        a = next(a for a in H if all((a+2*(j-i))%r not in H for j in range(8) if j!=i))
        z,y = value(a,p),value(a+r,p)
        assert z%p==y%p==0 and z!=y
        print('slot, p, order, isolated hit:',i,p,r,a)


def check():
    target = ''.join(str(int(j%3==2)^(j%2)) for j in range(6))
    assert target=='011100'
    sample,model = '',''
    for n,(x,_) in enumerate(points(13),1):
        if n%2:
            g,c,*_ = outputs(n,(x-1)/(x+1))
            model += str(int(c<0))
            if n<=9:
                sample += str(int(original(n)*g<0))
    assert sample=='01110' and model=='0111001'
    print('Archive through 9P (factor assumptions):',sample,'model through 13P:',model)
    check_arcs()
    check_primes()
    print('PASS')


if __name__=='__main__':
    check()
