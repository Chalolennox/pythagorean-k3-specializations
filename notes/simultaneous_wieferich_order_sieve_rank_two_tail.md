# Simultaneous exceptional order sieve and rank-two accessible-prime tail

2026-12-19. AI-derived; independent review pending. Continues
all_translated_regular_square_and_simultaneous_exception.md.
J:y^2=x^3-2x^2+2x, P=(1,1), T=(0,0), Q_n=nP+T.
D(t)=t^6-30t^4-24t^2-1, K=Q(t(Q),y(Q)) for a geometric
D-zero Q on J, S=Q-T. As proved in the preceding note,
[K:Q]=12, P,S independent, and at each accessible p>23
a P-Wieferich prime can yield a square hit only if also [r_p]S
has formal depth at least two in a matching degree-one completion.
This note gives an order-wise exclusion independent of prime size,
an explicit rank-two height and counting bound, and a new uniform
regular-tail constant. It does not solve the unrestricted tail.

## 1. A factorization-free order sieve

Let w_r=psi_r(P), with w_1=1,w_2=2,w_3=3,w_4=-20 and the usual
division polynomial recurrences. At good odd p, v_p(w_r) equals
the formal parameter depth of [r]P whenever rP reduces to O;
otherwise w_r is a p-unit. Define A_r from |w_r| by removing
all powers of 2,3,23, and all primes dividing w_(r/q) for
prime q|r. Remove a prime support without factoring by iterating
gcd and division until the gcd is 1. For p>23 with r_p=r,
the p-adic depth is unchanged in A_r. All p>23 dividing A_r
have exact order r.

Work in R_r=(Z/A_r Z)[t]/D(t), if A_r>1. On the Kummer line
x(S)=2/(1-t), since translation by T gives x(Q+T)=2/x(Q).
Thus base coordinates for S are (2:1-t). For a point with
coordinates (X:Z) use duplication
    dbl((X,Z))=((X^2-2Z^2)^2,4XZ(X^2-2XZ+2Z^2)).
For A,B differing by S, with coordinates (X:Z),(U:V),
differential addition has coordinates
    ((XU-2ZV)^2*(1-t), 2*(XV-UZ)^2).
The formula follows from x(A+B)x(A-B)=((x(A)x(B)-2)/(x(A)-x(B)))^2.
Binary ladder from O,S gives (x_r:z_r) for [r]S in R_r.
These formulas preserve primitive projective coordinates at
each relevant p>23 and matching completion: duplication has no
common zero in good odd characteristic. For differential addition,
if both coordinate expressions vanish and neither input is O,
the inputs have identical x, with x^2=2. Then A=B or A=-B,
so their difference is O or a point twice a point with x^2=2,
hence T by duplication. Neither equals S mod p: D(1)=-54,
D(t) has no root arising from any 2-torsion (in t coordinates
t=1 or t^2=-1, D=-54 or -8), and S is integral, finite, and
not O or T. If one input is O, the other is ±S, and the formulas
are primitive as x(S) is a nonzero finite unit. Thus no hidden
cancellation of local depth occurs. At any prime where rS
reduces to O, z_r has valuation twice its formal depth.

Compute N(z_r) mod A_r as the determinant of multiplication
by z_r in the free rank-six algebra R_r, using the monic basis
1,t,...,t^5. Define the integer
    G_r=gcd(A_r,N(z_r)).
If a p>23 is accessible with r_p=r then [r]S reduces to O
at a matching completion and p divides G_r. If it is in addition
P-Wieferich, p^2 divides A_r and z_r is 0 mod p^2 at that
completion (ordinary S depth at least one already suffices),
so p^2 divides G_r. In particular a simultaneous Wieferich hit
requires p^2|G_r. A squarefree G_r rules out even the broader
population of accessible P-Wieferich primes of that order.
The norm statement follows from the degree-one local factor
or directly from the norm product in Q(t), and reduction modulo
A_r does not change determinant residues at p^j|A_r.
We use necessary conditions only: G_r divisors need not be
accessible on the actual translated orbit, or even inert.

## 2. Executed all-prime order exclusion

The exact integer sweep through r=300 gave the following COMPLETE
list of nonunit G_r (all omitted orders have G_r=1):
 32:2113, 36:229, 39:83, 72:4073, 83:163, 84:149,
 92:35657, 96:173, 136:1151, 155:617, 156:2141,
 163:307, 169:673, 196:397, 202:1601, 215:1259, 220:2269,
 241:491, 261:1009, 280:557, 288:541, 292:9281.
