# Shifted-target order exclusion and a uniform progression-relative tail bound

2026-12-17. AI-derived proof, independent review pending. Starting PR93 head 59b2dd0ab84eeda1dd2824fd216f6f590ca532ba. Continues original_sparse_cutoff_refined_order_exclusion.md and uses the fixed algebraic discriminant-target independence and denominator height bounds of zero_twist_compressed_relation_integer_tail.md. Absolute original nP branch; assume eventual negativity only where explicitly stated. Main and PR83 untouched. No positive-root-number infinitude or Problem H closure.

## 1. Shifted order, residual period and finite prime populations

Fix an integer anchor a and the twelve geometric points A_i on J above the six roots of D(1-x), including both ordinate signs. Work in their fixed number fields, excluding the fixed bad primes 2,3,23 and any finite bad reduction set (absorb its actual orders in the modulus where necessary). The archived independence of A_i and P ensures B_i=A_i-[a]P is nontorsion. At an accessible reduction of A_i=nP with n=a+Lk define r=ord(P mod p), s=r/gcd(r,L), and d=ord(B_i mod p). Then B_i reduces to [k]([L]P), so exactly
    d=s/gcd(s,k),   r/d=gcd(r,n-a).
For k>=1, s/d divides k. In particular d<=s, and small d is a condition on a FIXED algebraic point, independent of the size of L. For each exact d, the prime divides the denominator ideal of [d]B_i. The canonical-height upper bound yields
    sum_(p,i,place: ord(B_i mod p)=d) log p <<_a d²,
with bounded multiplicity of places and targets. This includes all primes, not just a prime cutoff. Hence all shifted-target orders <=B occur at primes of total log mass O_a(B³). Also any hit at such a target satisfies log p <<_a d². These are necessary restrictions, not sufficiency or independence claims.

## 2. Uniform growing frozen modulus

Let L_a(B,Y) be the lcm of 2, the orders r_p for all good p<=Y, and the orders r_p for every prime in the above finite shifted-target population d<=B (whether accessible or not); include the finitely many eligible primes at aP and the finite exceptional set as appropriate. Hasse r_p<2p gives
    log L_a(B,Y) <<_a 1+Y+B³,
using Chebyshev for sum_(p<=Y) log p. No factoring orbit values is required for this existence proof; explicit computation may be difficult. For every n=a+L_a k, if r_p|L_a then nP=aP modp, so eligibility is exactly the anchor eligibility. Every other eligible prime has p>Y, d>B, r>=s>=d>B, s>1. This holds regardless of the actual prime magnitude.

Take for example B=floor((log N)^(1/3)/loglog N) and Y=floor(log N/(loglog N)²), for sufficiently large N. Then L_a=N^o(1) and K=floor((N-a)/L_a)=N^(1-o(1)). These are moving progressions, not positive-density fixed cylinders. The original anchor a=1 has F_1=-1 and no eligible primes. Under eventual negativity, every sufficiently late n in this progression has an odd positive number of eligible primes, all satisfying the simultaneous escape conditions. For the known negative anchor a=2, F_2=-23*4241, with 4241 the sole eligible prime; after freezing its order, every extra eligible prime must be accompanied by another outside the entire frozen set, under eventual negativity. Nonempty extra support is NOT proved on a positive proportion of this moving progression. The earlier fixed C* with certified singleton shell has a separate positive-density obligation; do not transfer its density to these moving progressions or assume the unknown full sign at anchor23.

## 3. A uniform exclusion for large residual period relative to shifted order

On any progression n=a+Lk, 1<=k<=K, consider actual hit classes satisfying d>B and s>=d^4. The number of affected k is
    O_a(K/(B log(2B)) + K/log(2K)).
The constants do not depend on L. Proof: for s<=K, each hit class is a single residue modulo s, contributing <=K/s+1<=2K/s. Since p>r/2>=s/2>=d^4/2, the number of candidate (p,i,place) for a fixed d is O_a(d²/log(2d)) by section1. Summing over d>B gives O_a(K sum_(d>B) 1/(d² log(2d)))=O_a(K/(B log(2B))). For s>K, the exact identity d=s/gcd(s,k) gives s/d<=k<=K, so d^3<=K. Hasse implies p>K/2. The total log mass over d<=K^(1/3) is O_a(K), hence at most O_a(K/log(2K)) prime-target-place classes. Each contributes at most one k. This proves the actual-index estimate (not an interchange of Haar and integer limits). For B growing and K growing, this entire sector costs o(K), even for moving L.

