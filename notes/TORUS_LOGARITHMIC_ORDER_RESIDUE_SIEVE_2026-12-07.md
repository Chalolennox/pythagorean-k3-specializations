# Logarithmic growing-order cutoff by a residue-class sieve (2026-12-07)

AI-authored proof given, relying on archived formal-group laws, rank-two accessibility height bound and weighted torus identity; independent human review pending. Continues TORUS_GROWING_ORDER_FULL_CORRECTION_2026-12-07. No new numerical execution, no external conjecture, no proof of full K or W variation or Problem H.

## 1. Statement

Let K_<=T(n)=product_(p>=5:r_p<=T) B_p(n), with the definitions and fixed-prime convention of the preceding note. There exist fixed positive constants c_1,c_2 such that for any integer T=T(N)->infinity with T<=c_1 log N, for all sufficiently large N and either sign sigma separately,
   #{1<=n<=N:K_<=T(n)=sigma} >= c_2 N/T.
The constants are not evaluated. This enlarges the previous cutoff c sqrt(log N) to c log N and includes all exceptional deterministic masks at these orders, without G/G1/G2. At the maximal new cutoff the lower bound is Omega(N/log N), not positive lower density. The proof uses an elementary finite inclusion-exclusion sieve; no independence of prime contributions on the actual elliptic orbit is assumed.

## 2. Accessible-prime cost and the new small modulus

As before let S_T be all accessible good primes p>=5, p!=23, with r_p<=T, including primes of arbitrarily large magnitude. The archived rank-two lattice/height argument gives
   sum_(p in S_T) log p << T²,  |S_T| << T²/log T.
The latter follows by separating p<=T and p>T. Take T>=599 and let ell=599, q=ell^h the least power of ell strictly greater than T, so T<q<=ell*T.

For p in S_T with p<=T, p!=ell choose E_p=max(1,ceil(4 log T/log p)). Let M be the lcm of 10,306, ell^(h+2), lcm(1,...,T), and all r_p*p^E_p for these small primes. Unlike the previous proof, do NOT insert any primes p>T into M. By the standard Chebyshev bounds log lcm(1,...,T)=O(T), sum_(p<=T) log p=O(T), and pi(T)=O(T/log T),
   log M << T + log q + sum_(p<=T) (log p + 4 log T) << T.
Here lcm(1,...,T) already absorbs every r_p<=T. Every prime divisor of M is <=T. Its ell-adic exponent is h+2, since the other inserted p-power factors have p!=ell and r_p<=T<q.

Choose L to be the least positive integer satisfying
   L=0 mod (M/ell^(h+2)), L=q mod ell^(h+2).
It exists by CRT and L<M. In particular r divides L for every r<=T, and r_p*p^E_p divides L for all the small primes used above. Fixing T as a function of N is allowed because all counting bounds below are uniform; this is not an interchange of a fixed-shift limit and a growing-shift limit.

## 3. The seed classes and the exactly preserved factors

Use the archived regular 599 law on the n=9 mod306 disk:
   v_ell(F_n)=1+v_ell(n-alpha), k_ell=-1.
Consider the union S of classes modulo M defined by
   n=9 mod306, n=1 mod10, v_ell(n-alpha)=h+1.
Its exact residue fraction is s=(1-1/ell)/(1530*ell*q), hence s>>1/T. The second congruence is compatible and makes B_23=+1 at both endpoints: ord_23(P)=10, nP=P mod23, t=0 and D(0)=-1. The shift L preserves both congruences, changes v_ell(n-alpha) from h+1 to h and reverses B_ell. S and S+L are disjoint modulo ell^(h+2), by these different exact valuations.

For every p!=ell,23 in S_T, its baseline C_p is periodic mod r_p and therefore unchanged under L, even for exceptional primes. For the small primes p<=T, p!=ell, rare parity on every variable disk is determined by n mod r_p*p^E_p unless v_p(n-alpha_p)>=E_p. This ambiguity is contained in at most twelve classes mod r_p*p^E_p; nonintegral-root and constant-depth disks have no ambiguity. Discard from S every class modulo M that lies in any such ambiguity set. Since L is divisible by these periods, the ambiguity status is the same at both endpoints. The discarded fraction among ALL M residue classes is at most
   12 sum_(p<=T,p in S_T,p!=ell) 1/(r_p*p^E_p)
     <= 12 pi(T)/T^4 = O(T^-3/log T).
Thus the remaining good seed classes have total fraction >=s/2 for T large. At every integer n in these classes, small-prime factors other than ell agree at n,n+L, all baseline masks agree, and the ell factor reverses. Only rare signs for primes p>T can interfere.

