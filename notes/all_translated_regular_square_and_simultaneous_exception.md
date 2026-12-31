# Entire translated orbit: quantitative regular correction and simultaneous exceptional reduction

2026-12-19. Proof given, AI-assisted; independent review pending. Continues
correction_local_detectability_inert_square_tail.md, horizontal_regular_square_lift_tail.md
and full_circle_balanced_reflection.md. No absolute original sign theorem.

Let Q_n=nP+T_base, t_n=1-x(Q_n), g_n=sign F_n, B_n=B2(t_n)B3(t_n).
The exact reflection identity is J_n=W(E_tn)W(E_-tn)=g_n B_n T_n, with
T_n the parity of inert p>=5 of positive even F_n valuation.
Throughout this note density on the entire translated branch means n=1,...,N.
It is not the conditional density on m=864k+3 or k=0 mod124085.

## 1. Improved explicit reciprocal-order tail

For a positive rational x(rP)=A/B reduced, H=max(A,B), the duplication
formula has unreduced coordinates ((A^2-2B^2)^2,4AB(A^2-2AB+2B^2)).
Their common divisor is at most 4: at odd p a common factor would
force A^2=2B^2 and A^2-2AB+2B^2=0 with A,B units, hence p=2,
impossible; if A is even and B odd the numerator has 2-adic valuation
exactly 2, and otherwise it is odd. As all real x(rP)>0, the maximum
of the two unreduced coordinates is at most 4H^4. For the denominator
this follows from monotonicity of b(1-2b+2b^2) and a(a^2-2a+2)
on [0,1], according as A>=B or B>=A. Lower bound H^4/2: if A>=B
and B/A<=1/4 use the numerator; otherwise the denominator is
>=4*(1/4)*(1/2)*H^4; if B>=A the numerator is >=H^4.
Thus for h=log H,
    4h-log 8 <= h(x(2rP)) <= 4h+log 4.
Write L=lim_j 4^(-j)h(x(2^j P)) (twice the usual canonical height).
The Neron-Tate quadratic law gives L(rP)=r^2 L(P).
Exact four-step duplication shows H(x(16P))<2^160, so
    L(P) <= (160 log 2+log 4/3)/256 < .44.
The lower duplication inequality then gives
    h(x(rP)) <= .44 r^2+log 8/3.
For the integer Weierstrass model, reduced x-denominators B are
squares (at a negative x valuation, 3v(x)=2v(y)).
Therefore log sqrt(B_r) <= .22 r^2+.35.
Every good prime of exact order r=ord(P mod p) divides sqrt(B_r).

For integer Y>=10^6 set x=Y^(1/3)>=100, T=floor(2x).
In (Y,2Y] the number with exact order r is <=(.22r^2+.35)/log Y.
The total number of primes in the shell is <=2Y log2/log Y
by the central binomial coefficient. Hence
    sum_(Y<p<=2Y) 1/(p r_p)
      <= [ .22 T(T+1)/2 + .35 sum_(r<=T) 1/r ]/(Y log Y)
          + 2 log2/[(T+1)log Y]
      <= [ .22*2.01 + .007 + log2 ]/(Y^(1/3)log Y).
Use T(T+1)/2<=2.01x^2, sum 1/r<=T<=2x, .7x<=.007x^2,
and T+1>2x. With log2<.694 and 2^(-1/3)<.794, geometric
dyadic summation bounds the coefficient by 6. In particular,
    sum_(p>Y, good) 1/(p r_p) <= 6/(Y^(1/3) log Y).
This improves the earlier constant 25 (here only asserted for Y>=1m).
Canonical-height quadraticity is the usual Neron-Tate theorem;
see Silverman, Arithmetic of Elliptic Curves, VIII.9. The remaining
height and counting constants are explicit and independently replayed.

## 2. Complete all-translated scan and unconditional regular moving product

