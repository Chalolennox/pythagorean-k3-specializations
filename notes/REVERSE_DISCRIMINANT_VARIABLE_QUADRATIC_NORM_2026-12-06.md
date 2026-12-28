# Reverse discriminant construction: an intrinsic variable quadratic norm (2026-12-06)

AI-authored elementary symbolic deduction, independent mathematical review pending. Owner requests finding a norm identity directly, independently of H or its negation. Comparison with Desjardins–Naskrecki constant-sign sextic controls; no root-number distribution assertion. Reviewed CONSTANT_ROOT_NUMBER_COMPARISON_FAMILIES, ROOT_PARITY_ADDITION_NORM_SEPARATION, ELLIPTIC_INVARIANT_SQUARECLASS_NO_GO and FOUR_STATE_ALGEBRAIC_ELIGIBILITY_BRIDGE_TEST. No literature priority claim.

## 1. Exact constructive identity

Let J: v^2=z(z^2-2z+2), t=1-z, D=t^6-30t^4-24t^2-1. Direct expansion gives D=(t^2-1)^3-27t^2(1+t^2). Since t^2-1=z(z-2), on J
  -3 z D(t)=(9 t v)^2 - 3(z-2) [z^2(z-2)]^2.
This is a norm from the quadratic algebra with radicand a=3(z-2), over the function field and at regular rational specializations. If a is square interpret as split quadratic algebra; a=0 is excluded. The original orbit has z_n=r_n^2 by 2-isogeny descent, and does not hit z=0 or 2 (the latter is x(P+T), and T is not in the cyclic subgroup). Dividing by r_n^2 gives an exact rational norm representation of -3 D(t_n), with coordinates 9 t_n v_n/r_n and r_n^3(z_n-2), where v_n here means the ordinate (not primitive denominator). For t=u/b primitive, multiplying these coordinates by b^3 also gives the homogeneous norm identity for -3 F_n. No factorization or cutoff.

At any good p>=5, p!=23 dividing F_n, the denominator of t is a unit and t, t^2-1, 1+t^2 and z are nonzero modulo p (D(0)=-1,D(±1)=-54,D(±i)=-8). The displayed norm has second coordinate z^2(z-2) a unit and implies 3(z-2) is a square mod p regardless of the valuation of F_n. Because z_n is a square, also 3(t_n^2-1) is a square. Hence at every such hit
  chi_p(2t_n(1-t_n^2)) = chi_p(-6t_n).
This simplifies the eligibility character. It does NOT determine the number of eligible primes or its parity. The same local argument works at 23 (provided the hit is defined, all displayed factors units there); exclusion in the good-prime statement is conservative. The original sextic norm witnesses are nonzero modulo p, stronger than mere global norm membership which only forces inert valuations to be even.

## 2. Identify the variable norm field at the bad divisor

Put K=Q(theta) with D(theta)=0, delta=(1-theta)(1+theta^2), L=K(sqrt(delta)), the degree-12 closed point above the sextic on J. At the root, 3(theta^2-1)/(1+theta^2) = [9 theta/(theta^2-1)]^2, from D(theta)=0. Thus
  3((1-theta)-2)/delta = [9 theta/((1-theta)(theta^2-1))]^2.
So the new norm radicand specializes to the same squareclass as delta in K. It is the target-point splitting field, not the eligibility field K(sqrt(gamma)), gamma=2theta(1-theta^2). The archived p=47, theta=38 witness (delta square, gamma nonsquare) distinguishes them, and p=2851 at n=5 realizes the distinction on the actual orbit. This explains exactly why the new identity guarantees target accessibility but not a uniform local root sign.

## 3. Constant quadratic field obstruction

There is no nontrivial rational quadratic subfield in L. Proof: put k=Q(s), s=theta^2, [k:Q]=3 and Norm_(k/Q)(s)=1 by g(s)=s^3-30s^2-24s-1. If K contained Q(sqrt(d)), d rational nonsquare, then K=k(sqrt(d))=k(sqrt(s)), so s/d would be square in k. Its norm 1/d^3 would be a rational square, forcing d square, contradiction. If L contained Q(sqrt(d)), then d nonsquare in K and L=K(sqrt(d)); hence delta/d square in K. But at the two real embeddings theta=+rho,-rho (rho>1), delta is respectively negative and positive. No rational d can make delta/d positive at both. Contradiction. Irreducibility of D and g and the two real roots are canonical inputs (also follow from rational-root and norm arguments / known sextic irreducibility).

Thus for any rational nonsquare d, the prime divisor B_D of J remains integral/inert after constant extension Q(sqrt(d)). Its order in D(t) is one, so D(t) cannot be a norm from Q(sqrt(d))(J) to Q(J), even after multiplication by a nonzero rational scalar or a rational function having even valuation at B_D. At an inert unramified place norms have even valuation. This excludes a generic fixed quadratic-field rational-function norm identity on the original J analogous to the published norm representation; it does not exclude identities on further covers, varying fields or specializations with no rational-function witnesses. No inference that infinitely many orbit specializations fail membership for every fixed d.

## 4. Verification and scope

Executed SymPy expansion of identity modulo y^2-z(z^2-2z+2) (zero remainder); exact Python Fraction elliptic addition at n=1..12 verifies the identity and rational square z_n by integer square roots. No new Magma run, factorization, or root-number prediction. The backward construction gives a real norm identity but its local character is already forced by the target field; this is not yet a norm identity neutralizing the actual split-prime factor -chi(gamma). A useful next objective is to isolate the genuinely independent character of -6t at the remaining target field, possibly via additional arithmetic rather than a constant quadratic norm. Main and PR83 unchanged.