All 22 G_r are squarefree by exhaustive integer trial-square
division. Their maximum is 35657 (=181*197). Thus for any
p>23, with NO prime cutoff:
  r_p<=300 and p accessible => p<=35657 and P is regular.
This excludes exceptional hits of those orders altogether.
The prime p=29 known depth-two positive control at r=12
is excluded as inaccessible by G_12=1, not by a false claim
that w_12 is squarefree. The six inert accessible pairs in the
independent previous scan through 1m with p>23,r<=300
(p,r)=(83,39),(163,83),(307,163),(491,241),(1151,136),(1259,215)
all divide their respective G_r. No claim that every divisor of
G_r is accessible.

## 3. Rank-two height restriction at accessible primes

Use L(R)=2 times the canonical height of R, with the conventional
absolute logarithmic x-height h; L=lim_j 4^(-j)h(x(2^j R)).
We have L(P)<.44 from the preceding note. The involution of
K/Q(t) fixes P and sends S to -S, hence the canonical height
pairing <P,S>=0 by Galois invariance. Thus
    L(aP+bS)=a^2 L(P)+b^2 L(S).
For the upper height inequality on the complex/real Kummer
charts, the doubling polynomials have l1 bounds <=20 H^4,
and are integral at nonarchimedean places, so
    h(x(2R))<=4h(x(R))+log20
over every number field.
Compute four doublings of Q in Q[t]/D (also x(16S)=x(16Q))
with polynomials A,B, and the primitive part of
Res_t(D(t), B(t)X-A(t)). It has degree six and coefficient
l1 sum <2^1652, exactly checked. Since it is a power of the
minimal polynomial of x(16S), its logarithmic Mahler measure
divided by 6 equals the absolute height of x(16S), and its
Mahler measure is at most the coefficient l1 sum. Therefore
    L(S)< [(1652 log2)/6+log20/3]/256 < .75.
For a uniform lower duplication bound, on the two affine charts
choose coordinate u of absolute value <=1 (locally).
For f=(u^2-2)^2,g=4u(u^2-2u+2), we have
    (12u^2-16u+16)f+(-3u^3-2u^2+10u+8)g=64.
For f=(1-2u^2)^2,g=4u(1-2u+2u^2), we have
    (192u^2-128u+64)f+(-96u^3-32u^2+80u+32)g=64.
Divide by 64. The larger total coefficient l1 norm is 39/4,
and nonarchimedean loss is confined to powers of 2 with
bound 64. Summing the local bounds with normalized weights,
    h(x(2R)) >=4h(x(R))-log624.
Consequently for nonzero V=aP+bS,
    h(x(V)) <= .44 a^2+.75 b^2+log624/3
              < .44 a^2+.75 b^2+2.15.
The square-root denominator ideal D_V (negative x valuations
divided by two) has log norm <=6h(x(V)), since K has degree12
and the model is integral.

At a matching degree-one completion of an accessible prime,
the subgroup generated by P,S mod p is cyclic of order r=r_p.
If the prime is simultaneous exceptional (P exceptional and
[r]S depth>=2), the same holds modulo p^2: r is prime to p,
and the previous note gives S congruent to an integer multiple
of P modulo p^2. P has the same order r at both depths.
Take l=floor sqrt(r). Among the (l+1)^2>r points aP+bS
with 0<=a,b<=l two coincide. Their difference is a nonzero
global point V by independence, |a|,|b|<=l, reducing to O
at depth 1 (or depth 2 in the simultaneous exceptional case).
After negation and conjugation of S (which carries the degree-one
place to another above the same rational p), we can take both
a,b nonnegative. For the simultaneous exceptional case
2 log p<=log Norm D_V<=6h(x(V)), so
    log p <3.57 r_p+6.45.
For any accessible prime without exception hypothesis, similarly
    log p <7.14 r_p+12.9.
This is a logarithmic lower bound on order, improving the
square-root-log bound using only the rational point P.
It does not give a uniform bound on the number of high-order
exceptional primes.

## 4. Square-root power-saving reciprocal-order tail

