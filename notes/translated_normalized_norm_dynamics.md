# Normalized mutual-norm dynamics: boundary ejection and absence of a point attractor

2026-12-18. Continues translated_sextic_octic_mutual_norm_bridge.md and translated_middle_norm_slip_density.md. AI-derived, independent review pending. Restricted to translated m=864k+3; analyzes the relative norm dynamics, not absolute sign infinitude.

## 1. Normalized mutual norms as scalar observation of an irrational rotation

Write a=-UH, b=-UCF, L=UK, so a+b=L². For L nonzero set
    x=a/L²=H/(H+CF)=N(t)/[729(t²-1)(1+t²)(8t²+t-8)^2],
    y=b/L²=1-x.
Call the rational function in the middle expression phi(t). No rational t in the middle progression is a root of 8t²+t-8 (discriminant257 nonsquare), or t=+/-1; the t=infinity case is not visited here. Thus the normalized state exists at all sampled indices. Its graph is a line x+y=1, not a compact segment on all arcs (x can be negative or exceed 1). On the real elliptic group, the underlying update is irrational rotation through delta={864 theta}, not a one-dimensional iteration of a globally single-valued map in x: both real sheets produce the same present t/phi value but may have different next values. The invariant measure of the normalized observation is the pushforward of the real Haar measure by (phi,1-phi), with the finitely many poles removed (Haar measure zero). Equidistribution implies convergence of averages of bounded continuous test functions of the observation (the pullback is bounded and continuous away from the poles, hence Riemann integrable on the circle). It does not imply pointwise convergence of the normalized state.

At t=beta (the simple positive zero of N), phi has a simple zero; the denominator is nonzero there since the positive zero of 8t²+t-8 is <.95, whereas beta>.958. Both sheets repeatedly approach this t by equidistribution. Therefore the point (0,1) is a limit point, not automatically an attractor. Numerical evaluation phi'(beta)=-.0604881251899158..., and if the test is restricted to a sufficiently small neighborhood containing no other zero or pole, the conditional density in the entire middle progression of |phi(t)|<epsilon there is asymptotic to
    2 epsilon / (M sqrt((1-beta)(1+beta²)) |phi'(beta)|)
    =29.07818725916... * epsilon.
The leading coefficient is from ordinary high-precision quadrature, not an interval enclosure. This is a recurrent near-neutral state density, not convergence of actual unnormalized norms or prime supports.

## 2. Exact ejection to the opposite normalized corner after one step (in either direction)

The earlier rational certificate bounds .4673<delta<.4675 and 4<M<4.1, with u(z)=M^-1 integral_0^sqrt(z) 2/sqrt(s^4-2s²+2) ds. The two sheet angles (origin T) are +/-u(z)/2 modulo 1. If 0<z<.0441, then f(s)<=2, sqrt(z)<.21 and M>4 give |angle|<.0525 in the representative nearest zero. This region contains beta's z-coordinate z0=1-beta and open intervals on both sides.

After either a +864 or -864 step the circular distance of the angle from 0 is strictly greater than .4148 (and at most 1/2), so u(z_new)>.8296. Using the tail substitution s=1/w,
    1-u(8)=M^-1 integral_0^(1/sqrt(8)) 2/sqrt(1-2w²+2w^4) dw
            >= 2/(M sqrt(8)) > 2/(4.1*2.83) > .1704.
Thus u(8)<.8296, so z_new>8 and t_new<-7.

For t<=-7, 0<D(t)<t^6, 0<C(t)<9t², 8t²+t-8>7t², and t^4-1>.99t^4. Hence
    0 < 1-phi(t) = C(t)D(t)/[729(t^4-1)(8t²+t-8)^2]
        < 9/(729*.99*49) < .0003.
Combining these exact elementary inequalities with the previously certified shift and integral bounds proves:
    If 0<z(Q_m)<.0441, then .9997<x_(m+864)<1 and .9997<x_(m-864)<1
whenever those indices are defined. This includes arbitrarily close approaches to the normalized boundary state (0,1). It is a uniform near-corner ejection, not a stochastic transition.

For illustration, numerical inversion of the real period integral at the two beta-sheet limit points after the +864 step gives
    z_new ~5700.8701204336, x_new~.99980709423708
    z_new ~13.75147994288, x_new~.99984013431082.
Both are within the exact enclosure. No numerical estimate is needed for the inequality.

## 3. No convergence to either corner or to their union

The actual underlying trajectory is recurrent and dense on the real circle under 864P. It has infinitely many near-beta visits with x arbitrarily close to 0, followed and preceded by the exact excursions above. Hence no convergence to either corner. There are also recurrent states bounded away from both corners: let t_B=(-1+sqrt(257))/16, the positive pole root of B0(t)=8t²+t-8 (t_B<.95). On (t_B,beta), N<0, t²-1<0, and phi is positive continuous, tending to +infinity as t approaches t_B from above (N has no zero there by the two-real-root certificate), and to 0 as t approaches beta. Thus some t in this interval has phi=1/2 by the intermediate value theorem. An open neighborhood of it is visited with positive density, giving x in (say) (.4,.6) infinitely often. This proves the normalized orbit also does not converge to any two-corner attractor.

On the smaller region around beta with U>0 the exact relative law is R=-sigma(H)=sign(H); under eventual W=-1 the companion V=sigma(H) there. This hypothetical absolute sign choice does not feed back into the recurrence of normalized norms: the recurrence and near-corner ejection are independent of W. The normalized dynamics rules out an attracting fixed compensation state in this sense, but does not rule out exact sign synchronization with the unknown inherited parity. All parity is separate from normalized size: a tiny x may still carry many odd inert prime factors, as demonstrated by the prior balanced-boundary theorem.

Verification: exact inequalities use shift certificate in translated_middle_norm_slip_density.md; phi checked algebraically in the mutual norm bridge. The numerical derivative and two sheet images were evaluated with mpmath (40+ decimal working precision). No new large factorization or independent CAS/human review.

## 4. No point-attractor under ANY positive-upper-density orbit sampling

Let x_k=phi(t_(864k+3)) as above and let S be any subset of nonnegative k, even chosen using full arithmetic data. If x_k converges to a fixed finite c as k->infinity in S, for each epsilon>0 all but finitely many k in S lie in |x_k-c|<epsilon. The nonconstant rational function phi has finite level sets on J(R) (and finitely many poles), so the Haar pushforward is atomless. The set |x-c|<epsilon has boundary contained in finite level sets/poles, hence its full-progression density is exactly its Haar measure. Thus
    upper_density(S) <= mu{|phi-c|<epsilon} -> mu{phi=c}=0.
Therefore every subsequence converging to a fixed finite normalized state (c,1-c) has upper density ZERO relative to the progression. The same proof at +/- infinity uses shrinking pole neighborhoods. Convergence to a finite set of states also forces zero upper density by the same finite-union argument. This includes arbitrary adaptive sampling, not only periodic sampling or first returns to a fixed region. In particular the previous no-corner-attractor claim remains valid even if one samples only the recurrent small real region, or fixes finite-prime residue conditions, so long as the resulting sample has positive upper density. Conversely density-zero subsequences approaching a chosen realizable normalized state do exist by real minimality; choose progressively smaller neighborhoods with increasing return indices. This distinction is essential: no restriction on absolute sign parity follows from absence of a point attractor, and no claim is made against more general recurrent invariant sets or statistical attractors. For the specific beta boundary the local band density is asymptotically 29.078187... epsilon as in section1, furnishing the quantitative scarcity of any sample approaching (0,1) through that boundary. No additional numerical computation needed.
