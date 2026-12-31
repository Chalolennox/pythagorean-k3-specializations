# Full rational circle: aperiodicity of the correction and horizontal joint characters

2026-12-19. AI-derived; independent review pending. Uses the exact
reflection identity and binary-sextic large-square tail in
full_circle_balanced_reflection.md. This theorem is for height-ordered
all rational unit-circle parameters under rational circle rotations.
It is NOT a theorem about the thin elliptic orbit.

## 1. Exact relative identity for the correction

Write (t=u/v) primitive, (v>0), and
F=u^6-30u^4v^2-24u^2v^4-v^6. Put g=sign F, W=W(E_t), C=Wg.
Because F is even in t, g(-t)=g(t). Thus C(t)C(-t)=W(t)W(-t)=J(t),
where the established exact identity is
    J(t)=g(t) B2(t) B3(t) T(t),
    T(t)=(-1)^#{p>=5:p=3 mod4, v_p(F)>0 even}.
B2 and B3 are the established local reflection factors. In particular
B2=B3=-1 for t=31/49 modulo 128 and modulo 27. This works on ALL
rational parameters satisfying those congruences, not only Q_m.

Let cylinder A require those congruences and t=0 mod 7,11,19,23.
It has positive height density in each nonempty open real sector of
P^1(R) by primitive lattice equidistribution and CRT. In A the product
B2 B3=+1 and no inert prime 5<=p<=23 divides F. Hence J=g T.

For p>23 inert, D(t) is separable modulo p (disc supported on 2,3,23).
p^2|F requires a finite affine root modulo p^2, and there are at most
six simple lifts. The primitive projective local measure is at most
6/[p(p+1)]. On A and any fixed positive-measure real sector, these
bounds are unchanged by finite-prime equidistribution. The binary
sextic large-square-divisor tail of Greaves (Power-free values of
binary forms, QJM 43 (1992) 45-65; see also Lemke Oliver-Thorne,
Rank Growth of Elliptic Curves in Non-Abelian Extensions, Lemma 6.2
proof, DOI 10.1093/imrn/rnz307) allows passing to the infinite union,
as in full_circle_balanced_reflection.md. In detail split p>Z at
(log H)/3, use simple root counting on intermediate primes, then
Greaves for the large-square-divisor tail. Consequently conditional
upper height density of T=- is <=
    sum_{p>23,p=3 mod4} 6/[p(p+1)]
    <= (3/8) sum_{j>=7} 1/[j(j-1)] = 1/16.
The last bound uses p=4j-1, p(p+1)>=16j(j-1).

## 2. Rational rotations and preservation of cylinder

Use an infinite-order rational circle rotation R acting on the
stereographic parameter by R(t)=(a t+b)/(a-b t), primitive integer
(a,b). The explicit test is R(t)=(t+2)/(1-2t), angle with cosine -3/5
and sine 4/5. Its order is infinite: rational coordinates of a
root of unity give only the four roots in Q(i).

For arbitrary primitive (a,b), the determinant a^2+b^2 is a unit at
every inert odd prime. If a,b are both odd, R^2 has a primitive
matrix obtained by dividing its entries by 2, of odd determinant.
Thus after at most squaring, the rotation is integral invertible
projectively at 2,3,7,11,19,23. For any prescribed positive h, choose
a positive multiple n of h (and of 2 and the finite projective orders)
acting as the identity modulo all defining moduli of A. So R^n
preserves A. It is still infinite-order, hence its real rotation
is irrational. The even-degree real sign g is a nonconstant step
function on the projective circle, so some nonempty open sector I
has g(t)g(R^n t)=-1. Otherwise g would be invariant almost everywhere
under irrational rotation, which is impossible.

For the explicit rotation above, the projective orders modulo
128,27,7,11,19,23 are 64,36,8,6,5,24; lcm 2880. Write
(1+2i)^2880=A0+i B0 with simultaneous sign chosen A0>0.
Exact integer computations give -13/100<B0/A0<-3/25.
Therefore for 6<t<7, 0<R^2880(t)<7/(1+6*3/25)<sqrt(30).
Here g(t)=+1 (t>6) and g(R^2880 t)=-1 (0<t^2<30), so
I=(6,7) works, with all cylinder congruences unchanged.
This supplies an explicit full-circle horizontal test with no sextic
factorization at the enormous rotated height.

