# Fourth norm neutrality: two coprime Gaussian norms and exact ternary restriction

2026-12-16. Proof given, AI-derived; independent review pending. Continues nodal_companion_inherited_norm_triple.md at 6ffe8e8. Only the original nP branch and the fixed k=12 nodal-square twist. Does not prove infinite M=1, nor infer original sign from M=1 alone. Main and PR83 unchanged.

## 1. Separate the fourth norm into two coprime integers

Write x(nP)=m²/v, with v=D0², gcd(m,D0)=1, as in canonical paper F.20 and its isogeny proof; t=u/v=(v-m²)/v, primitive, v>0. Also 1+t² is a rational square. Define
    U=u+v=2v-m²,
    H=v^8 N(u/v),
    N=46647 t^8+11663 t^7-92304 t^6-11634 t^5-54 t^4
      -11640 t^3+92376 t²+11665 t-46665.
The previous exact formula is d=64 N(t)/((t²-1)^3(1+t²)). Modulo rational squares, (t²-1)^(-3) has the class of -(1-t)(1+t). The factors 1-t, 1+t², v, v^8 and 64 are squares on this orbit. Therefore
    [d]=[-UH] in Q*/Q*².
Both U,H are odd because u,v have opposite parity. The congruence H=N(-1)v^8=-54 v^8 modulo U and gcd(U,v)=1 give gcd(U,H)|54. At3, the established reduction of P of order3 implies t=0 or infinity mod3, so 3 does not divide U. Hence gcd(U,H)=1 at every index. Neither integer vanishes. Consequently, writing M(a)=product of p=3 mod4 with odd valuation in a,
    M_n=M(U) M(H),
with disjoint prime supports. This identity holds for the full odd-inert-prime product defined by d, whether or not an exceptional nodal disc occurs; when interpreting M as the extra root-number contribution keep the exceptional correction separate as in section75.

By the classical sum-of-two-squares criterion for positive integers, M_n=1 iff BOTH
    |U|=a²+b², |H|=c²+e²
for some integers a,b,c,e. These are independent coprime conditions, not a single parity cancellation. Equivalently |d| is a rational norm from Q(i); the absolute value is essential for even n, where negative d can occur. Moreover U=2D0²-m² implies every odd prime dividing U has (2/p)=+1, so any inert witness from U is 7 mod8.

## 2. Necessary real arcs

An odd positive integer that is a sum of two squares is 1 mod4. For odd n, u=0 mod8 and v odd square (canonical dyadic law), so U=1 mod4, H=-46665=3 mod4. For even n, v=0 mod4 and m odd, so u=-1 mod4, U=3 mod4 and H=46647=3 mod4. Thus neutrality requires:
    n odd: U>0 and H<0;
    n even: U<0 and H<0.
The two simple real zeros of N are alpha=-1.041932114577... and beta=.958646949745..., and N<0 exactly between them. Therefore M=1 implies
    odd n: -1<t<beta;
    even n: alpha<t<-1.
In particular the negative-d arc for odd n, used in the opposite-sign rank-bearing theorem, is excluded. Under eventual negative original signs, a neutral fourth norm cannot select companion positive signs at any nonexceptional index: W(V)=W(E) when M=1. This is a logical obstruction to using fourth-norm neutrality alone to settle the rank disjunction, not a proof of finite neutrality.

## 3. Exact 3-adic even-valuation density

At3 the curve J has good reduction and P has order3 modulo3. The point [3]P has x=49/9,y=-287/27, formal parameter w=-x/y=21/41 of valuation1. The formal group on 3Z3 has an isometric logarithm. In the coordinate k in Z3, w([3k]P)/3 is restricted analytic with reduction c k mod3 for a unit c=2 mod3. One can see this by scaling the formal logarithm by3: the non-linear terms are divisible by3 since v3(3^(j-1)/j)>=1 for j>=2, and its inverse has the same property. The constant and linear coefficient of the scaled series give the stated reduction. Thus for n=+/-1+3k, t(nP) belongs to 3Z3 and t/3 is restricted analytic with reduction a nonzero linear function of k, with derivative a unit (the invariant differential at +/-P has y a unit). Hensel and the difference quotient give a measure-preserving isometry of Z3. Since N(0)=-46665 has valuation2 and N'(0)=11665 is a unit, N(t(nP))/3 also reduces to a nonzero linear function of k, and has a unique zero kappa with
    v3(H)=1+v3(k-kappa)
on each of these two index discs. Here v is a 3-unit. Even valuation occurs with conditional probability 1/(3+1)=1/4, by summing the geometric masses of odd valuations of k-kappa.

