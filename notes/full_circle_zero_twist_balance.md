# Absolute root-number balance for the discriminant-absorbing zero twist (2026-12-16)

Status: Proof given (AI-derived, human review pending), using canonical sections 3–4, PR93 section45 and the full-circle hypotenuse calculation, and Greaves's large-square-divisor estimate for binary sextics. Exact algebraic checks observed; script and raw output archived with this note. This concerns unrestricted rational parameters, not the thin original orbit. Main and PR83 untouched.

## 1. Extend the section45 absolute sign formula to arbitrary rational parameters

Let t=u/v with gcd(u,v)=1, v>0, exclude t=0,+/-1 (and infinity in the projective chart). Put a=v²-u², b=u²+v², c=b/gcd(b,2), F=u^6-30u^4v²-24u²v^4-v^6, D(t)=F/v^6, A=a/b, B=2uv/b, f(x)=x³+4Ax-8B. The zero twist is Z_t=E_t^(d0) with

    x0=-6B/A,
    d0=f(x0)=64t D(t)/((1+t²)(1-t²)^3).

D is monic irreducible, so d0 is nonzero at every included rational t. The point (X,Y)=(d0*x0,d0²) lies on the short twist model Y²=X³+4A*d0² X-8B*d0³. In particular all four model/point coordinates are even rational functions of t: A is even, B,x0,d0 odd. Thus Z_t=Z_-t as equations, not just isogenous. The identity is valid locally as well.

For p>=5 dividing F, the factors u,v,a,b are units; v_p(d0)=e_p=v_p(F). If e_p odd the potentially multiplicative twist has local sign (-1/p). If e_p positive even, use canonical w_p(E)=-(2t(1-t²)/p) and the unramified unit twist law. The identity

    2t(1-t²)*d0 = 128t² D(t)/((1+t²)(1-t²)²)

gives the twisted sign

    h_p(t)=-(2b*(F/p^e_p)/p).

Here b is the integer u²+v²; v^6 and the v² relating b to 1+t² are unit squares at p. This includes the extra b-character absent from the square-hypotenuse orbit in section45. Define h_p=1 at all other valuations.

For p>=5 dividing b, p=1 mod4 and the canonical local type cycle I0,III,I0*,III* proves all quadratic twists preserve the local sign (see full_circle_nodal_transfer.md). The product there is (2/c); no square-hypotenuse restriction. In fact v_p(d0)=-v_p(b), but (-1,d0)_p=1 because p=1 mod4. At every other p>=5 the original E has good reduction: this explicitly includes p|u, p|v (use reciprocal chart) and p|a (poles of x0,d0) when p does not divide b or F, and these supports are disjoint for primitive pairs at p>=5. Its twist sign is (-1/p)^v_p(d0)=(-1,d0)_p. All archimedean elliptic root numbers are -1. Hilbert reciprocity now gives the exact absolute formula

    W(Z_t)=sign(d0(t)) L2(t) L3(t) product_(p>=5) h_p(t),
    L2(t)=w2(Z_t)*(-1,d0)_2*(2/c),
    L3(t)=-w3(Z_t)*(-1,d0)_3.

Only finitely many h_p differ from 1 for each t. Unlike the nodal-square transfer, no unknown original W(E_t) appears. The only possible nonlocal factors are supported on positive EVEN sextic valuations. The correction uses the normalized sextic unit, so it is not the same as a squarefree-value restriction.

The Jacobi symbol (2/c) is a dyadic function on projective t. If v is odd, c mod8 equals the reduction of (1+t²)/g, where g=2 for odd t and g=1 for even t; if v even, use (1+(1/t)²), since u odd. This follows because odd squares are 1 mod8. Thus no integer factorization is required for L2. The functions L2,L3 are locally constant away from 0,+/-1,infinity (local root numbers are locally constant in nonsingular Weierstrass coefficients and squareclasses); each h_p is locally constant away from finitely many p-adic roots/poles. All these exceptional p-adic points have measure zero.

## 2. Dyadic reflection gives exact balance, independently of real sectors

Under the local substitution t -> -t at 2, Z_t is unchanged, (2/c) unchanged, and d0 changes to -d0. Since (-1,-1)_2=-1,

    L2(-t)=-L2(t).

The probability measure on P¹(Q2) induced by Haar on primitive pairs in Z2² is invariant under (u,v)->(-u,v). Thus its integral of L2 is EXACTLY zero. There is no need to tabulate wild local root numbers at 2 or 3 for this argument. It does not assert independence of E and Z signs. At odd p h_p(t) is a well-defined projective local function (changing a primitive homogeneous representative multiplies b*(F/p^e) by a unit eighth power), and h_p(-t)=h_p(t).

