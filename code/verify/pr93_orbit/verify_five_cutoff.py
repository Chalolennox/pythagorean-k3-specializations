"""Five slots at two cutoffs and a rank-15 certificate for all larger cutoffs.
AI-assisted with ChatGPT (GPT-6). Run with Python 3.10+, SymPy and assertions.
"""
from math import gcd, lcm
from itertools import product
from fractions import Fraction as Q
from verify_dyadic_levels import walk, value, prime, F
from orbit_local import combine, xcoord
from verify_gap_two_loop import angular_bounds, xor
from orbit_sample import points
from sympy import jacobi_symbol

if not __debug__:
    raise RuntimeError('Assertions required')

M = 65079936171330232152
slots = range(0, 9, 2)


def vtest(n, p, e):
    d = p**(e+1)
    x, z = xcoord(n, d)
    return gcd(F(z-x, z), d) == p**e


def double_cutoff():
    data = {}
    for p in range(5, 3542):
        if prime(p):
            r, hits = walk(p)
            if hits:
                data[p] = r, hits
    assert 23 not in data
    a, L = 23, M
    for b, r in [(50,761),(92,227),(306,635),(142,527),(384,1031),(1167,1192)]:
        a, L = combine(a,L,b,r)
    assert ((a-23)//M)%761 == 215
    L = lcm(L,*(r for r,H in data.values()))
    expected = {0:{83:(1,1),307:(0,2),1483:(1,1),2477:(0,1)},
                2:{467:(0,1)},4:{83:(1,2),2131:(1,1)},
                6:{1283:(0,1)},8:{2089:(0,1)}}
    for i in slots:
        hits = {p:H[(a+i)%r] for p,(r,H) in data.items() if (a+i)%r in H}
        assert hits == {p:b for p,(b,e) in expected[i].items()}
    # Depth 2 at offsets 4 (83) and 0 (307). Each has one possible
    # first lifting digit, and at most one forbidden next digit.
    for p,i in [(83,4),(307,0)]:
        assert L%p
        t = next(t for t in range(2*p) if vtest(a+L*t+i,p,2))
        a += L*t
        L *= p*p
    for i in slots:
        for p,(b,e) in expected[i].items():
            if L%p and not vtest(a+i,p,e):
                a += L
            L = lcm(L,data[p][0]*p**e)
    assert 0 < a < L and (a-23)%(761*M)==215*M
    for i in slots:
        for p,(b,e) in expected[i].items():
            assert vtest(a+i,p,e) and L%(data[p][0]*p**e)==0
    print('Start and modulus:',a,L)
    for Y in (1483,3541):
        A,I,N = '','',''
        for i in slots:
            H = [(p,b,e) for p,(b,e) in expected[i].items() if p<=Y]
            A += str(sum(b for p,b,e in H)%2)
            I += str(sum(e for p,b,e in H if p%4==3)%2)
            N += str(sum(e for p,b,e in H if not b)%2)
        assert xor(A,I)=='01110'
        assert (A,I,N)==(('00100','01010','01010') if Y==1483 else
                         ('00000','01110','11011'))
        print('Y, eligible, inert, ineligible, correction:',Y,A,I,N,xor(A,I))
    lo,hi,el,eh = angular_bounds()
    for j,bit in enumerate('01010'):
        x,y = Q('0.31')+j*lo,Q('0.32')+j*hi
        k = (x+Q(1,2))//1
        if bit=='1':
            assert k-el/2<x<=y<k+el/2
        else:
            assert k+eh/2<x<=y<k+1-eh/2 or k-1+eh/2<x<=y<k-eh/2
    print('Reference on (0.31,0.32): 01010')


def basis():
    for q,r in [(3,3),(23,10)]:
        assert all(xcoord(i,q)[1] for i in range(1,r))
        assert xcoord(r,q)[1]==0
    for m,(x,_) in enumerate(points(60),1):
        if m%2:
            t = 1-x
            u,v = t.numerator,t.denominator
            D = abs(F(u,v))
            assert gcd(D,138)==1
            assert jacobi_symbol(2*u*v*(v*v-u*u),D)==jacobi_symbol(3,D)==(-1)**(m%3==0)
            assert jacobi_symbol(69,D)==jacobi_symbol(D,3)*jacobi_symbol(D,23)
    rows = [[(1483,50),(1747,229),(2131,388),(2851,48),(4463,18)],
            [(2267,59),(2339,567),(3083,665),(3907,132),(3539,340)],
            [(467,94),(1811,77),(4003,995),(5227,393),(5519,85)]]
    m = 5*M
    assert m%60==0
    for j in range(5):
        columns = []
        for row in rows:
            p,a = row[j]
            r,H = walk(p)
            assert prime(p) and p<=5519 and gcd(m,p*r)==gcd(p,r)==1
            m *= p*r
            assert all((a+i-2*j)%r not in H for i in slots if i!=2*j)
            x,y = value(a,p),value(a+r,p)
            assert x%p==y%p==0 and x!=y
            columns.append((int(p%4==3),1-H[a],int(pow(69,(p-1)//2,p)==p-1)))
        image = {tuple(sum(e*b for e,b in zip(w,v))%2 for v in zip(*columns))
                 for w in product(range(2),repeat=3)}
        assert columns==[(1,0,1),(1,int(j!=4),int(j!=4)),(1,1,0)]
        assert len(image)==8
        print('Offset and independent columns:',2*j,columns)
    for a,b,N,D in product(range(2),repeat=4):
        # a = low eligible, b = high beta-minus, N = high ineligible.
        if b==1 and N==1-a:
            assert a ^ N ^ b ^ D == D


if __name__=='__main__':
    double_cutoff()
    basis()
    print('PASS')