Scan every inert p<=1m with generator P, offset T_base
(not generator 864P, offset 3P+T_base). Exact BSGS checks minimal
orders and enumerates every root-hit class. For each root-hit class
the independent modular ladder verifies formal depth one, simple
sextic derivative and nonzero first lift slope. The p=23 active
roots are checked directly as in the preceding scan. All pass.

 p cutoff     active   hits     even duty upper (rounded up)
 100              2       6    .00955433455435
 1000            10      36    .00985051412559
 10000           73     198    .00991839325349
 100000         581    1576    .00992286434020
 1000000       4824   13266    .00992323101211

Fix 0<eta<1, X_N=N(log N)^(1-eta), and let R_N(n) be the product
of all REGULAR inert even-depth signs at p<=X_N. There are at most
12 square-hit residue classes mod p r_p per regular p>1m, by the
prior simple-root formal lifting theorem. For Y=1m, the upper
prefix fraction contributed by Y<p<=X_N is bounded by
    12 sum_(p>Y) 1/(p r_p)+12 pi(X_N)/N.
The second term tends to zero for fixed eta. For p<=Y, the even
duty uses exactly 1/[r_p(p+1)] per hit, not the square-hit upper.
Thus
    limsup_N #{n<=N:R_N(n)=-1}/N
       <= .00992323101211 + 72/(100 log(10^6))
       < .06203857.
The remaining factor U_N(n)=T_n/R_N(n) consists exclusively of
exceptional even-depth primes (none active through 1m) and regular
primes exceeding X_N. It is not estimated here.

The real g_n positive phase mass is delta=.2038673129195...
as in the translated carrier note, also on the entire translated
branch by irrational elliptic rotation. B_n has a finite period:
the explicit B2,B3 tables depend on finitely many clopen projective
2/3-adic conditions; the local group closure is compact and
preimages of those conditions are periodic along n. If J_n is
eventually periodic on the entire translated branch, its product
with B_n is eventually periodic. Hence T_n=g_n B_n J_n has
negative density at least delta. The union bound gives the
necessary obligation
    liminf_N #{n<=N:U_N(n)=-1}/N
       >= delta-.06203857, numerically about .14182874.
A rigorous midpoint-Lipschitz enclosure .20385<delta<.20389
(replayed with integer square-root interval evaluation) gives the
certified lower bound >.1418. The displayed regular bound is also
certified by the rational lower bound log(10^6)>13.81551055.
This condition is about reflected RELATIVE signs only.
If instead one merely studies g_n B_n R_N(n), for every proposed
period q choose a fixed multiple s of q and of the period of B_n
such that the raw g positive arc and its shifted arc are disjoint.
Then the truncated moving product has lag-reversal lower density
at least 2delta-2*.06203857, about .2836575 (rigorously >.2836). At shifted endpoints
use the SAME cutoff X_N: the counting bound over n+s<=N+s with
X_N<=X_(N+s) applies directly to square incidence, and fixed
finite duties are unchanged. No uniform moving-lag claim.

## 3. Conditional local-phase compensation, including the previous narrow progression

A different consequence avoids ANY factor proportional to the frozen
modulus in the final qualitative statement. Let A be any fixed
nonempty arithmetic progression (in particular the previous
m=864k+3, k=0 mod124085). For a fixed Y>=1m, R_N differs from the
fixed regular product R_<=Y on upper unconditional density
<=72/(Y^(1/3)log Y). Conditional on A this bound is divided by
its positive fixed density, and still tends to zero. For a fixed
finite collection of regular primes the arbitrarily high valuation
digits can be discarded with density tending to zero, so R_<=Y
can itself be approximated by finite periodic binary signs.

Consequently R_N is uniformly approximable in upper prefix-density
error by periodic signs (not pointwise, and not with a fixed
period independent of the approximation error). On any fixed
congruence class and real phase sector of positive density, its
limiting conditional distribution exists and is independent of
the real phase, conditional on that congruence class. Proof:
first take any fixed periodic approximant, for which irrational
rotation on each residue class gives exact phase independence;
then bound disagreement using the uniform upper density error
divided by the density of the fixed event, and send approximation
error to zero. The same argument gives convergence of disagreement
with any fixed periodic approximant in every such event.

Given epsilon>0 and starting progression A, choose a periodic
approximant with relative error <epsilon on A. Decompose A into
its finitely many common-period subprogressions; one A' has
conditional limiting error <epsilon, and the approximant is a
constant c there. This same conditional error bound holds on
EVERY fixed real sector within A'. One may require A' to refine
any prescribed additional modulus, by subdividing before taking
the minimum mean error.

