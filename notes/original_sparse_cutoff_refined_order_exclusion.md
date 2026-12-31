# Sparse cutoff refinement: all-prime frozen-order exclusion and two mandatory large witnesses

2026-12-17. Proof given, AI-derived; independent review pending. Starting PR93 head c0d3a8cdd2aed7489c4a501f8d8f6c809e3eeba0. Continues original_sparse_cutoff_largest_prime_compensation.md. Absolute original nP root formula, NOT the relative split/ordinary comparison; p>=5 except23 eligible at D(t)=0 and chi(2t(1-t²))=+1, counted once. Main and PR83 untouched. No full contradiction, positive-sign infinitude or Problem H closure.

## 1. Certified singleton-shell lower bound on original progression

Use C=23+Mk, M=65079936171330232152; below1483 only83 active; seed1483 has conditional duty2/761. Assume eventual negativity. At cutoff A let H_A count eligible primes>A; H_A mod2 is the positive truncated-sign indicator beyond the onset. On the complement of the seed H_1483 is even.

For any fixed interval (A,B] let K be the number of distinct eligible hits in that interval on C. For a finite shell all these events are periodic in k and have exact natural densities. For a prime clock with conditional period m_p=r_p/gcd(M,r_p) and residue set C_p, its duty is |C_p|/m_p. For two different primes the joint duty is
 d(p,q)=#{(a,b) in C_p x C_q: a=b mod gcd(m_p,m_q)}/lcm(m_p,m_q).
Define S1=sum duties, S2=sum pair duties (unordered distinct primes), and Sseed=sum joint duties with seed1483. Pointwise 1_(K=1)>=K-2 binom(K,2), and 1_(K=1 and seed absent)>=K-2 binom(K,2)-K*1_seed. Thus exact conditional singleton lower bound S1-2S2-Sseed, without independence or an assumption about parity of the omitted primes.

Executed corrected C++ exact finite-field scan through 2,000,000 (9674 active primes,22558 hits), reproducing archived totals through 1,000,000 (5123 active primes,11894 hits), and all nine previously archived conditional clock rows <=3541. Exact order checks use scalar order and prime divisors, each returned log checked by scalar multiplication against the target. All arithmetic uses widened multiplication in the eligibility condition. Initial exploratory scan had overflow in u*u before widening, detected by independent anchor check at p241291. It was corrected to 1-1LL*u*u; initial reported 29.48% was superseded by the corrected certified bound below. This disclosure is essential; the final values use corrected data only.

For A=1483, round each S1 rational summand DOWN and each S2, Sseed summand UP to 10^-15 using exact integer division. The following are rigorous lower bounds on the limiting conditional density of K=1 outside seed:
 B=3541: .211218958824365
 B=10000: .259101863895426
 B=100000: .288045676659187
 B=1000000: .294426024965381
At 1m, S1>=.520478181554731, S2<=.112342270936946, Sseed<=.001367614715458. Under eventual negativity, every such index beyond onset must have at least one additional eligible prime>B. In particular at least 29.4426% of C must have P1>1m, P2>1483. This replaces a smaller previous fixed shell budget, not a bound on the full tail.

## 2. Preserve the exact small fraction while extending the prime cutoff

Let s(r)=r/761^v_761(r). For each fixed cutoff Y define
 M_Y=lcm(M, {s(r_p): p<=Y with any eligible hit in its reduction orbit}).
Do NOT include the 761-primary part of the new orders. C_Y=23+M_Y k is a subprogression of C, with a new density normalization. Every p<=Y has conditional period a power of761. Exhaustive conditional CRT check gave only83 (constant) and1483 (2 classes mod761) active for Y=3541,10000,100000,1000000. Modulus bit lengths 155,406,3609,30386 respectively. Hence at all four cutoffs the positive truncated-sign density is EXACTLY 2/761 on C_Y. This is a finite sequence of refinements, not proof of preservation for arbitrarily large Y; not a statement about the original unrefined C.

## 3. All-prime frozen-order certificate without factoring enormous orbit values

