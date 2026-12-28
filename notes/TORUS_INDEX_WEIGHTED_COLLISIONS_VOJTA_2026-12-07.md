# Index-weighted first-block criteria and conditional radical-deficit improvement (2026-12-07)

AI-authored proof given, independent mathematical review pending. Continues TORUS_FIRST_BLOCK_LOG_QUOTIENT_2026-12-07 and TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL_2026-12-07. Original nP branch. No new prime scan, no proof of the proposed collision hypotheses, no proof of full K or root-number variation.

## 1. Collision indices and diagonal truncation

Exclude 2,3,23 as in the preceding quotient note. For each accessible negative-character target at p with integral alpha_p, the CRT class n=h mod r_p, n=alpha_p mod p has a unique least nonnegative representative. Retain only first-block representatives 1<=n_(p,A)<p. This includes potential as well as actual rare negative contributions, because only the first extra valuation digit is tested. Each pair has p²|F_n (indeed depth>=s_p+1), so the canonical height bound log |F_n|<<n² ensures p<=exp(C n²). There are at most 12 target pairs per rational prime. For fixed n the number of pairs is finite. If desired one can restrict all counts to actual negative rare signs, which only weakens sufficient conditions, but the first-block test is easier to evaluate. No claim of statistical independence of quotient and finite discrete log.

Let c(n) count these pairs with reconstructed index n and p>n, A(N)=sum_(n<=N)c(n), and L(N)=sum_(n<=N)c(n)/n. The previous FB, B(X)=o(sqrt(log X)), implies A(N)<=12 B(exp(C N²))=o(N), hence L(N)=o(log N) by partial summation. This implication is unconditional; no reverse implication on the actual sequence is asserted.

Define the diagonal rare product R_diag(n)=product_(p<=n) R_p(n), including the separately handled fixed prime 23 when n>=23. For each fixed Y the indices n<=N where R_diag differs from the fixed prime cutoff Y, apart from finitely many n<Y, are bounded by the union of rare negative hits with Y<p<=N. The earlier uniform bound for their normalized count is O(Y^(-1/3)/log Y+1/log N), at regular AND exceptional primes. The finite-product distribution equals its Haar distribution in the limit by congruence approximation. Thus R_diag has both positive limiting natural sign frequencies d_+,d_->0, equal to those of the previously constructed Haar rare product. Consequently it also has these logarithmic densities by partial summation.

The full rare product R(n) differs from R_diag(n) only if c(n)>0, since any omitted negative correction at p>n gives a first-block collision. Therefore
 (1/log N) sum_(n<=N:R(n)!=R_diag(n)) 1/n <= L(N)/log N.
The sufficient condition (FB-log): L(N)=o(log N) implies both signs of full R have logarithmic densities d_+,d_->0, hence neither is eventually absent. FB-log is weaker than FB in the implication sense (no claim that they differ for the actual orbit). Logarithmic density is not natural density. A further weaker sufficient criterion for infinite occurrence of both signs, without claiming limiting densities, is liminf L(N)/log N < min(d_+,d_-), by applying the same inequality on a subsequence. For natural-density transfer a different sufficient condition is sum_(p,A first-block) 1/n_(p,A)<infinity: then #{n<=N:c(n)>0}/N ->0 by splitting off finitely many terms and using 1/N<=1/n for the rest. This convergence is implied by the earlier stronger prime-weighted condition sum_(p with first-block collision) 1/sqrt(log p)<infinity, since n_(p,A)>>sqrt(log p) and at most 12 pairs occur per prime. Neither weighted-convergence condition is claimed to follow from FB; the FB-log implication above is separate.

One can also sum only over collisions with p>N in each fixed N-window, or retain parity rather than the nonnegative majorant, but these would need new estimates. No bound on L(N) beyond the stated implications is obtained.

## 2. The exact reduced divisor and truncated counting function

