# Dyadic seed 3P: prime-uniform local return theorem and exact exponent sieve (2026-12-08)

AI-authored deduction and actual execution, independent review pending. Continues ROOT_PARITY_PROJECTIVE_SPHERE_DOUBLING_LAW and ROOT_PARITY_NORM_TRANSLATION_RECURRENCE_SIEVE. Original branch, no sign assumption. The target is simultaneous successful translations at n,2n. No new full successful index or global infinitude claim.

## 1. Prime-uniform return to the successful pair

Let Q_k=[2^k](3P). For any good prime p (>=5, except23), if [2]Q reduces to ±6P, then neither Q nor [2]Q can have a forbidden eligible inert hit at p. This holds for any rational Q. Proof: if 6P reduces to O then Q is 2-torsion modulo p and cannot be a sextic target (Res(h,Y)=3456). Otherwise a forbidden hit at Q forces p|Res(h,W) where h=D(1-x), Y=x³-2x²+2x, N=(x²-2)², D2=4Y, W=2965284*N-5013121*D2 (x(6P)=5013121/2965284). Exact resultant computed and factored:
502548833954054842527021620583690859092398309376
=2^18*3^3*23*83*307*2060749*7743563*7592142411209066382317.
All factors are prime by trial division for p<=100000 and exact recursive Lucas certificates for larger p (complete factorization of each p-1, witness 2); no PRP-only assumption. Only good inert factors 83,7743563,7592142411209066382317. Each gcd(h,W) mod p has degree one, with roots x=19,3441589,594210963655877677774 respectively. At each root gamma=2(1-x)(1-(1-x)^2) has Euler character -1. Thus Q ineligible at every possible inert common prime. Since x(2Q) equals x(6P) mod p, the second endpoint is safe by the actual support-primitive 6P witness, independently replayed in the script. Observed on replay of [the repository verifier](../code/verify/dyadic_seed_return_certificate.py) with assertions enabled. The [transcript](data/pr92_dyadic_seed_return_certificate.txt) includes all three roots and the final PASS. This theorem is stronger than saying the endpoints return to their full original points modulo p, and does not assume a unique rational 2-torsion point.

## 2. Bounded 2-primary return phases

Let r=ord(3P mod p)=2^a m with m odd, possibly m=1. For k>=a, if 2^k=±1 mod m, then [2^a]Q_k=±[2^a](3P). In particular for a<=1 and k>=1 the hypotheses of section 1 hold, so both endpoints are safe at all primes of 2-primary depth <=1 satisfying this return phase. For ANY finite set of primes of depth <=1, take k a sufficiently large multiple of the lcm of the multiplicative orders of 2 modulo the odd parts m (order modulo 1 interpreted as 1). All such primes are avoided simultaneously. This is an unconditional local return theorem for an infinite population of possible primes, but not a single k satisfying the return phase at infinitely many primes.

More generally for any fixed A>=1, if a<=A, k>=A and 2^k=±1 mod m, an obstruction at Q_k or Q_(k+1) must lie in a fixed finite set S_A, computable without scanning all rational primes. Indeed [2^A] of an obstructing target U equals ±[2^A](3P) or ±[2^A](6P) after reduction at a prime of a fixed number field containing the twelve geometric targets. The characteristic-zero differences U±3P and U±6P are nontorsion: h irreducible, and the target ordinate is nonsquare in its x-coordinate field (real embedding t>1 gives negative ordinate square). Sign conjugation sends U to -U, and if U±jP were torsion, its conjugate would imply 2jP torsion. Thus the finitely many points [2^A](U±jP) are nonzero in characteristic zero. Only finitely many primes of their denominators can reduce them to O, plus fixed bad-reduction primes. Here is a direct size estimate for the exceptional set.

**Proof given for the logarithmic bound.** Fix one number field K containing the targets and each of the finitely many points $R=U\pm jP$ above, $j=3,6$. Choose integral homogeneous coordinates $(a_0:b_0)$ over K for each $x(R)$ by clearing denominators. Coprimality is unnecessary. Recursively take
$$
 a_{i+1}=(a_i^2-2b_i^2)^2,\qquad
 b_{i+1}=4a_i b_i(a_i^2-2a_i b_i+2b_i^2).