For every integer Y>=1m and real R>=300 let A(Y,R) count
accessible p in (Y,2Y] with r_p<=R. Put l=floor sqrt(R)>=17.
Assign each p to one nonzero pair 0<=a,b<=l from the preceding
pigeonhole argument. Counting distinct prime divisors of each
denominator norm gives the upper bound
    A(Y,R) log Y
       <=6 sum_(0<=a,b<=l,(a,b)!=(0,0)) (.44a^2+.75b^2+2.15)
       <=6[1.19*l(l+1)^2(2l+1)/6+2.15(l+1)^2]
       <3 l^4 <=3 R^2.
The coefficient inequality after dividing by l^4 is decreasing
for l>=17 and is <2.797 at l=17. For the simultaneous exceptional
subset the same argument divides this bound by two. For R<=300,
A(Y,R)=0 by the exact order sieve. Unlike the general rational
P count O(R^3/log Y), this rank-two count uses accessibility
and does not assume prime distribution or independent lifts.

For T=floor(sqrt(Y)/2)>=500, partial summation over r<=T
gives sum_(p in shell, r_p<=T, accessible) 1/r_p <=6T/log Y.
For r>T use the central binomial prime count bound
pi(2Y)-pi(Y)<=2Y log2/log Y. Thus
    sum_(Y<p<=2Y accessible) 1/(p r_p)
      <=6T/(Y log Y)+2 log2/((T+1)log Y)
      <=(3+4 log2)/(sqrt(Y)log Y).
Dyadic summation proves
    sum_(p>Y accessible) 1/(p r_p) <=20/(sqrt(Y)log Y),
for Y>=1m. This improves the previous Y^(-1/3) decay
for precisely the accessible primes that can affect F.

## 5. Consequences and exact boundary

Use the same whole-translated moving cutoff X_N=N(log N)^(1-eta)
and the same regular sign R_N as in the prior note. With at most
12 square-hit classes modulo p r_p and the exact prior finite
even-duty sum .00992323101211, the NEW certified bound is
    limsup_N #{n<=N:R_N(n)=-1}/N
       <= .00992323101211+240/(1000 log(10^6))
       < .02729502.
If the reflected relative transfer is eventually periodic on the
entire translated branch, the remaining exceptional and very-large
prime product must be negative on lower density >=delta-.02729502
(numerically .1765723; rigorously >.17655 by the prior real
enclosure .20385<delta<.20389). No such numerical bound is
claimed conditional on the narrow selected progression.
The conditional phase theorem from the preceding note still applies.

The new lower bound on r_p shows that a MUCH weaker sufficient
counting hypothesis for the simultaneous exceptional harmonic
sum is W(X)=O((log X)^(1-epsilon)), for any epsilon>0,
where W counts only accessible simultaneous exceptional primes.
Partial summation gives sum_(p>Y,W) 1/r_p=O((log Y)^(-epsilon)).
This also deletes the exceptional incidence in the moving cutoff
p<=X_N, since the +1 error is at most 12 W(X_N)=o(N).
It DOES NOT delete the entire unbounded exceptional population:
a prime beyond X_N may hit just one index, and summable local
duties do not justify an infinite-union density bound. Nor does it
control regular primes beyond X_N. The counting hypothesis is
not proved.

Literature: the specific common-divisor problem is the analogue
of Silverman's generalized gcd on a blowup of J x J
(arXiv:math/0407415). A very recent preprint, Aaron Levin,
arXiv:2612.27652v1, dated 2026-12-16, claims a number-field
blowup-height bound h_origin<=epsilon h_L+O(1) outside
small-degree elliptic subgroups (Theorem 1.2). If verified and
applied to the independent pair (rP,rS), it bounds the log gcd
by o(r^2); that alone cannot exclude a single square prime at
each increasing order, or prove the required weighted counting
bound. We do not rely on the new preprint or presume that
its proof has been independently verified. See also Voloch,
Elliptic Wieferich primes, for the distinction between lower
bounds on non-Wieferich primes and upper bounds on Wieferich
primes. Function-field gcd finiteness theorems do not directly
apply to this fixed number field.

Reproduction: code/verify/pr93_simultaneous_wieferich_order_sieve.py.
The modular/norm sweep through 300 was executed locally, the
squarefree assertions and prior-scan crosscheck independently
replayed, and the height-only certificate executed. The height
certificate uses exact SymPy resultants and rational log bounds.
No factorization of large division values, no new prime cutoff,
no full CI or independent human review. Main and PR83 untouched.
The full reflected transfer and absolute original sign remain open.