## 4. Uniform sieve inside each good class modulo M

Fix one good seed residue a mod M and write n=a+Mj in the interval 1<=n<=N-L. The j's run through a consecutive interval of length X=N/M+O(1+L/M). For all p>T in S_T we have p coprime to M and r_p divides M. Thus for n in this class each endpoint belongs to a fixed reduction-order disk at p (indeed the same disk, as r_p|L). A negative rare sign at an endpoint is possible only on a variable disk with integral root and negative character, and then requires n=alpha_p mod p for the first extra digit. For n+L it requires n=alpha_p-L mod p. These conditions give at most two forbidden residue classes for j modulo p, because M is invertible mod p. Avoiding these first-digit classes is stronger than avoiding the exact negative rare signs. It is not necessary to compute the roots or higher digits.

Put Z=T^3 and sieve only T<p<=Z from S_T first. Denote the number of forbidden residues at p by nu_p<=2 and lambda=sum_(T<p<=Z,p in S_T) nu_p/p. By Chebyshev's prime-count upper bound and partial summation, sum_(T<p<=T³)1/p is bounded by an absolute constant (or by Mertens' theorem it is log 3+o(1)). Thus lambda<=C uniformly in T and the seed residue. For T sufficiently large nu_p/p<=1/2, and the formal product of local survival fractions is
   P=product_(T<p<=Z,p in S_T)(1-nu_p/p)>=exp(-2C)=rho>0.
This product is used solely to estimate a finite inclusion-exclusion expression. It is not a claimed independent-prime probability law for the sequence.

Choose a fixed odd integer J such that C^(J+1)/(J+1)!<rho/4. For any squarefree product of distinct sieve primes, CRT gives exactly product nu_p forbidden residue combinations, and its count in the j interval differs from X product(nu_p/p) by at most product nu_p. The odd Bonferroni partial sum to degree J is a lower bound for the number avoiding all forbidden classes. The analogous partial sum for independent formal Bernoulli variables differs from the product P by at most the next elementary symmetric sum, <=C^(J+1)/(J+1)!. Therefore the actual survival count is at least
   (3rho/4) X - O_J((1+2Z)^J).
This is uniform in the good class and in the sets of forbidden residues. All errors arise from the elementary count in an interval; no analytic sieve theorem with unverified hypotheses is invoked.

Now remove possible forbidden hits at p>Z with r_p<=T. They still each have at most two forbidden residues for j modulo p, including primes larger than X or N. Their combined count is at most
   2 sum_(p in S_T,p>Z)(X/p+1)
   <= 2 |S_T| (X/Z+1)
   << X/(T log T)+T²/log T.
Since the entire accessible-prime set is finite and its cardinality is controlled, the additive errors here are legitimate even for enormous primes. This step avoids a product of their moduli.

By section 2 choose c_1>0 small enough that T<=c_1 log N implies M<=N^(1/2). Then X>>N^(1/2), while T^3, the fixed power (1+2Z)^J and T²/log T are polylogarithmic in N. The two error terms are o(X) uniformly for T->infinity in the stated range. For every good class there are at least (rho/2)X values of n, for sufficiently large N, avoiding all large-prime first-extra-digit hits at both n and n+L. At these pairs all large rare factors are +1, all masks are unchanged, and the ell factor reverses. Consequently K_<=T(n+L)=-K_<=T(n).

## 5. Count pairs and signs

The number of good seed classes modulo M is >=s M/2. Each yields >=(rho/2)X good pairs with both positive endpoints <=N. Since X=N/M+O(1), the total number of pairs is >>s N>>N/T. Different starts are distinct, their translated endpoints are distinct, and the start set and translated set are disjoint by the ell valuations. Thus each pair contributes one index of each sign, without multiplicity. This proves the stated estimate.

If full K is eventually a sign sigma, then at least Omega(N/T) indices must contain an omitted p with r_p>T, negative k_p and positive even valuation. Taking T=floor(c_1 log N) gives Omega(N/log N) such indices with r_p>c_1 log N (up to integer rounding). This is a stronger excluded-order boundary but a smaller guaranteed number of compensating indices than the previous sqrt(log N) version. No contradiction to this burden established. The proof does not control high-order exceptional masks or unrestricted large-prime rare factors in the full product. In particular it does not prove the primary approximation inequality for the actual compensator, and it does not decide the other distinct-support factor in W. No new CAS computation or literature theorem beyond elementary prime-count bounds and inclusion-exclusion. Main and PR83 unchanged.