Use H(t)=t^6-30t^4-24t²-1 and the map t=1-x:J->P¹ of degree two. Let Z be its pullback of the six zeros of H. These are distinct and avoid the branch values 1,+i,-i,infinity of t (H(1)=-54,H(±i)=-8). Thus Z is a reduced Q-divisor of degree 12 and linearly equivalent to 12(O), with O the origin. More precisely O_J(Z) is t^*O_P1(6). The corresponding height is
 h_Z(nP)=6 h(t_n)+O(1),
where h(t_n)=log max(|u_n|,|v_n|) for the primitive fraction t_n=u_n/v_n. The canonical line bundle of J is trivial. Choose ample line bundle t^*O_P1(1) with height h(t_n)+O(1). Outside a fixed finite set S including infinity,2,3,23, reduction meets Z iff p|F_n, where F_n=v_n^6 H(t_n); if p|v_n, the leading monic term u_n^6 is a unit. Hence
 N_S^(1)(Z,nP)=sum_(p notin S:p|F_n) log p
             =log rad(|F_n|)+O(1).
The O(1) is uniform because the omitted primes are fixed and counted only once. Also log |F_n|<=6 h(t_n)+log56 from the homogeneous sextic coefficient sum. Canonical height comparison gives h(t_n)=2 n² hat h(P)+O(1).

## 3. Conditional radical-deficit theorem

Assume only the rational-point, reduced-divisor instance on (J,Z) of Vojta's truncated conjecture, as formulated in Paul Vojta, A more general abc conjecture, IMRN 1998, Conjecture 2.3, arXiv:math/9806171, p.6 (PDF index 5 image checked), https://arxiv.org/pdf/math/9806171. For any epsilon>0 this gives N_S^(1)(Z,Q)>=h_(K_J+Z)(Q)-epsilon h_(t^*O(1))(Q)-O_epsilon(1) outside a proper closed subset. The discriminant term vanishes for rational Q. On a curve the exceptional set is finite; since P is nontorsion its effect on the positive orbit can be absorbed into the constant. With the height and counting identities above, the precise specialized inequality is
 log rad(|F_n|)>=(6-epsilon) h(t_n)-O_epsilon(1).
No conjecture about independence, accessibility or quotient distribution is used to derive this conditional inequality.

Define Delta_n=log|F_n|-log rad(|F_n|)=sum_(p|F_n)(v_p(F_n)-1)log p >=0. Then Delta_n<=epsilon h(t_n)+O_epsilon(1), so, under the stated Vojta instance, Delta_n=o(n²). For any p²|F_n we have log p<=Delta_n. In particular if M(N)=max({0} union {log p: p²|F_n,1<=n<=N}), then M(N)=o(N²) by the uniform epsilon bound and the finitely many small n. Thus all first-block collisions with reconstructed index <=N satisfy p<=exp(M(N)), which replaces the elementary exp(C N²) height ceiling with exp(o(N²)). This statement controls logarithmic repeated-prime mass, not the number of repeated primes or their parity. It does not by itself exclude all p>N.

Assume in addition the endpoint count B(X)=O(sqrt(log X)) for the first-block primes. Then A(N)<=12 B(exp(M(N)))=o(N), with the bounded M case understood separately. Thus the entire large-prime rare tail has density zero and the full rare product has both positive limiting natural sign frequencies. Compared with the unconditional sufficient implication from B=o(sqrt(log X)), the little-o in the collision bound can be weakened to big-O under the explicit Vojta instance. This is a conditional theorem, NOT a derivation of either assumption from the other. There is no proof of Vojta's conjecture or B(X)=O(sqrt(log X)) here.

## 4. Scope

These improvements concern the rare factor R only, not the separate deterministic exceptional masks or the distinct constant-radicand root-number component. In particular they do not decide eventual K neutrality or Problem H. They replace a global prime count by an index-weighted sufficient criterion, and give a geometric reason for a conditionally smaller prime-height ceiling. No new arithmetic execution; all finite results referenced in the preceding notes retain their documented review status. Main and PR83 unchanged.
