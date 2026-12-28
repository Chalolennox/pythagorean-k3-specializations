# Bad-fibre-supported algebraic sign rigidity and local collision (2026-12-06)

AI-authored deduction; independent review pending. Continuation of REAL_ALGEBRAIC_ROOT_NUMBER_RECURRENCE_BALANCE_2026-12-06.md. No claim of an eventual obstruction or proof of Problem H.

Write t=1-z on J: v^2=z(z^2-2z+2), D(t)=t^6-30t^4-24t^2-1, F=D(1-z), A=1+t^2. Let O be the identity, T=(0,0). D is irreducible over Q (canonical paper; independently checked by exact SymPy factorization). At its positive real root theta>1, (1-theta)(1+theta^2)<0, so this is not a square in Q(theta). Thus the twelve geometric points above the sextic constitute one degree-12 closed point B_D over Q. They are simple zeros because D is separable and these points are not 2-torsion. div(F)=B_D-12O. In particular a rational function with divisor supported on B_D and O is exactly c F^m: degree zero fixes its divisor and the quotient is constant.

## Add the original denominator locus

The two geometric points over t=+/-i are the other two nonzero 2-torsion points (z=1+/-i, v=0). Together they form a degree-2 closed point B_i. Their sum in J is T, hence the class of B_i-2O in Pic^0(J)=J(Q) is T and has exact order two. Also div(A)=2B_i-4O, since z has ramification index two at each nonzero 2-torsion point.

The original E_t model has its possible finite singular or denominator fibres at D=0 and t=+/-i; we allow O as well, whether or not it is a singular fibre. For any nonzero G in Q(J) with divisor supported on B_D, B_i, O, write div(G)=m(B_D-12O)+k(B_i-2O) by degree zero. Since the first summand is principal, the second is principal exactly when k is even. Hence
    G=c F^m A^ell, c in Q*, m,ell in Z.
This is an exact classification, with no degree bound. For nP the standard rational 2-descent map Q-> [z(Q)] for the rational 2-torsion T gives [z(nP)]=[z(P)]^n=1. Since v(nP)^2=z(nP)A(nP), A(nP) is a nonzero rational square (indeed positive). Therefore the specialized squareclass of every such G is [c F(nP)^m]. The only possibly nontrivial moving squareclass in this restricted function class is the sextic itself. This does not classify functions with additional divisor support or functions on auxiliary covers.

## Collision on the real place and four fixed local primes

Set N_n=D(u_n/v_n)*v_n^6 for primitive t_n=u_n/v_n. N_n and F(nP) are the same rational squareclass. Exact rational addition and integer congruences yield the following values, with the odd-prime class given as (valuation parity, Legendre symbol of normalized unit), and the 2-adic class given as (valuation parity, odd unit mod 8).
 n | n mod 6 | sgn N | Q_2 | Q_3 | Q_5 | Q_7 | Q_23 | archived Z
 3 | 3 | - | (0,7) | (0,+) | (0,+) | (0,+) | (0,+) | +
 9 | 3 | - | (0,7) | (0,+) | (0,+) | (0,+) | (0,-) | -
 6 | 0 | - | (0,1) | (0,+) | (0,-) | (0,+) | (0,-) | +
12 | 0 | - | (0,1) | (0,+) | (0,+) | (0,+) | (1,-) | -
The signs Z_n=W(E_tn) epsilon_n are those reported in canonical paper F.31/F.38. They are used as archived inputs, not independently recomputed by a root-number algorithm. Exact integer congruences were independently executed in Python; original primality-certification qualifications remain, including any later independent certificates.

Consequently no model valid at all four archived indices, even an arbitrary Boolean function of n mod 6 and all the real and 2,3,5,7-adic quadratic squareclasses of finitely many G with the above divisor support, can reproduce these residual signs. The pair 3,9 collides in all model input data and has opposite targets. The pair 6,12 does not collide at 5 (corrected on exact replay); it collides if 5 is omitted. In particular no finite product of real signs and quadratic local characters of these functions at those four primes works. This is independent of the number or degrees of functions, and is stronger than a failed polynomial fit. At 23 each pair is distinguished, so 23 is NOT excluded as an additional local ingredient by this pairwise test. To separate 3,9 by this mechanism one needs a prime outside {2,3,5,7} at which the corresponding sextic ratio is nonsquare, additional divisor support, or other data. See the follow-up FOUR_INDEX_RECIPROCITY_OBSTRUCTION_2026-12-06.md for the product obstruction including 23 and the cubic characters. The result excludes a global exact representation in this restricted class, not a representation on an unspecified tail: finitely many counterexamples can be removed. A proof of infinitely many opposite-sign collisions would be a new substantive arithmetic result, not supplied here.

## Reproduction code (standard Python)

```python
from fractions import Fraction as Q
P = (Q(1), Q(1))
def add(A, B):
    if A is None: return B
    if B is None: return A
    x,y=A; u,v=B
    if x==u and y==-v: return None
    m=(v-y)/(u-x) if x!=u else (3*x*x-4*x+2)/(2*y)
    z=m*m+2-x-u
    return z,m*(x-z)-y
def local(N,p):
    e=0
    while N%p==0:
        N//=p; e+=1
    if p==2: return e%2,N%8
    return e%2, (1 if pow(N%p,(p-1)//2,p)==1 else -1)
R=None
for n in range(1,13):
    R=add(R,P)
    if n not in (3,6,9,12): continue
    t=1-R[0]; u,v=t.numerator,t.denominator
    N=u**6-30*u**4*v**2-24*u**2*v**4-v**6
    print(n,n%6,1 if N>0 else -1,
          [local(N,p) for p in (2,3,5,7,23)])
```

Main, canonical paper and PR83 unchanged.