If J_n is eventually periodic on A, choose A' refining its period
and B_n's period. Then J_n B_n has some fixed sign j on A'.
On the real sector with g_n=-jc the unknown U_N=T_n R_N must
be negative with conditional lower frequency >=1-epsilon;
on the other g_n sector it is negative with conditional upper
frequency <=epsilon. Both sectors have positive relative density.
In particular periodic reflected transfer would force the
exceptional/very-large-prime population to approach perfect
phase-selective compensation on arbitrarily fine arithmetic
cells, not merely to supply an unconditional fraction near 20%.
This is a necessary condition, NOT a proof that those tails
cannot do so. It works inside the originally selected progression
without imposing the all-translated numerical .06203857 bound there.

## 4. Exceptional square hits require simultaneous elliptic Wieferich conditions

Let Q be a geometric sextic zero point on J, K=Q(t(Q),y(Q)).
As proved in moving_norm_lag_square_finiteness.md, K has degree12,
and the automorphism over Q(t(Q)) sends Q to -Q. Set S=Q-T_base.
The two points P,S are Z-linearly independent over K:
the preceding automorphism fixes P and sends S to -S, so a torsion
relation aS+bP=O implies 2bP=O and b=0. S is not torsion: at
p=7 the simple sextic lift t=3, Q=(5,1) has S reduction of order12;
at p=47 the simple lift t=9, Q=(39,7) has S reduction of order56.
These are degree-one local embeddings by Hensel (simple D root
and y nonzero). Prime-to-residue-characteristic torsion injects
under good reduction, so the order at p=7 forces 3-torsion in
the order of S while the order at p=47 excludes it. Both finite
group orders were independently replayed.

For p>23 inert and good, select an accessible reduction of Q
matching Q_n. The derivative and y are nonzero mod p, so there
is a unique Hensel Q lift matching it, giving an embedding of K
in Q_p. Write E_i=kernel of reduction mod p^i on J(Q_p).
Since primitive denominator of t_n is a p-unit, p^2|F_n iff
Q_n-Q belongs to E_2, equivalently nP-S belongs to E_2.
The ordinary root-hit condition is nP-S in E_1.
Let r=r_p. It is prime to p: #J(F_p) is even from T_base and
less than 2p by Hasse for p>23. Multiplication by r acts invertibly
on the formal quotient E_1/E_2, so
    p^2|F_n  iff  n[r]P-[r]S belongs to E_2
on that root-hit class.
If p is exceptional for P, i.e. [r]P belongs to E_2, this becomes
    p^2|F_n  iff  [r]S belongs to E_2.
As [r]S belongs to E_1 by accessibility, using #J(F_p) instead
of r is equivalent (its ratio to r is a p-unit).
Thus a P-Wieferich prime can contribute an exceptional correction
only if it is simultaneously Wieferich for the independent
algebraic point S at an accessible degree-one prime of K.
This is an exact necessary AND sufficient condition for an
exceptional square-hit class, not for positive even valuation
(which can still depend on deeper digits). It does not assume
independent random lifts. It reduces the exceptional population
to a simultaneous two-point condition; no known bound sufficient
for its orbit-index density was found. A probability heuristic
for simultaneous vanishing would not be a proof. The ordinary
large-prime tail p>X_N remains a separate problem.

## Verification and status

code/verify/pr93_all_translated_inert_square.py was executed end-to-end.
Uses the existing exact C++ scanner with the explicit generator/offset
replacement and independent modular ladder. All 13266 active slopes,
the 4824 formal-depth checks, the directed duty sums, explicit height
constants, reduction-order certificates, and rational real-integral
and logarithm bounds passed. No new rational
F factorization, no full CI or independent human review.
The new unconditional bound is for regular corrections through
the moving cutoff on the ENTIRE translated branch; the conditional
phase theorem works on any fixed subprogression. Neither proves the
full T or J aperiodic, nor excludes eventual original W=-1.
Main and PR83 unchanged.
