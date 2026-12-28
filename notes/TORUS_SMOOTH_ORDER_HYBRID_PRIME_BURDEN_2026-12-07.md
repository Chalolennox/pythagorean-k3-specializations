# Smooth-order masks, power-scale rare cutoff and prime-counting-scale compensation (2026-12-07)

AI-authored proof given relying on the archived local lifting laws, rank-two accessibility bound and weighted torus identity; independent human review pending. Continues TORUS_LOGARITHMIC_ORDER_RESIDUE_SIEVE and TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL. No new numeric execution, no proof of full K or W variation or Problem H.

## 1. Hybrid truncation

Use B_p=C_p R_p, with C_p periodic modulo r_p and R_p negative only on at most twelve classes modulo p*r_p (good p>=5 outside 23). At 23 use C_23=1, R_23=B_23. Let ell=599, T=floor(c log N) for sufficiently small fixed c>0, L_T=lcm(1,...,T), g=log log N, Y=N/g, U=sqrt(N/g). Define
 K_hyb(n)=product_(p:r_p divides L_T) C_p(n) * product_(p:p<=Y OR r_p<=U) R_p(n).
The mask condition is that every maximal prime-power divisor of r_p is <=T, not just its prime divisors. Both products are finite (bounded orders, even the fixed bound L_T, involve only finitely many prime divisors of division-polynomial denominators).
For each sign separately,
 #{1<=n<=N:K_hyb(n)=sigma} >> N/log N.
No G/G1/G2 hypothesis. This is not the complete order truncation at U: masks at orders not dividing L_T are omitted. The proof also permits any finite set of additional rare primes p>Y with total log p=o(N), since their cardinality is o(N/log N).

## 2. Modulus and seed pairs

For good p<=T, Hasse gives r_p<=#J(F_p)<2T eventually. The rational 2-torsion makes the group order even, so no prime l>T can divide it: such an odd l would force #J(F_p)>=2l>2T. Thus the prime factors of these small-prime orders are <=T. Choose q=ell^h least power strictly exceeding 2T, and for p<=T other than ell,23 and fixed bad primes choose E_p=max(1,ceil(4 log T/log p)). Set M=lcm(L_T,306,10,ell^(h+2),{r_p*p^E_p}). Chebyshev bounds give log M=O(T): all order factors divide lcm(1,...,floor(2T)), and sum_(p<=T) E_p log p=O(T). All prime factors of M are <=T for sufficiently large T, and its ell-part is exactly ell^(h+2). By CRT choose 0<L<M with L=0 mod M/ell^(h+2), L=q mod ell^(h+2). It preserves every mask with r_p|L_T, and all the small-prime congruence periods because r_p<q.

On the seed n=9 mod306, n=1 mod10, v_ell(n-alpha)=h+1, B_ell reverses under L by the verified regular local law. Its residue fraction modulo M is s=(1-1/ell)/(1530*ell*q)>>1/T. B_23=+1 at both endpoints by n=1 mod10. For each p<=T, p!=ell,23 discard the at most twelve ambiguity classes modulo r_p*p^E_p (variable disks at depth >=E_p beyond the baseline). The discarded fraction of all residues is O(pi(T)/T^4)=o(1/T), and ambiguity is preserved by L. At least sM/2 seed residues remain. Small-prime rare signs other than ell agree at both endpoints; ell is included for N sufficiently large. Baseline masks agree regardless of whether their prime is small or huge. Choose c sufficiently small that M<=sqrt N. The number of starts in each good residue modulo M with both endpoints in [1,N] is X=N/M+O(1), uniformly. Starts and endpoints are disjoint because their ell-adic valuations differ.

## 3. Sieve intermediate rare primes without freezing their orders

For every rare prime T<p<=T^3, regardless of its order, a negative R_p at an endpoint requires its integer index to equal one of at most twelve local quotient residues modulo p. Ignore the additional reduction-order congruence; this only enlarges the forbidden set. Hence in each good class n=a+Mj, the two endpoints require avoiding at most 24 residues modulo p for j, because p is coprime to M. No assumption that r_p divides M is required. The intermediate primes are included in the hybrid cutoff for all sufficiently large N since T^3<Y. Sieve all of them. The sum of forbidden proportions is <=24 sum_(T<p<=T^3)1/p=O(1), uniformly. By the finite odd Bonferroni argument of TORUS_LOGARITHMIC_ORDER_RESIDUE_SIEVE, with 24 replacing 2, the survivors in each interval of j's number >=rho X-O_J((1+24T^3)^J), for some fixed rho>0 and fixed odd J (use the bounded elementary symmetric tail and the CRT remainder). Since X>>sqrt N and T=O(log N), this is >=rho X/2 uniformly. The total surviving pairs is >>N/T. This is an actual counting argument, not statistical independence of elliptic local signs.

## 4. Remove all remaining included rare interference globally

The earlier uniform estimate sum_(p>Z)1/(p*r_p)<<Z^(-1/3)/log Z gives, with Z=T^3, weighted mass O(1/(T log T)). The rare-event count at a prime is <=12(N/(p*r_p)+1). For the primes Z<p<=Y, the total affected indices in [1,N] are
 O(N/(T log T)+pi(Y))=o(N/T),
since pi(Y)<<N/(g log N). This uses a global error, not one error per residue class.

For the included primes p>Y with r_p<=U, the rank-two accessibility bound sum log p<<U² gives their cardinality O(U²/log Y)=O(N/(g log N)). The same weighted mass bound applies. Hence their total rare-hit incidence in [1,N] is again o(N/T). This is valid even if p*r_p<=N, since the interval counting estimate includes the N/(p*r_p) term. Adding any finite extra population p>Y with sum log p=o(N) contributes o(N/log N) to the cardinality and satisfies the same weighted estimate. Remove starts where either endpoint has any of these large-prime rare hits; each affected index costs at most two pairs. A positive constant times N/T disjoint reversal pairs remain. This proves the stated sign lower bounds.

## 5. Prime-counting-scale necessary burden under eventual K constancy

If K is eventually a constant sigma, at least Omega(N/log N) indices have hybrid sign -sigma and require an omitted nontrivial factor. Such a factor is either
 (i) a deterministic exceptional mask C_p=-1 with r_p not dividing L_T (thus r_p>T); or
 (ii) a rare correction R_p=-1 with p>Y AND r_p>U.
At least one of these two types covers Omega(N/log N) indices in each sufficiently large window [1,N], though the type may vary with N. In type (ii), p*r_p>Y*U=(N/g)^(3/2)>N eventually. At most twelve indices can be served by any fixed such p, since its rare-hit events occupy at most twelve residue classes modulo p*r_p. Thus whenever type (ii) accounts for a fixed positive fraction of the forced burden, there must be Omega(N/log N)=Omega(pi(N)) distinct rare witness primes p>Y, each a square divisor at its witness index. In particular a family of o(pi(N)) such primes cannot account for the required compensation by itself. For type (i), a mask can serve as many as 12(N/r_p+1) indices; no comparable distinct-prime lower bound follows without further order information. The prime number theorem compares the scale to pi(N), but it does not bound the number of witnesses because their primes have no upper bound near N. Even an upper bound p<=exp(O(N²)) from heights allows far more primes than required. No inference of contradiction, nor any identification of the index population with the primes. Main and PR83 unchanged.
