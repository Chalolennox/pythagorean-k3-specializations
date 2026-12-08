# Power separation of primary-aligned relations via two p-adic elliptic logarithms (2026-12-07)

AI-authored proof given, independent mathematical review pending. Continues TORUS_PRIMARY_ALIGNED_SHORT_RELATIONS_2026-12-07. No new prime scan or factorization. No generic simultaneous exceptional-prime estimate, G/G1/G2 proof, full K variation or Problem H conclusion.

## 1. Published input and verification of hypotheses

N. Hirata-Kohno and R. Takada, Linear forms in two elliptic logarithms in the p-adic case, Kyushu J. Math. 64 (2010), 239–260, DOI 10.2206/kyushujm.64.239, Theorem 2.1 and Corollary 2.1, printed p.243 (PDF page index 4, inspected image), https://www.jstage.jst.go.jp/article/kyushujm/64/2/64_2_239/_pdf. Assumption 2.1 on printed p.242 specifies two logarithms in the small Lutz-Weil disk with algebraic exponential images over a fixed number field and a coefficient beta in that field. Corollary 2.1 bounds -log|beta*u1-u2|_p by C*max(1,h(beta)), provided the form is nonzero; all other quantities in C depend on the fixed curve, points, local place and field degree. This linear dependence on the logarithmic height of beta is the important feature. The theorem is quoted, not reproved.

Let ell=599, A_* be the fixed algebraic sextic target in J(Q_ell) in the n=9 mod306 residue disk, and alpha in Z_ell be the certified index with alpha=574 mod599. The formal log identity log_J([306]A_*)=alpha log_J([306]P) was established in the previous note from continuity along the p-adic lift. The two algebraic points P,A_* are independent (prior conjugation and nontorsion certificates). Use the integral short Weierstrass change X=9z-6,Y=27v, yielding Y²=X³+54X+540. The logarithms in this model differ by the same ell-adic unit scale factor 1/3 from the original differential normalization. Both [306]P and [306]A_* lie in the formal group, with logarithms u1,u2 of valuation one (the latter because alpha is a unit). Thus |u_i|_ell=ell^-1<ell^(-1/(ell-1)), inside the disk required by the theorem. They are logarithms of fixed algebraic points in the fixed target number field (or a fixed finite extension), at the place corresponding to the Hensel root. The exponential map is injective on this disk. In particular u2/u1=alpha and no nonzero integer combination of u1,u2 vanishes, by independence and the formal group isomorphism.

For a,b nonzero use beta=-a/b and the corollary. The rational height h(beta) <= log B, B=max(2,|a|,|b|); multiplication by b changes the valuation by v_ell(b)<=log B/log ell. Since u1 has fixed valuation one, there is a fixed finite C>0 with
 v_ell(a+b alpha) <= C log B
for every nonzero (a,b) in Z². If a=0 or b=0 the same bound is immediate from alpha being a unit. Constants are independent of a,b,h and q, but the published numerical bound is very large; no numerical value of C or exponent asserted.

For q=ell^h let Gamma_q={(a,b):a+b alpha=0 mod q} as before. Every nonzero vector then has max(|a|,|b|) >= c q^delta for some fixed delta>0 (one may take delta=min(1/2,1/(C log ell)), adjusting c). Hence its shortest Euclidean length lambda(q)>>q^delta. This improves the previous elementary lambda(q)^2>>log q to a genuine power bound. Minkowski also gives lambda(q)<<sqrt q, so no exponent greater than 1/2 is asserted.

## 2. Improved aligned short-relation sector

The preceding planar count M_q(Z) << sqrt(Z)/lambda(q)+Z/q, for nonzero vectors of squared norm <=Z, now yields
 M_q(Z) << sqrt(Z) q^(-delta) + Z/q.
The log p mass of aligned exceptional prime-hit pairs admitting a nonzero relation of squared length <=Z is consequently
 << Z^(3/2) q^(-delta) + Z²/q.
Here the prior proof via heights of fixed marked-point combinations applies unchanged, and independence ensures every such combination is nonzero; depth two merely contributes a constant local factor. The same bound holds for first-depth hits if desired.

In a dyadic order band qD<=r_p<2qD with ell^(h+1)|r_p, only masks with active u=alpha mod q can interfere with the certified flip set or its translate. Each such class has Haar measure 1/r_p, and p>>r_p by Hasse. Thus q times the union measure for the short-relation population with squared shortest length <=Z is bounded by
 O((Z^(3/2) q^(-delta)+Z²/q)/(D log(2qD))).
Take
 Z_new(q,D)=min(D^(2/3) q^(2delta/3), sqrt(qD))/max(1,log(2D)).
The bound sums over dyadic D>=1 to O(1/log q), since each term is bounded by
 O((L(D)^(-3/2)+L(D)^(-2))/log(2qD)), L(D)=max(1,log(2D)).
Translation invariance adds at most a factor two for the other endpoint. The probability of compensation on the flip set by any of these depth-dependent short-relation masks is therefore O(1/(q log q)), versus the 599 rare reversal measure c/q. The former threshold was min(D^(2/3)(log q)^(1/3),sqrt(qD))/L(D). The first branch now gains a power of q (subject to the unchanged second cap). This is an unconditional asymptotic improvement, not a numerically effective exclusion at moderate depths; the implied constants may be huge. It does not cover generic well-rounded lattices with squared shortest length comparable to r_p=qD. No transfer of this depth-dependent sector to full integer-index product is inferred.

## 3. Additional exact valuation consequence on integer indices

On the certified 599 hit disk n=9 mod306, the lifting law is
 v_599(F_n)=1+v_599(n-alpha),
because 306 is a 599-unit and the primitive sextic denominator is a unit on this disk. Apply the two-log estimate with (a,b)=(n,-1) to get v_599(F_n)<=1+C log(max(2,|n|)). The reflected disk n=-9 mod306 has the identical bound by n -> -n. The independently AI-reviewed complete local law at 599 states there are no other hit disks, so the logarithmic bound holds for all nonzero orbit indices (valuation zero outside these disks). This rules out superlogarithmic exact valuation at this one fixed prime; it does not obstruct prescribing arbitrarily large valuations at exponentially large indices. In particular v_599(F_n)>=e implies |n| >= c' exp(e/C) after adjusting constants. No numerical effective onset is given.

## 4. Remaining limitation

The published input is a fixed-place estimate, NOT a uniform estimate for the moving prime p in the simultaneous Wieferich condition. Applying it at those varying places would require tracking the point multipliers and constants, and no such uniform useful bound is established. The generic large-target well-rounded sector, deterministic layer decay in full, very large high-order rare divisors, and distinct constant-radicand product remain open. No main or PR83 change.
