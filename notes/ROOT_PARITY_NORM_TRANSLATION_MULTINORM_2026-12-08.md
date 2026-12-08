# Two-field multinorm formulation of norm-translation recurrence (2026-12-08)

AI-authored deduction, independent review pending. Original nP branch; no sign-reversal requirement. Continues ROOT_PARITY_NORM_TRANSLATION_RECURRENCE_SIEVE, ROOT_PARITY_CONSTANT_CONTROL_NORM_TRANSLATION and REVERSE_DISCRIMINANT_VARIABLE_QUADRATIC_NORM. New local-global equivalence for odd forbidden support, exact equivalence for radical support, and generic odd-degree-cover obstruction. No proof of infinitude.

## 1. Two quadratic fields

Use primitive t=u/v, F=v^6 D(t), D=t^6-30t^4-24t²-1, z=1-t=x(nP), y²=z(1+t²). On original orbit z is a rational square. For n>=2 t is nonzero, and z is neither 0 nor 2. At all p>=5 hitting F the denominator v and t,t²-1,1+t² are units, as follows by evaluating D at the excluded residues. The archived reverse norm identity -3zD=(9ty)²-3(z-2)[z²(z-2)]² gives (3(z-2)/p)=+1 and hence (3(t²-1)/p)=+1. Consequently chi_gamma=(2t(1-t²)/p)=(-6t/p). At p>=5 outside the exceptional prime 23, forbidden means (-3/p)=-1 and chi_gamma=+1, equivalently (-3/p)=(2t/p)=-1. This equivalence uses the orbit descent and is not claimed for arbitrary t. The prime 23 can be omitted throughout (it is ineligible). Let d=2t, L1=Q(sqrt(-3)), L2=Q(sqrt(d)); use the split algebra interpretation if d is square.

## 2. Exact equivalence on n divisible by 3

Define F*=|F|/23^v23(F), a positive integer coprime to 2,3,23 by the original-branch valuation law. Let R*=rad(F*) (all good prime factors, including ineligible ones). For n>=3 with 3|n, P has order 3 in J(F3), so nP reduces to O at 3. On a good integral Weierstrass model the nonzero x-coordinate has negative valuation and is a rational square z. Since t=1-z, d=-2z(1-1/z), and 1/z belongs to 3² Z_3, d is a square in Q3 by the odd-prime Hensel criterion (the unit -2 is 1 mod3). Thus the second quadratic algebra splits at 3, while L1 ramifies. In particular if d nonsquare globally its field is different from L1 (since -3 nonsquare at 3); two distinct quadratic fields are linearly disjoint.

For either input X=F* or X=R*:
- At infinity X>0, hence X is a local L1 norm.
- At 3 the split L2 algebra is norm-surjective.
- At 2,23 and every other finite p not dividing X, X is a unit, and L1 is unramified or split, so X is a local L1 norm.
- At p|X, p>=5 and p!=23, both quadratic algebras are unramified or split since d a p-unit. If at least one splits, every local X is a product of norms. If both inert, both norm groups consist of elements of even valuation (units all norms). Local product norm iff v_p(X) even. These are precisely forbidden p.

Pollio and Rapinchuk, The Multinorm Principle for Linearly Disjoint Galois Extensions, J. Number Theory 133 (2013), 802-821, Theorem in Section 1, https://arxiv.org/abs/1203.0359, proves the local-global principle for a pair with linearly disjoint Galois closures. The theorem statement and equation (M) were checked directly in the arXiv full text served at that URL in this turn. Thus X is a global product of norms iff every local product norm condition holds. For split L2 the assertion is immediate without the theorem.

Consequences for 3|n:
 (i) F*=(a²+3b²)(c²-2t e²), a,b,c,e rational, iff all forbidden primes have even valuations in F.
 (ii) R*=(a²+3b²)(c²-2t e²) iff no forbidden primes divide F, i.e. precisely the common-field norm-translation condition of the owner. This tests all distinct prime supports, including squareful F, but computing R* still requires radical support information.
 (iii) If F* squarefree, (i) is an exact test for norm translation without radical extraction. In general (i) is weaker; no claim even-valuation forbidden primes are absent or negligible. Neither equation proves infinitely many n with solutions, since the local-global theorem concerns a fixed specialization, not rational points in the total family.

