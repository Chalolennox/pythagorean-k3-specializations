# Quarter-power prime Smith sector: weighted ramification and valuation exclusions

AI-derived, independent review pending. Continues 6f272e0, bc517f3, a527ce7, and frontier audit 1aaafbe. Read earlier KUMMER_JOINT_SUPPORT_VALUATION_ENDPOINT_SIEVE_2026-12-02 and endomorphism discriminant note: earlier q^3|N and q^2|p-1 exclusions were unweighted; the new combination of smoothed splitting, CM class-polynomial budget, and Brun–Titchmarsh gives summable ACTUAL positive z=1 weight for three exceptional configurations with controlled cofactor weight, including a new endomorphism-discriminant ramification exclusion. No full large-A weighted-tail theorem, no leading coefficient at z=1, no undamped transfer or Problem H result. Main and PR83 unchanged.

## 1. Scope and weight

Use the retained noncyclic sector of 6f272e0 with delta=1/100: A=s*l, B=A*t, l prime in (X^.23,X^.26), s<X^.03, t<=X^.155, p in (X,2X]. A|B are the common Smith invariant factors for P,U, g is the smaller invariant of J(F_p), A|g. Define T=sum_(e|h,e>X^(.2)) gcd(e,A)*phi(b/e)/(b/e), same eligible normalization M_X(F)=(1/2)sum F/N_p. Pointwise T<=A*tau(B)<=2*l*s*tau(s*t). For any fixed 0<=kappa<1/2, restrict the following result to the cofactor-weight condition
 s*tau(s*t) <= (log X)^kappa.
This includes every fixed s,t for kappa>0 (kappa=0 as stated requires s*tau(st)<=1; any fixed s,t also covered by allowing a fixed multiplicative constant in the bound). Constants may depend on kappa and that constant. No assertion that all retained pairs satisfy it. In particular this is NOT a discard of the large cofactor population in the previous large-A sector.

Write a_p=p+1-N_p for trace, D_p<0 for discriminant of End_Fp(J_p), b_p=[End_Fp(J_p):Z[pi_p]]. Ordinary reductions only; large l|g automatically excludes supersingular p>=5 by g<=2. Since l|g, pi-1 kills J[l] and is divisible by l in the endomorphism order. Therefore l|b_p, l²|N_p, p≡1 mod l, a_p≡2 mod l, and a_p²-4p=b_p² D_p. All are necessary even without point divisibility. No confusion of the discriminant D_p and rank-one quotient D.

## 2. Logarithmic confinement for controlled cofactor weight

Choose L=X^(1/4)/(log X)^(1/4) and U=X^(1/4)*log X. For l in (X^.23,L], count the positive T by 2*(log X)^kappa*l times full l-torsion splitting (linear splitting suffices). Using fixed nonnegative smooth majorizer and normalized regular permutation character of Q(J[l]), under Dedekind GRH obtain
 M_X(1_(l|g)) << l^-4/log X + X^-1/2 log(2l)/log X.
Proof as in KUMMER_JOINT_SUPPORT_LOGARITHMIC_BOUNDARIES for positive orbit-zeta sum: log root discriminant O(log l) for prime level by local different bound, prime powers/non-degree-one terms can be dropped, Hasse normalization comparable to 1/X. Fixed bounded eligible multiplicity. For sufficiently large l linear Galois image full by non-CM open image. Sum l*log l over primes l<=L is O(L²) by Chebyshev. Thus small-l tail
 M_X(T 1_(l<=L,cofactor bound)) << power saving + (log X)^(kappa-3/2).
For l>=U use fixed-j CM budget of bc517f3 for g>=V, M_X(1_(g>=V)) << X^1/2 V^-3 log(2+X/V²)/log X << X^1/2 V^-3. Sum over dyadic bands l in [V,2V] with V>=U, bounding weight by O(V(log X)^kappa) and incidence by g>=V. Result O((log X)^kappa X^1/2 U^-2)=O((log X)^(kappa-2)). Both summable over X=2^j for kappa<1/2. Thus on controlled-cofactor pairs, up to summable actual positive weight, l is confined to [L,U], a logarithmic (not merely power) quarter band. For l in this band log l~(1/4)log X and l³<X^(.8) for large X. No independent-target assumption.

## 3. Remove l ramified in the endomorphism discriminant

