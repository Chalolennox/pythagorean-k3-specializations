# Fixed primary depth and dyadic large-factor GRH sieve (2026-12-07)

AI-authored proof given, relying on archived local and height inputs; independent human review pending. Continues PROBLEM_H_DECOUPLED_PRIMARY_AUXILIARY_POWER_SIEVE. GRH statements explicitly conditional. No new numerical execution, no H or H_pi proof.

## 1. Positive-density hybrid reversal pairs with a fixed primary depth

In the preceding construction, fix a sufficiently large power q=599^h once and for all instead of letting q grow with N. Keep C>=4 fixed, T=floor(c log N), g=log log N, Y=N log N/(q g), U=sqrt(Y), X=ceil(N/q)+1. Keep the ordinary/baseline product over r_p|M_0 where
 M_0=q * product_(ell prime<=T,ell!=599) ell^floor(C log T/log ell)
and rare product over p<=Y or r_p<=U. Thus the new hybrid is different from those with a growing q, and omits more deep-primary ordinary factors. The aim is a stronger pair count, not monotonicity of the retained sets.

Use exactly the previous proof: the modulus M contains M_0, 306,10,599^(h+2), and r_p*p^E_p for small good p<=T except 599,23 with v_599(r_p)<=h, E_p=max(1,ceil(4 log T/log p)). For large N, log M=O_C(T)+O(log q), all prime factors of M<=T, and the 599-part exactly 599^(h+2). The CRT shift L<M divisible by M/599^(h+2) and congruent to q mod599^(h+2) freezes M_0 and the small-prime congruences. Choose c small enough that M<=sqrt N eventually. The seed n=9 mod306, n=1 mod10, v_599(n-alpha)=h+1 has residue density s=(1-1/599)/(1530*599*q). The small-prime ambiguity removal costs O(pi(T)/T^4)=o(1/q). The same finite Bonferroni sieve for T<p<=T³, at most 24 forbidden classes per p, yields a fixed survival fraction rho>0 independent of q,N and the seed residue, because sum 24/p on that band is bounded by an absolute constant. Thus before the remaining global deletions there are at least c_0 N/q disjoint pairs, with c_0>0 absolute (depending on the fixed local certificate and the sieve bound), for each fixed q and all sufficiently large N. No effective numerical value of c_0 is claimed.

The unfrozen small-prime rare interference, p<=T and 599*q|r_p, has incidence at most C_0 N/(q log q)+O(pi(T)) by the archived primary-tail estimate with uniform constant C_0. Choose q once sufficiently large that C_0/log q<c_0/4 (enlarge the constant for the two endpoints if needed). This is legitimate because c_0 is independent of q. The other included rare interference is o(N/q): p>T³ up to Y gives O(N/(T log T)+pi(Y)); p>Y with r_p<=U gives O(N/(T log T)+U²/log Y), by the same global rare incidence and rank-two accessibility bounds. Both are o(N/q) as N tends to infinity for the fixed q, since pi(Y),U²/log Y=O(N/(qg)). Therefore there is a fixed c_*>0 such that for all sufficiently large N the hybrid has m_N>=c_*N disjoint reversal pairs. Each sign occurs on at least c_*N indices. This is unconditional relative to archived inputs. It is not a full-root positive-density theorem and does not prove H_pi. The fixed primary depth may need to be extremely large, and the effective onset is not estimated.

The primary-adjusted transition inequality holds with X asymp N (constant 1/q):
 P_W(N)>=m_N-2X S_N-60 B_N-o(X),
where the terms are redefined using this hybrid and Y,U. In particular failure of H_pi, or even failure of positive upper density of positive full root numbers, forces adverse tail reversal on all but o(m_N) pairs. The fixed-depth construction permits arbitrary rare factors from any additional p>Y population with total log p=o(N log N), by the same incidence argument (number o(N)); it does not permit arbitrary additional ordinary factors. The general rare cutoff is Y asymp N log N/log log N with fixed q.

## 2. GRH removal of dyadic auxiliary-prime bands

Use the uniform torsion-only prime-power upper bound from the preceding note, in the prime case ell:
 C_ell(Z)=#{p<=Z:p good,p!=ell,ell|r_p} << Li(Z)/ell + ell sqrt(Z) log(2ell Z).
For the analytic input rechecked Grenie-Molteni, arXiv:1312.4463v4, Corollary 1.4, printed p.3 (PDF index 2 inspected): under GRH the prime ideal counting error is O(sqrt Z (log disc K + [K:Q]log Z)), uniformly in K. The prior bounded orbit count by Serre adelic openness and the degree/discriminant estimate for primitive torsion point fields give the above bound by dividing by ell-1. No extra assumption of maximal image. The single excluded rational prime p=ell for each ell in the band adds at most O(L/log L) primes, harmless below (indeed p does not divide #J(F_p) for good p>=5 by rational 2-torsion and Hasse).

For an auxiliary-prime dyadic band L<ell<=2L, L>=3, sum over ell. Chebyshev gives sum 1/ell=O(1/log L), sum ell=O(L²/log L). Hence
 #{p<=Z:exists prime ell in (L,2L] dividing r_p}
 << Li(Z)/log L + L² sqrt Z log(2LZ)/log L + L/log L.
This is a uniform upper bound for all p, not only accessible or transition primes. For fixed 0<delta_0<=delta_1<1/4 and N^delta_0<=L<=N^delta_1, set Z=N(log N)^A with fixed 1<A<2. Then the bound is
 O(N (log N)^(A-2) + N^(1/2+2delta_1) (log N)^(A/2))=o(N)
uniformly in L. The strict upper exponent delta_1<1/4 is essential for the summed GRH error. The term L/log L is absorbed.

For high adjusted ordinary d_p>X each prime serves at most 48 pairs; far rare factors at most twelve pairs. Thus these transition populations from the band up to p<=Z are o(N) pair incidences, at the fixed-q pair scale. More generally for ordinary factors d_p>=X/(log N)^gamma with 0<=gamma<2-A the per-prime incidence is O((log N)^gamma), and the same count is o(N) after multiplication. This is a conditional saving even when ell is a positive power of N, not only polylogarithmic in N. It applies to a union of K(N) such dyadic bands if K(N)=o((log N)^(2-A-gamma)); sum the main term and note the uniform power margin in the error. The dyadic bands may depend on N and overlap. No claim that the actual residual orders concentrate in such a family.

## 3. Exact limitation of summing the auxiliary sieve

To cover an entire fixed exponent interval [N^delta_0,N^delta_1] with delta_0<delta_1 takes Theta(log N) dyadic bands; also the sum of reciprocals of auxiliary primes in the interval tends to log(delta_1/delta_0)>0, by Mertens' prime harmonic estimate. Thus the main term in the torsion-only union bound does not give an o(N) bound at Z=N(log N)^A with A>1. The calculation shows precisely why unrestricted large-order-prime factors cannot simply be removed by applying GRH separately at each auxiliary level. It is not a lower bound on the true count of transition primes. A new restriction linking the actual target discrete-log residue to the large auxiliary factor, or cancellation of joint transition parity, is required. The GRH estimate here does not control primes beyond Z, the whole range of auxiliary factors, or small adjusted order mass. The earlier growing-depth aligned sieve remains valid with its original cutoffs; the fixed-q version does not automatically retain its growing-q gain.

The meaningful gain is positive-density hybrid reversals and a bandwise polynomial auxiliary-level sieve. No contradiction to failure of H_pi or positive upper density is established. No main, PR83 or canonical paper change.