$$
Since R is nontorsion, each denominator is nonzero. At a good prime ideal where $[2^A]R$ reduces to the identity its x-coordinate has negative valuation, so that ideal divides $b_A$ even without cancelling common factors. Enlarge the fixed bad set to exclude the discriminant of the target divisor. Away from it each reduced target lifts to one of the twelve points over K, as the defining equations split there and retain all their distinct roots. Thus every remaining rational exception divides one of the nonzero integers $|N_{K/\mathbb Q}(b_A)|$.

For each embedding put $H_i=\max(1,|a_i|,|b_i|)$ in that embedding. The displayed recursion gives $H_{i+1}\le20H_i^4$, whence $\log H_A\le4^A(\log H_0+(\log20)/3)$. Sum over the fixed embeddings and points to bound the logarithm of the product of distinct rational exceptions by $O(4^A)$. This includes the fixed bad primes by adjusting the constant.

This is a bounded-depth finite-exception reduction, not an effective exclusion of every prime as A grows. For A=1 the inert eligible exception set is empty by section 1. The A=2 calculation was not completed; no claim it is empty.

## 3. New exact exponent scan

Actual C++ execution of dyadic_seed_return_scan.cpp (compiled g++ -O3) scans every good p<=100000 inert in -3, finds eligible target residues, and iterates the exact rational doubling map on x beginning x(3P)=49/9 mod p until the first repeat or O. The entire future x sequence is periodic after the first repeat, since x(2Q) is a function of x(Q). Record ALL transient hits and eventual exponent residue masks, including paths to O. There were 79 active primes, all with cyclic hits, no transient hits. Maximum active preperiod 4. None of the 79 cyclic masks contains 0 or 1 modulo its period. Hence for all k positive multiples of L below, both Q_k and Q_(k+1) avoid every forbidden prime <=100000:
L=313650380342144422677775543393348618245818612725208892619665704079603436169112308557860963784829324968148748000
(111 digits, lcm of the 79 periods). This is a genuine infinite recurrence for the finite sieve along the fixed dyadic suborbit, not a statement about omitted primes.

For p83 x-period is six, no preperiod, forbidden exponent k=2 mod6. Hence EVERY pair starting at k=1 or2 mod6 fails the full criterion, independent of all other primes. The period here is for x, not the signed point or order of 2 modulo13; the latter is twelve. This illustrates the advantage of using x directly.

Executed Python NumPy mask counting on k=0..1000000: 743856 single survivors; 538020 surviving adjacent pairs with starts k=0..999999; first starts 0,3,6,9,10,11,12,17,18,21,22,27,28,29,33,36,39,40,41,42. All counts truncated. At k=0 the actual pair succeeds by archived witnesses; k=3 (24P,48P) is the first new pair not ruled out by this cutoff, not proved to succeed. The full sextic values for these new candidates were not factored.

## 4. Rigorous exponent-density interval

All finite masks are eventually periodic. For pair starts, a cyclic forbidden set H modulo d yields mask H union (H-1), and the preperiod makes no difference to natural density. The union bound gives lower density >=0.44423513615578614 for the finite sieve only. Select masks greedily by descending hit fraction subject to LCM<=10^7, retaining primes 83,1511,37361,3407,76697,37529,4463,57923,84017. Exact LCM=5978700; count over a full period gives pair-survivor density 3512228/5978700=878057/1494675=0.5874568049910516. This is an unconditional upper natural density bound for true successful doubling steps on this particular exponent sequence. Subtract the sum of pair-mask densities for the remaining clocks to get lower bound 0.49574365807526694 for the finite-prime survivor density; exact fractions used internally. Thus the finite sieve through 100000 has density between 49.57% and 58.75%, and full success density is at most 58.75%. No full lower density follows. Python analysis executed on actual scan output; archived script reproduces it.

## 5. Scope

The local return theorem supplies a positive mechanism at depth <=1, and isolates the higher-depth candidate exceptional sets. The all-prime simultaneous phase condition and tail control remain open. These results neither prove nor refute infinite actual recurrence of Phi-preserving doubling. No inference from finite survivor counts to full integer equations. No literature search needed for the elementary calculation; no new root-number reversal or Problem H claim. Main and PR83 unchanged.