For n=3k, use s=1/t and the polynomial Nrev(s)=s^8 N(1/s). At O the expansion s=-w²+O(w^4) has integral coefficients. Consequently s/9 reduces to -k² mod3, with the corresponding derivative -2k (use c²=1 mod3). The polynomial Nrev(s) has constant 46647=9*5183, linear coefficient 11663, and higher terms divisible by s². Thus the restricted analytic function F(k)=Nrev(s(k))/9 reduces to
    2-2 k² mod3.
For k=0 mod3 it is a unit and v3(H)=2. For each k=+/-1 mod3 the zero of the reduction is simple. Hensel gives a unique kappa in the disc with v3(H)=2+v3(k-kappa). This equality follows from the unit derivative on that disc and the integral difference quotient; u is a 3-unit. Here v3(k-kappa)>=1 and the probability that it is even is 1/4. At k=0 formally n=0 is excluded as an integer index, but its continuous chart at infinity has no singularity in the scaled function and does not affect Haar measure.

The exact density of even v3(H) for all integers n is therefore
    (2/3)*(1/4)+(1/3)*(1/3+(2/3)*(1/4))=1/3.
The count transfers to actual integer indices: finite residue conditions have their exact densities, and the tails of the finitely many simple-root discs have vanishing density by ordinary residue counting. It is not an infinite-prime product interchange.

## 4. Combined real and ternary bound

The above 3-adic event is independent of parity and real orbit position in limiting density: first truncate its three-adic discs, apply CRT with mod2, and use irrational real elliptic rotation equidistribution on every fixed arithmetic progression. The removed deepest discs have vanishing upper density. Write f(z)=1/sqrt(z(z²-2z+2)), Omega=integral_0^infinity f(z) dz. Let
    mu_o=integral_(1-beta)^2 f(z) dz / Omega,
    mu_e=integral_2^(1-alpha) f(z) dz / Omega.
These are the Haar real masses of the necessary odd and even arcs. Combining the independent necessary conditions gives the rigorous integral upper bound
    upper_density{n:M_n=1} <= (mu_o+mu_e)/6.
Numerical quadrature (mpmath 35 decimal digits, not interval-certified) gives Omega=4.03646165391166743, mu_o=.51961847718458643, mu_e=.00511353246312552, and bound approximately .0874553349412853. This is an upper bound, not the actual density or an infinitude claim. It uses only the inert prime3 and real signs, before any other inert primes are excluded.

## 5. No rational-function Gaussian norm identity on the fixed base

The genuine rational norm equation on the base is a²+b²=d or a²+b²=-d with a,b rational functions. Neither has a solution over Q(J) or Q(J') (for the second use the pullback t=1/X-X/4). Indeed at either real simple root alpha,beta of N, t<1, so the point(s) on J with z=1-t have y²=z((z-1)²+1)>0. The map t is unramified there because y!=0. At each such real smooth point d has a simple zero. For two real rational functions, the valuation of their sum of squares at a real point is always even: if the valuations coincide, their leading real squares add without cancellation. The same argument works for -d. On J' the same real points lift via X=-2t+2sqrt(t²+1)>0 and Y²=4X²(1-t)>0, and t'(X)=-1/X²-1/4 is nonzero. Thus the obstruction persists after the auxiliary 2-isogeny and any unramified real lift. This rules out a single rational-function Gaussian norm identity on these fixed elliptic curves; it does not exclude infinitely many individual rational norm specializations, or sections on ramified or non-real covers.

## 6. Actual finite replay

Executed local Python Fraction elliptic additions n=1..12, homogeneous H evaluation, gcd(U,H)=1 at all rows, and trial of all p=3 mod4 below20000 for an odd valuation. n=1: d=2986560=2^6*3²*5*17*61, M=1 (complete exact factorization). For n=2..12 the following witnesses prove M!=1:
    n     witness p     factor
    2      7            U
    3      31           U
    4      7            U
    5      31           U
    6      23           U
    7      2239         U
    8      7            U
    9      19           H
    10     7            U
    11     31           U
    12     79           U
At 9P, the inherited triple centre therefore does not extend to fourth-norm neutrality, even though the source has positive sign. No full factorization of the large H values claimed. SymPy exact identity d=64 N/((t²-1)^3(1+t²)), gcd(N,N')=1, N(-1)=-54 and real-root isolation executed. Also exact valuations of H at3 for n=1..41 checked as a finite diagnostic, not as proof of the Haar density. No new root-number engine, full CI or human review.

The precise remaining infinitude problem is the simultaneous sum-of-two-squares property of two coprime integers U,H on a fixed thin elliptic orbit, in the indicated real arcs. A proof of rational points on the whole norm surface or finite-local solvability is not sufficient to produce infinitely many original indices. Nor does M=1 itself force a positive sign; it merely removes the extra twist correction. No H conclusion.
