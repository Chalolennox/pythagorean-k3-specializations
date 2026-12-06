# Four-index obstruction including 23 and both reciprocity characters (2026-12-06)

AI-authored deduction; independent review pending. Original nP branch. Follows BAD_FIBRE_SUPPORTED_ROOT_NUMBER_RIGIDITY_2026-12-06.md, JOINT_BRIDGE_CUBIC_NORM_2026-12-05.md and JOINT_BRIDGE_SECOND_CHARACTER_2026-12-05.md. Exact Python arithmetic replay performed. No claim of an eventual obstruction, an arbitrary Boolean obstruction, or a solution of Problem H.

Let F_n=v_n^6 D(u_n/v_n) be the signed primitive sextic, e_n=v_23(F_n), F0=F_n/23^e_n, C_n=(69/|F0|), S_n=(u_n(-u_n^3+30u_nv_n^2+2v_n^3)/|F0|), R_n=(-1)^e_n C_n. Earlier reciprocity gives R_n=(F_n/3)(F0/23), S_n R_n=sign(F_n) kappa(n) with kappa period ten. Put Z_n=W_n epsilon_n.

For indices 2,4,6,12 the exact table is (odd prime pairs are valuation parity and normalized unit Legendre symbol; dyadic pairs are parity and odd unit mod 8):

n | real | 2 | 3 | 5 | 7 | 23 | C | S | R | epsilon | W | Z
2 | - | 0,1 | 0,- | 0,- | 0,+ | 1,- | - | + | + | - | - | +
4 | - | 0,1 | 0,- | 0,+ | 0,+ | 0,- | + | - | + | - | - | +
6 | - | 0,1 | 0,+ | 0,- | 0,+ | 0,- | - | + | - | + | + | +
12 | - | 0,1 | 0,+ | 0,+ | 0,+ | 1,- | + | - | - | + | - | -

Every input character has product +1. In particular M=F_2 F_4 F_6 F_12 is positive and a square in Q_p for p=2,3,5,7,23, with v_23(M)=2 and the other four valuations zero. Yet the product Z_2 Z_4 Z_6 Z_12=-1.

For any fixed rational functions G_i on J supported on B_D,B_i,O (see bad-fibre rigidity note), G_i=c_i F^{m_i}(1+t^2)^ell_i. Since 1+t_n^2 is a rational square, and the homogeneous denominator v_n^6 is square, the product over the four n of G_i(nP) is a local square at every listed place. Thus every quadratic character of every such G_i has product +1. Constants also cancel. So no model Z_n = c epsilon_n^a C_n^b S_n^d R_n^f product_(i,p) chi_(i,p)(G_i(nP)) valid at these four indices exists (exponents 0 or 1; c=+/-1; arbitrary fixed quadratic characters at the listed places). This includes real signs and the valuation parity and normalized-unit bit at 23, and products of the listed characters; it also allows kappa(n) by its identity. Equivalently the target is not an affine linear function of the displayed character bits. Arbitrary nonlinear Boolean functions, an arbitrary independent periodic correction, extra primes, new divisor support, and eventual-only identities are not excluded. Any extra prime used in a product model of this type must have M nonsquare in Q_p, if no other new inputs are used. No claim of infinitely many such relations.

This corrects the preceding bad-fibre note: at n=12 the 5-adic unit is +, not -. The 3,9 collision before adding 23 remains valid; the 6,12 collision requires omitting 5. The new four-index proof uses the corrected entries.

## Reproduction (Python 3 + SymPy)

The factor lists below reproduce the canonical F.31/F.38 signs. SymPy isprime is deterministic on inputs below 2^64, and probable-prime testing above it; the 26-digit factor at n=6 additionally has an elementary Pocklington certificate included below. The 119-digit n=12 factor was reported proven prime in the owner's Magma output (not rerun here). The numerical replay itself verified products, probable primality of all factors, Legendre signs, and the local square relation. The proof of the obstruction is conditional only on these factor primalities and the canonical exact root-number formula, not on a squarefree conjecture.

~~~python
from fractions import Fraction as Q
from math import prod, gcd
from sympy import isprime, jacobi_symbol
P=(Q(1),Q(1))
def add(A,B):
    if A is None: return B
    if B is None: return A
    x,y=A; u,v=B
    if x==u and y==-v: return None
    m=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
    z=m*m+2-x-u
    return z,m*(x-z)-y
def local(F,p):
    e=0
    while F%p==0: F//=p; e+=1
    return e%2, F%8 if p==2 else int(jacobi_symbol(F,p))
factors={
2:[23,4241],
4:[4372373,146767982243],
6:[631,6907,69736487,42860533277935211047396357],
12:[23,83,18397,7851197,172604961553,3022285517285783321,
63444875642234219830688037601870240082732857828883494817671516344727361247789078750329402859044190800003740275757566803]}
def pock(p,qs):
    F=prod(qs)
    assert (p-1)%F==0 and F*F>p
    assert pow(2,p-1,p)==1
    assert all(gcd(pow(2,(p-1)//q,p)-1,p)==1 for q in qs)
small=[2,113,317,389,1627,11368440871]
assert all(isprime(q) and q<2**64 for q in small)
pock(515472810866589828347,small)
pock(42860533277935211047396357,[515472810866589828347])
R=None; M=1; signs=[]; Cs=[]; Ss=[]
for n in range(1,13):
    R=add(R,P)
    if n not in factors: continue
    t=1-R[0];u,v=t.numerator,t.denominator
    F=u**6-30*u**4*v**2-24*u**2*v**4-v**6
    ps=factors[n]
    assert len(set(ps))==len(ps) and prod(ps)==abs(F)
    assert all(isprime(p) for p in ps)
    a=2*u*v*(v*v-u*u)
    W=(-1)**sum(jacobi_symbol(a,p)==1 for p in ps)
    eps=int(jacobi_symbol(a,abs(F)))
    assert eps==(1 if n%6 in (0,1,5) else -1)
    F0=F;e=0
    while F0%23==0:F0//=23;e+=1
    C=int(jacobi_symbol(69,abs(F0)))
    S=int(jacobi_symbol(u*(-u**3+30*u*v*v+2*v**3),abs(F0)))
    print(n,[local(F,p) for p in (2,3,5,7,23)],C,S,(-1)**e*C,eps,W,W*eps)
    M*=F; signs.append(W*eps);Cs.append(C);Ss.append(S)
assert M>0 and all(local(M,p)==(0,1) for p in (2,3,5,7,23))
assert prod(Cs)==prod(Ss)==1 and prod(signs)==-1
~~~

Main and PR83 unchanged. No independent Magma replay or human review claimed.