Multiplying F* by 23^v23(F) could also be allowed by verifying the same local condition at 23; it is omitted for clarity. For the exact algebraic total-space equation one can use |F| and p23: the reverse norm identity also holds at 23 and it is ineligible, so if 23 hits then d is square there (since (-3/23)=-1), hence 23^v23(F) is local L2 norm; at every other unramified p it is a unit, at 3 L2 split, at infinity positive. The same local-global proof therefore applies to |F|, equivalent up to the square v^6 to |D(t)|. On the two real sign regions use equations +/-D(t)=(a²+3b²)(c²-2t e²), with +/- chosen to make the left side positive. These are algebraic norm-fibre varieties over J, not an elliptic curve intersection.

## 3. Explicit replay at 3P and local test at four factored indices

Executed Python Fraction reconstruction n=1..12 and exact integer checks at n=3,6,9,12. d has 3-adic valuations -2,-2,-4,-2 respectively; normalized unit mod3=1 at each. Reconstructed F matches signed archived factorizations. At 3P t=-40/9 and d=-80/9, L2=Q(sqrt(-5)). Exact search by integer isqrt gives
 307=8²+3*9²,
 7=2²+3*1²,
 7*7743563=6981²+5*1046².
Hence |F_3|=2377273841=(307/7)*(6981²+5*1046²). First factor is Norm_L1((8+9sqrt(-3))/(2+sqrt(-3))). Second is Norm_L2(6981+1046sqrt(-5)), or c²-2t e² with c=6981,e=3*1046/4. This is a nontrivial multinorm witness for the entire sextic at 3P, not the eligible product alone. Direct products certified by the displayed integer identities, no new primality tests. The complete archived norm-translation data give pass at 3,6,9 and fail at 12; all four factored F values squarefree, so these also give the exact multinorm solvability statuses by section 2. No explicit witnesses searched at 6 or 9.

## 4. Generic obstruction persists on odd-degree covers

Let k=Q(J), closed divisor B_D cut by D(t), whose residue field E=Q(theta,sqrt((1-theta)(1+theta²))) has degree12 by archived candidate transitivity. It is simple (D separable and the ordinate nonzero), so valuation of D is one. Both -3 and 2theta are nonsquares in E: use the actual n=2 candidate at p=4241, t=1061 mod p. Direct Python modular exponentiation verifies (-3/p)=(2t/p)=-1 and ((1-t)(1+t²)/p)=+1. The sextic root is simple (p outside discriminant); the ordinate square is nonzero, giving an embedding E into Q_p by Hensel. Thus at B_D the two quadratic extensions k(sqrt(-3)) and k(sqrt(2t)) are both unramified inert. Every product of their norms has even valuation. No generic rational-function witnesses a,b,c,e can give either +/-D(t) (or D times a function with even valuation there).

More generally, take any finite extension k'/k of odd degree, corresponding to a finite cover of J after normalization. For the divisor B_D, sum of ramification index times residue degree over all extensions is [k':k], since characteristic zero gives no defect. At least one extension has both e and f odd. Both radicands stay nonsquare in the residue field at that place, since its degree over E is odd. The two quadratic extensions of k' remain unramified inert there. Their norm products have even valuation whereas D has valuation e odd. Hence no generic multinorm section on any odd-degree cover of J, including odd-degree isogenies. Multiplication by square factors cannot fix the obstruction. This is a geometric obstruction to a particular type of uniform identity, not a finiteness theorem for rational specializations or all even-degree covers. No inference of H or of success/failure of norm recurrence.

## 5. Scope and priority

This gives a concrete two-quadratic norm variety whose rational specializations on 3|n reproduce the desired condition at squarefree sextic values; the exact radical formulation works without that assumption. Finite-level CRT avoidance and the Hasse multinorm principle do not imply rational points above infinitely many points of the elliptic orbit. Need an actual specialization theorem for that norm variety together with control of even forbidden valuations, or a stronger primitive norm construction; no such theorem established. Main and PR83 unchanged.