For a fixed finite prime cutoff Y>=23, truncate the h-product to p<=Y. For any fixed positive-area real sector and any fixed positive-measure finite set of odd-adic congruence conditions on primitive pairs, the truncated signed average tends to zero. Indeed primitive lattice pairs with max(|u|,v)<=H, v>0, have product distribution of the real sector and any finite collection of local measures, by CRT and Mobius inversion. Local null boundaries can be excised by finite residue neighborhoods of arbitrarily small measure. The dyadic integral remains zero even after conditioning on the real sector and the odd places. Equivalently the independence here is only that of the real and finite-adic coordinates in unrestricted rational height counting.

For the complete product use the large-square-divisor tail in Greaves, Power-free values of binary forms, QJM 43 (1992), 45–65, DOI 10.1093/qmath/43.1.45. Lemma6.2 proof in Lemke Oliver–Thorne, Rank Growth of Elliptic Curves in Non-Abelian Extensions, https://lemkeoliver.github.io/papers/21-RankGrowth.pdf pp.13–14 (page13 screenshot and text inspected), explicitly uses the tail estimate beyond (log H)/3. The separable sextic F has irreducible factors of degree <=6, discriminant of D=2^6*3^18*23², and F(0,1)=-1 excludes a fixed square divisor. For Y<p<=(log H)/3 and Y>=23, Hensel gives at most six root classes mod p²; p|F forces v unit. Counting u for each v gives O(H²/p²+H), hence O(H²/Y+H log H) after summing. Greaves controls the larger primes by o(H²). Therefore the upper density of primitive pairs with some p>Y and p²|F tends to zero as Y grows, also on every fixed positive-density restricted population. The absolute difference between the true and truncated sign is at most twice its indicator. Taking H then Y to infinity proves:

    For every fixed positive-area real sector and every positive-measure
    finite odd-adic congruence restriction, with no dyadic restriction,
    the relative height density of W(Z_t)=+1 is exactly 1/2;
    the density of W(Z_t)=-1 is exactly 1/2.

The unrestricted case is a fortiori exact 50/50 ABSOLUTE root-number density for the specific k=0 rank-bearing modified family, not merely opposite relative signs of a pair. It is stronger than averaging sign(d0) over both real arcs: it holds separately in arbitrarily small real intervals. The cancellation occurs at 2 and uses Hilbert reciprocity, not a random-prime assumption or a conjectural independence of moving prime factors. It is possible to prescribe any finite odd-adic conditions compatible with primitivity; there is no need for those restrictions themselves to be reflection invariant. No claim of balance if one fixes the dyadic sign.

## 3. Rank implication and exact thin-set boundary

The displayed rational point is nontorsion over Q(t), since at t=3/4 section45's integral model has x(3P) denominator 2583982741436788903201>1; exact replay below confirms this. The specialization theorem implies nontorsion for all but finitely many rational t (bounded height of exceptional torsion specializations). The j-invariant is nonconstant, equal to j(E_t), so infinitely many distinct isomorphism classes occur in the positive half. By the 2-infinity parity theorem over Q the positive-sign rank-bearing specializations have rank>=2 or infinite 2-primary Sha; rank>=2 if that Sha is finite. No BSD claim.

On nP the absolute formula agrees with section45 because b is square. But the square-divisor tail on the thin sequence F_n is still open, and the dyadic projective reflection is not an available globally measure-preserving transformation of that orbit together with all odd-adic index conditions. Thus the new exact density DOES NOT solve the earlier absolute zero-twist infinitude on nP, nor does it imply Problem H for E. Even an absolute sign of Z does not determine W(E) because their relative product has the original odd-valuation multiplicative signs. It identifies a specific balancing mechanism and a specific tail estimate that would have to be transported to the orbit, rather than suggesting that the full-circle density itself transfers.

The preceding full-circle nodal transfer note should explicitly name primes dividing a and the finite excluded parameters, as the review at issuecomment-7772902048 requests. For the nodal (k=12) construction the only excluded circle points are t=+/-1; t=0 and infinity have nonzero d. At p>=5 dividing a, both B and b are units and the original discriminant is a unit (4A³+27B² is a unit), so these are good primes, already included in the good-reduction twist formula. The k=0 construction in this note also excludes 0 and infinity.

## 4. Reproducible checks

Executed Python 3 + SymPy script (code/verify/pr93_zero_twist_balance.py). Exact rational tests on 5036 primitive parameters of height <=64, 212 even and 10900 odd discriminant-prime incidences, 8156 hypotenuse-prime incidences. Symbolic identities and nontorsion seed passed. Raw stdout in notes/data/pr93_zero_twist_balance_output.txt. These are observed algebraic checks, not independent wild or global root-number engine evaluations. Full CI and human review pending.