## 3. Rigorous mismatch bound

For a fixed rotation R^n, its rational Mobius map is injective and
maps primitive inputs of height <=H into primitive outputs of
height <=C_n H for a finite constant. For any finite collection of
inert p>23 its matrix acts bijectively on projective integers mod
p^2, hence preserves the corresponding local measures. Thus the
same upper bound 1/16 holds for T(R^n t)=- conditional on A intersect I.
Here it is important not to assume a uniform Greaves error over
varying n: choose n FIRST and keep it fixed. For primes beyond a
further cutoff Z, the transformed large-square tail is bounded by
the unconditional count at height C_n H, using injectivity; taking
H->infinity and then Z->infinity makes this zero. The finite p<=Z
local measures are invariant, giving the claimed bound.

By a union bound, on at least 7/8 lower conditional height density of
A intersect I both inert parity corrections are +1. On that population
    J(t) J(R^n t) = -1.
Equivalently for f=C or W,
    [f(t) f(R^n t)] [f(-t) f(R^{-n}(-t))] = -1.
Thus at least one of the two reflected horizontal edges reverses.

## 4. Aperiodicity theorem, including horizontal rules

Use height H(t)=max(|u|,v), one representative per rational t.
For every infinite-order rational circle rotation R, every positive
integer h, and each f in {C,g,W}, the set
    B_h(f)={t rational:f(R^h t)!=f(t)}
has strictly positive LOWER height density.

For C,W, choose n multiple of h as above. The positive lower-density
set in section3 forces at least one reversing h-edge along one of
the two finite paths of n/h steps (the second path is reverse
oriented because reflection conjugates R to its inverse).
Each starting parameter of such an h-edge is obtained from the
input t by one of finitely many fixed rational Mobius maps (including
reflection). Those maps are injective, and all enlarge height by
at most a common finite constant. Counting the finite union gives
#B_h(f) at the larger height >= a positive constant times H^2.
Adjusting H proves positive lower density, not just an isolated
counterexample. For g itself the real symmetric-difference sector
g(t)g(R^h t)=-1 already has positive measure for every nonzero h.

For each fixed s>0 define the horizontal f-carrier
    D_s(f)(t)=f(t)f(R^s t).
It too has strictly positive lower height disagreement density
against every nonzero rotation lag h. Indeed a discrepancy of
f at lag 2sh forces a discrepancy of D_s(f) at lag sh at one of
the s-spaced starts i=0,...,h-1 by multiplying telescoping products
of h D_s values at t and at R^(sh)t. Such lag-sh discrepancy forces
some lag-h discrepancy of D_s along s consecutive h-steps.
Again all involved changes of parameter are finitely many fixed
Mobius transformations, so positive lower density transfers by
the same counting argument. Thus no horizontal joint character of
(D_s(C),D_s(g)) is eventually globally periodic in height:
the three nontrivial characters are D_s(C), D_s(g), D_s(W).
No permanent synchronization or antisynchronization on the full
rational circle beyond a finite height cutoff; also cannot have
zero-density mismatch for any fixed nonzero rational rotation.

## 5. Boundary of the theorem

This is a new full-circle result using only the reflection transfer
identity and the manageable even-inert square-divisor correction.
It neither asserts aperiodicity of each individual rational rotation
orbit nor of the markedly different elliptic recurrence Q_m=mP+T.
A rational rotation generally does not preserve that recurrence or
even the squareclass locus of its parameters. The all-rational
height density does not imply sign changes at any particular thin
orbit. To transport the mechanism we would need an analogous
reflection/translation acting on actual orbit points and control
of the large-square-divisor tail there. No assumption of that
transport, no new absolute orbit signs, no full CI or independent
review. Main and PR83 unchanged.

Verification: code/verify/pr93_full_circle_correction_aperiodicity.py
checks exact projective orders, integer slope inequalities, real
sextic reversal and the telescoping 7/8 bound. Executed locally.