Compute exact signed EDS w_22,w_23,w_24 and u=w_22*w_24, v=w_23², gcd(u,v)=1, F=|u^6-30u^4v²-24u²v^4-v^6| (596 digits). F prime to6. Using the normalized division-polynomial recurrence modulo F or homogeneous x-only Montgomery ladder modulo F, calculate gcd(F,w_L) via the gcd with the projective x-denominator of [L]P. For the ladder use
 dbl(X,Z)=((X²-2Z²)²,4XZ(X²-2XZ+2Z²))
 add((X,Z),(U,V))=((XU-2ZV)²,(XV-UZ)²)
when difference is P, and start (1:0),(1:1). Assert projective primitivity modulo every divisor of F by gcd with F after each step. At good p|F the reduced denominator vanishes iff [L]P=O, i.e. r_p|L. For our computed gcd the factors occur to first power in F, so the gcd with w_L and with the projective denominator coincide. Independent modular Ward check for original M used 502 cached recurrence values, gcd=25481. Ladder check gives gcd(F,denominator of [L]P)=25481=83*307 for M and each M_Y. At 23P, 83 eligible and307 ineligible by direct Euler tests. Thus on each C_Y EVERY eligible prime of ANY SIZE with r_p|M_Y is exactly83. This is genuine all-prime exclusion: such primes have t_n=t_23 modp, so cannot hide in the unknown factorization of F23. No assertion that all primes with arbitrary large orders are excluded.

At Y=1m the additional eligible shell (1m,2m] on C_Y contains690 active primes; singleton bound outside seed computed by section1 is .008301509558227. Hence under eventual negativity at least .8301509558% of C_Y has P1>2m and P2>1m. This exceeds the small seed fraction, but is NOT a contradiction: these indices have even total omitted parity, with at least two witnesses.

## 4. Simultaneously freeze every small reduction order

Enlarge L=M_1000000 by lcm of s(r) for 1<=r<=10000. Bit length34882. Exact anchor gcd still25481, and the only active primes <=1m are83 and1483, so the same2/761 fraction persists. There are682 active primes in (1m,2m] on this refinement; exact rounded singleton lower bound outside seed .006836134166888.

Now pass to C*=23+761 L k (modulus bit length34891). Every order r<=10000 divides 761 L because 761²>10000. Anchor gcd still25481, only83 eligible among ALL primes of order dividing 761 L, and only83 active at cutoff1m. Thus W_1m=-1 identically on C*. All other eligible primes have both p>1m and r_p>10000 (indeed r_p not dividing 761 L). The 682 active shell primes in (1m,2m] have S1>=.006901720409196 and S2<=.000023723843181, so singleton shell density >=.006854272722834. No seed subtraction is needed on C*. Under eventual negativity, on at least .6854272722% of C*, one distinct eligible p in (1m,2m] requires another q>2m. Both largest eligible primes therefore exceed1m and both have order>10000 and not dividing 761 L. This is a stronger simultaneous size/order escape obligation than the earlier one-witness criterion. These fractions are conditional on different fixed subprogressions and must not be compared as global densities.

The previous density-zero prime/order incidence exclusions apply to each mandatory witness: on any fixed progression their conditional density loss is o(1). This retains the same positive lower bounds for pairs of witnesses outside the removed sectors. It does NOT bound the surviving high-high or huge-prime sectors, or prevent two private primes with even aggregate parity. The small odd-tail fraction only bounds singleton FULL tails, not singleton FINITE shells. A second witness above the shell resolves the parity obligation rather than contradicting it. No current height or Kummer bound excludes such a witness often enough. A useful precise remaining criterion on C*: prove that infinitely many singleton-shell indices have no eligible prime >2m (or bound that intersection from below); then full root number is positive. No such estimate established.

## 5. Verification

Executed local C++ and Python scans/CRT pair moments, modular Ward check and homogeneous ladder at each modulus, exact Euler checks, and all 10000 divisibility assertions for the fully frozen modulus. The corrected scan matched prior archived totals exactly at1m. The combined replay script is a consolidation of the executed portions, not separately rerun after commit. Scanner code/verify/pr93_sparse_cutoff_eligible_scan.cpp (1ef4481c3847beabc402ceace018ff96de7dc46d); combined replay code/verify/pr93_sparse_cutoff_refined_order_exclusion.py (21253891c10917fe4af996914c97544a419532ea). No full F23 factorization, full CI or independent review.