Applied to section2, on a relative density-one subset of the moving positive-anchor progression, EVERY eligible witness satisfies
    p>Y, B<d<=s<d^4, r>=s, log p<<_a d².
The same uniform deletion applies to any mandatory pair of extra witnesses on a negative-anchor progression (if they occur). The residual large-p/large-d sector still permits several distinct eligible primes; height bounds do not contradict their existence. The new exclusion is relative to the progression and uses the displacement B_i, not just ord(A_i) or the ordinary reduction order. It does not automatically exclude all s>d^4 at a fixed small B with zero density; the first error term remains until B grows.

## 4. Complete small shifted-order certificate at anchor a=1

Compute f(x)=D(1-x). For each s=1,2,3,4 use the homogeneous x-coordinate multiplication ladder in the quotient ring Z[x]/(f). For difference B=(u:v), differential addition takes ((XU-2ZV)^2*v,(XV-ZU)^2*u), and doubling is as in the prior anchor certificate. In the script the two summands are named (a:b),(c:d); the difference is the fixed base (u:v). No content division or denominator cancellation is needed. At good primes dividing f, the base coordinate is nonzero and finite (f(0)=-54). The formulas represent the multiplication maps in projective coordinates; even if any reduction were to be degenerate, vanishing of the cross product remains necessary (or one may use the complete projective Kummer multiplication morphism). For a hit with [s](A_i-P)=O, equality x([s]A_i)=x([s]P) implies that the cross-product resultant is divisible by p. This may also include the opposite sign target, so the final accessibility check uses the signed integer residue n=1 mod r/gcd(r,s) exactly.

Exact resultant factorizations (absolute values):
s=1: 2*3^3.
s=2: 2^22*3^15*18637.
s=3: 2^15*3^9*83*74101*11895289402564762433.
s=4: 2^64*3^51*7^3*71*409*1151*18637*154417*45023729*217133753689.
The initially unsplit 9776171282846286281 at s=4 was completely factored into 45023729*217133753689. All listed factors are prime, certified by trial division at small leaves and recursive Pocklington with complete p-1 factorization for larger factors. At each candidate p outside 2,3,23, compute gcd of f and the cross product over Fp, factor that polynomial, and test all linear roots for eligibility and existence of a rational ordinate. Nonlinear factors cannot give a rational x hit. For candidates passing those necessary tests, BSGS finds exact r, verified via rP=O and (r/q)P!=O for each prime q|r; enumerate all gcd(r,s) possible residues n with r|s(n-1). This avoids any claim that every algebraic target is accessible. Actual eligible rows:
 (s,p,r,n mod r)=(3,83,39,27),(3,74101,37248,12417).
No actual eligible hits in the s=1,2,4 tests. Examples of rejected candidates: p=11895289402564762433 has nonsquare eligibility character; p=217133753689 has a rational eligible target but r=9047245140, and none of the four possible n classes r|4(n-1) hits it. p=18637 passes root eligibility but has r=9368 and no eligible hit in either s=2 or s=4 class. p=7 at s=4 has r=6 and neither candidate n hits. All eligible shifted-target orders <=4 are therefore exactly3 at the two certified primes. L=lcm(2,39,37248)=484224 suffices to exclude this entire shifted-order sector on n=1 mod L; anchor P itself has F=-1. The numerical result is an all-prime finite-order certificate, not a prime-size scan or an asymptotic sign test.

## 5. Verification and limitation

Executed local exact SymPy resultants for s=1..8, then complete factors for s<=4 (the larger s residuals were not certified and are not used); recomputed s<=4 with no content stripping; polynomial gcd/linear-root and Euler-character tests; recursive prime certificates and BSGS order/residue enumeration including the repeated p18637 at s=4. All claimed s<=4 results passed. Archived combined script code/verify/pr93_shifted_target_order_exclusion.py at 9f2740194cbb67091d2fced732e1108f08144ba9, a consolidation of executed portions, not separately rerun after commit. No full CI or independent review. The analytic proof uses the previously archived nontorsion and height inputs. This gives a new all-prime deletion and explicit restrictions on surviving large witnesses but no contradiction to eventual negativity: the generic residual sector d<=s<d^4 with large d remains, and the height budget is compatible with two or more large primes.