"""Compare the four-twist formula with independently assembled root numbers.

Python >= 3.10, cypari2 >= 2.2.4. Run with an optional end index, default 9.
Pass --global to cross-check each value with the full ellrootno call (slow).
"""
from cypari2 import Pari
from math import prod
from sys import argv, stderr
from functools import cache

pari = Pari()
pari.allocatemem(128_000_000, silent=True)
driver = pari.ellinit([0,-2,0,2,0])
multipliers = {k % 24:k for k in (1,-1,5,-5,11,-11,17,-17)}

def branch(t):
    u,v = t.numerator(),t.denominator()
    F = abs(u**6-30*u**4*v**2-24*u**2*v**4-v**6)
    for p in (2,3):
        F //= pari(p)**F.valuation(p)
    A,B = (1-t*t)/(1+t*t),2*t/(1+t*t)
    z = 144-6*B/A
    return 4*A,-8*B,z**3+4*A*z-8*B,F,u*u+v*v

# Hints are checked for primality and completeness below.
factors = [
    (2479847, 6272027, 346414885467478394713, 1504836637469463028067),
    (23, 62653, 238858259, 138886167672809043791, 210834378622780780591),
    (23, 541, 55102940955616303821050453, 1962865819290420917439766320759157138315321),
    (181, 8456963754372181, 1143775645981565351, 47753800121867236572402232971235631),
    (599, 27269502419, 505725298418800171, 941088050120417071, 949422469729513196700385704989772978754361),
    (83, 412824010409, 472497673951447, 100417459941548449040182946403104515552059185634197047726873909),
]
hints = {prod(t):t for t in factors}

# Optional acceleration for full PARI global root numbers.
# PARI receives only independently primality-checked divisors, never signs.
if '--global' in argv:
    known = [
        1379423,
        2060749,
        2479847,
        3485483,
        4372373,
        6272027,
        7743563,
        14188673,
        32079199,
        53302489,
        69736487,
        167622593,
        184185193,
        238858259,
        307191923,
        1476087601,
        5982317269,
        9762794309,
        20266446689,
        27269502419,
        146767982243,
        266511874313,
        412824010409,
        546262091161,
        472497673951447,
        1917552569883961,
        8456963754372181,
        13944417451768487,
        53346345974059387,
        505725298418800171,
        941088050120417071,
        1143775645981565351,
        4874706452219008957,
        21478240030528002427,
        138886167672809043791,
        210834378622780780591,
        228007198642125596663,
        346414885467478394713,
        652085292404750409871,
        1504836637469463028067,
        2694341003516553346451,
        42860533277935211047396357,
        55102940955616303821050453,
        189382492223179773958242773,
        10786212765010455097276823633,
        101674687460667016557122363749,
        470333037974398667535026060563,
        943999845506156810996841118955317,
        47753800121867236572402232971235631,
        154794905541892903651483319884192497440533,
        949422469729513196700385704989772978754361,
        1962865819290420917439766320759157138315321,
        11548131780420838021206077416092707226000019288985207,
        2696911566889666510214697164410018801148704681900745707,
        100417459941548449040182946403104515552059185634197047726873909,
        1185547271787105867801356158521005941703866855762281079672022836088624741,
        3041270484436658153528611266654130192366758561478732586628222514009279733655975879887371,
        630249255173425468168434302528597194760855281699156539570742207965601731700660618638834817
    ]
    assert all(pari(p).isprime() for p in known)
    pari.addprimes(known)

@cache
def primes(f):
    ps = hints.get(f) or list(map(int,pari(f).factor()[0]))
    assert f > 0
    for p in ps:
        assert pari(p).isprime()
        while f%p==0:
            f //= p
    assert f == 1
    return set(ps)

def root(a,b,r,bad):
    # Include a harmless superset of all bad places of the untwisted curve.
    E = pari.ellinit([a*r**2,b*r**3])
    sign = -1
    m = abs(r.numerator()*r.denominator())
    for p in sorted(bad):
        sign *= int(E.ellrootno(p))
        m //= pari(p)**m.valuation(p)
    # At the remaining good primes of the untwisted curve the local sign
    # after twisting is (-1/p) for odd valuation, and +1 otherwise.
    sign *= int(pari(-1).kronecker(m))
    if '--global' in argv:
        assert sign == int(E.ellrootno())
    return sign

def test(n):
    x = driver.ellmul([1,1],n)[0]
    X = x-2+2/x
    c = 2*(X.numerator()-X.denominator())
    curves = [branch(1-x),branch(1-2/x)]
    N = curves[0][3]*curves[1][3]
    d = multipliers[int(N%24)]*N
    assert c and d%24 == 1 and pari.gcd(curves[0][3],curves[1][3])==1
    j0 = (-1)**((n%2==0)+(n%3==0))
    j9 = -1 if n%9 in (2,7) else 1
    combined = 1
    S = U = 0
    for name,(a,b,comp,F,H),j in zip(('0','T'),curves,(j0,j0*j9)):
        bad = {2,3} | primes(int(F)) | primes(int(H))
        eligible = inert = 1
        for p in primes(int(F)):
            e = F.valuation(p)
            if p%4 == 1:
                S += e
            if c.kronecker(p)==1:
                U += int(e%2 == 0)
                eligible *= -1
            if p%4==3 and F.valuation(p)%2:
                inert *= -1
        combined *= eligible*inert
        assert int(c.kronecker(F)) == j
        for mode,q in [('base',pari(1)),('octic',comp),('ramified',F)]:
            w = [root(a,b,q*r,bad) for r in (1,c,d)]
            predicted = j*prod(w)
            w.append(root(a,b,q*c*d,bad))
            print(n,name,mode,*w,predicted,j,eligible*inert,sep=',',flush=True)
            assert predicted == w[3]
    assert combined == j9*(-1)**(S+U)
    print('n, C0*CT, J9, S, U:',n,combined,j9,S,U,file=stderr,flush=True)

def even_depth_test():
    # Reduce only the rational coordinate. No large sextic factorization.
    p = 83
    t = (1-driver.ellmul([1,1],612)[0]) % (p**3)
    assert t == 307299
    F = t**6-30*t**4-24*t**2-1
    assert F % (p**3) == 4*p*p
    assert (2*t*(1-t*t)).kronecker(p) == 1
    print('PASS: 612P has an eligible depth-two hit at 83',file=stderr)

if __name__ == '__main__':
    even_depth_test()
    print('n,branch,q,Wq,Wqc,Wqd,Wqcd,prediction,J,C')
    for n in range(2,int(next((x for x in argv[1:] if x.isnumeric()),'9'))+1):
        test(n)