If l|D_p, then l³|a_p²-4p by l|b_p. For fixed l in [L,U], write a_p=2+l h, where integer h has O(sqrt X/l) possible values by Hasse. For each h, p is in ONE residue class modulo l³, namely p≡(2+l h)²/4 mod l³. This is a reduced residue class since l odd and a_p≡2 mod l. By Brun–Titchmarsh for interval length X and modulus l³, at most O(X/(l³ log X)) primes per h; log(X/l³) >> log X. Thus per l count << X^(3/2)/(l^4 log X). With bounded eligible multiplicity and T<=2*l*(log X)^kappa, sum weighted count divided by X:
 M_X(T 1_(L<=l<=U,l|D_p)) << (log X)^(kappa-1) X^1/2 sum_(l>=L prime) l^-3
 << X^1/2 L^-2 (log X)^(kappa-2)
 = O((log X)^(kappa-3/2)).
Use Chebyshev/partial summation prime tail O(1/(L² log L)). This is summable. In fact the same estimate applies to the larger event l³|a_p²-4p, regardless of whether caused by l|D_p or l²|b_p. Hence the retained sector has v_l(a_p²-4p)=2, v_l(b_p)=1, l not dividing D_p. In particular l is unramified in its endomorphism order and does not divide its conductor. This is a weighted actual-prime arithmetic improvement not present in prior unweighted valuation note.

## 4. Remove l³|N and l²|p-1 with weights

If l³|N_p, at fixed l the possible N_p=n in Hasse range are O(X/l³), since l³<<X. Each such n restricts p to an interval of length O(sqrt X), and p≡1 mod l from full l-torsion. Short-interval Brun–Titchmarsh gives O(sqrt X/(l log X)) primes per n because l<=U<<X^(.3). Per l count therefore O(X^(3/2)/(l^4 log X)), identical to section3. Same summable weighted bound follows. Retain v_l(N_p)=2; since full l-torsion rational, the l-primary group is exactly C_l x C_l. Both P and U have trivial projection to it by l|A (common quotient has both dimensions), so their generated subgroup is prime to l. No assertion other primes behave similarly.

If l²|p-1, ordinary Brun–Titchmarsh modulo l² yields O(X/(l² log X)) primes for each l in [L,U]. Weight l*(log X)^kappa and divide by X:
 M_X(T 1_(l²|p-1)) << (log X)^(kappa-1) sum_(L<=l<=U prime) 1/l
 << (log X)^(kappa-2) loglog X,
using log(U/L)=5/4 loglog X. Summable for kappa<1. The earlier December2 unweighted valuations were insufficient for the current T; these logarithmic margins give actual weighted exclusions. Retain v_l(p-1)=1; since v_l(N_p)=2, also v_l(a_p-2)=1.

## 5. Remaining generic event and limitations

For controlled-cofactor weight, the remaining positive tail at z=1 can be restricted with summable error to
 X^1/4/log^(1/4) X <= l <= X^1/4 log X,
 v_l(N_p)=2, v_l(p-1)=1, v_l(a_p²-4p)=2,
 l not dividing D_p and v_l(b_p)=1,
 J(F_p)[l^infty]=C_l x C_l and P,U in l J(F_p).
Equivalently alpha=(pi-1)/l in End_Fp(J_p) is a unit modulo l in the sense its norm N_p/l² is coprime to l; its characteristic polynomial mod l has nonzero trace (a_p-2)/l and nonzero discriminant (a_p²-4p)/l², and nonzero determinant. This last finite-field algebra does not preclude P and U in ker(alpha). At fixed l the full joint affine image allows complete splitting with probability positive of order l^-8; extra l-adic valuations cannot be assumed forced (generic nonzero trace, determinant and discriminant at next level possible for l sufficiently large). No new bound for the generic event or proof of its negligible weighted mass. The uncontrolled-cofactor part s*tau(st)>log^kappa X also remains open. Cyclic fixed-cofactor population from 6f272e0 remains open. Thus no leading exposure coefficient yet.

Literature context verified via search: Freiberg–Pollack, The average of the first invariant factor for reductions of CM elliptic curves mod p (arXiv:1410.7212), treats Kowalski's related first invariant mean question in CM case; Cojocaru–Fitzpatrick arXiv:2003.01253 gives GRH density-one endomorphism discriminant result. Neither density-one conclusion controls the weighted quarter-power spikes of our non-CM curve. No claimed new general theorem from them. No numerical run required or claimed: inequalities derived from archived estimates and standard Brun–Titchmarsh. Main and PR83 unchanged.