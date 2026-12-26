# Stronger finite circuit certificate and the opposite-interval tail inequality

PR93. AI-assisted (ChatGPT): **Proof given, independent human review pending** for the circuit lemma, conditional bounds and Galois-count consequences; **exact finite computation** for the coefficient certificate and CRT duties. Continues original_six_character_witness.md, opposite_interval_cutoff.md, and split_prime_odd_descent_density.md. No claim of q_++q_-<1 for the actual all-prime tail or of Problem H resolution.

## 1. A sharper pointwise circuit majorant

Retain the six quadratic characters d=2,5,29,41,337,7757 on the entire original odd branch, and let M=|F_n|. The XOR of the six-bit signatures v(p) over primes of odd valuation in M is zero. Use the seventh bit s(p)=1_{p=1 mod3}, so the exact raw sign L S is -1 iff the full seven-bit XOR is e=(0,1). Encode seven-bit columns by w=v+64s, e=64.

If e lies in the span of a finite set of prime columns, select a minimal subset summing to e. Its size is <=7 (linear independence: otherwise a smaller subset still sums to e). It is either a singleton w=64, a matching pair with w_i XOR w_j=64 and v_i=v_j!=0, or a subset of size >=3 with pairwise distinct nonzero v. The last conclusion follows since a zero-v column is either zero or e, and equal-v columns either cancel or already sum to e.

For every possible ordered-by-number pair of signatures (i,j), 1<=i<j<=127, i,j!=64 and i XOR j!=64, take a rational weight c_ij with:
  c_ij >= 1/10;
  sum c_ij over the three pairs of every distinct-v triple XORing to e >=1;
  sum c_ij over the six pairs of every distinct-v quadruple XORing to e >=1.
There are 7812 pair weights, 2604 triple constraints, 78120 quadruple constraints. A minimal witness of size>=5 contains >=10 distinct-v pairs so the floor covers it. Define A as the count of singleton candidates, B as the count of matching pairs of distinct primes, and C as the sum of c_ij over all unordered pairs of distinct primes of distinct nonzero v with signature codes i,j. Then pointwise on any finite or full actually occurring prime support,
    1_{e in span} <= A+B+C.
This is a more flexible majorant than the aggregate C_2/3+min(C_0,C_1/2). For intuition, each distinct-v signature pair belongs to a unique candidate triangle: third code i XOR j XOR 64. One can pay for its cheapest pair. The full certificate additionally controls every quadruple and all larger minimal witnesses.

## 2. Exact rational certificate through Z=1m

Reuse the all-root exact BSGS scan, with order and discrete-log checks. As before there are 6311 primes and 17094 odd-compatible hit classes through 1m (p=23 absent on odd indices). Each hit is a class k=a mod m, where n=2k+1. For distinct primes, exact joint limiting duty is gcd(m,l)/(m*l) if residues agree modulo gcd(m,l), zero otherwise. Round each duty UP at scale 10^15. Aggregate costs by all 126 nonzero-v signature labels; matching-pair and singleton costs are kept separately. The finite duties have the same limits on every fixed real interval of positive measure, by equidistribution on progressions.

Constructed a nonnegative coefficient certificate with a cutting-plane linear program (SciPy HiGHS; objective sum of grouped pair costs times pair weights). All weights were rounded UP at scale 10^6 and independently checked by integer arithmetic against every constraint and the floor. Optimality of the LP is NOT claimed or needed. The complete 7812-entry fixed rational certificate is included compressed in the verifier for transparent independent reconstruction; replay does not require SciPy. It is a concrete majorant, verified without trusting floating-point solver output.

The upward-rounded singleton duty is .009848465302482, matching-pair duty .003084470466876. The weighted pair duties plus these give the exact upper rational value
    51291891375765013531/500000000000000000000
        <= b_Z = .102583782751531.
It is an upper bound on the limiting proportion of indices where the raw negative syndrome could be witnessed by the support through Z (using ALL positive valuations, a safe relaxation of odd ones). It is NOT the actual raw sign density. The previous upper bound .151896307285493 is superseded for this finite witness test. Reproduction assertions: 7812 weights, 2604 triangles and 78120 quadruples, exact rational cost. No independence of prime hits is used.

## 3. Direct consequence for the selected q sum

Use the exact phase reference U=-sgn F_n, full correction C=L S H, and the moving regular eligible-even product H_reg of opposite_interval_cutoff.md with escaping H_esc=H/H_reg. Use finite starting cutoff Y=5 (5 cannot divide M) and R_N=L S H_esc. Then W=U H_reg R_N. On I_+ where U=+ and I_- where U=-, let q_+,q_- be upper conditional densities of R_N=-1 (or use the empirical probabilities at a common prefix). The phase-independent controlled factor is H_reg, whose negative limiting frequency on either interval is <.007316 by the sharpened regular bound already proved in opposite_interval_cutoff.md.

There are two precise tail tests, either sufficient:
  (a) As before V_Z(n) is the span of columns for primes <=Z dividing M, tau_Z is XOR of actual odd-depth columns for p>Z. Put E_N={tau_Z notin V_Z} union {H_esc=-1}. If R_N=-1 and H_esc=+ and tau_Z in V_Z then e in V_Z. Thus 1_{R_N=-1} <= 1_{e in V_Z}+1_{E_N}.
  (b) Instead use the actual odd-depth support. Let C_small be A+B+C restricted to contributions involving only primes <=Z. Let C_tail be the same cost restricted to singleton or pair contributions involving at least one prime >Z. This quantity uses actual individual and simultaneous prime hits, not a full XOR. Pointwise,
    1_{R_N=-1} <= C_small + min(1, C_tail+1_{H_esc=-1}).
    Indeed if H_esc=-1 the right side is >=1; otherwise a negative syndrome has one minimal witness covered by the full cost >=1.
Both are estimates of an all-prime tail, not estimates of its truncation. In (b) the cap avoids any assertion that the infinite series of prime-order reciprocals converges.

Write e_+,e_- for upper conditional densities of E_N in (a), OR the upper conditional MEANS of the capped tail cost in (b). The finite certificate bounds the finite term on either interval by b_Z. Therefore
    q_+ + q_- <= .205167565503062 + e_+ + e_-.
In particular the desired strict sum test follows from the improved sufficient condition
    e_+ + e_- < .794832434496938.
For the literal fixed-cutoff tail T=C^{>5}=C, without absorbing H_reg into the controlled factor, the two negative frequencies differ from those of R_N by at most 2*.007316 in total. Thus q_+^fixed+q_-^fixed <= .219799614503062+e_++e_-, and e_++e_-<.780200434496938 suffices for the strict inequality with this fixed cutoff itself. The moving-controlled version above is slightly weaker as an obligation.

No eventual-negativity hypothesis is used. Since the controlled B=H_reg has the same limiting distribution on both intervals, the inequality gives positive signs on positive upper/lower density as in opposite_interval_cutoff.md. Alternatively on one positive-control interval alone,
    lower Pr(W=+1 | I_+) >= 1-.007316-.102583782751531-e_+
                            = .890100217248469-e_+.
Thus e_+<.890100217248469 already suffices for positive infinitude (not necessarily for the selected two-interval sum). These are substantial numerical relaxations of previous sufficient tests, NOT proofs that the actual tail meets them.

## 4. Actual prime restriction for the singleton part of this q test

For the mod3 mask used HERE the singleton must satisfy all six anchor signs AND p=1 mod3, as well as the odd-coset 2-descent filter. This is slightly different from the split-cubic singleton population, because transposition primes can also have s=1. Its exact prime density can be computed using the previously proven Galois ranks. In the notation of split_prime_odd_descent_density.md, require delta=0 (chi(-3)=+). At k available cubic roots, the conditional success probability is now
    f_0(k)=1-(2^-k+(3/4)^k)/2.
For k=1 this is 3/8, for k=3 it is 93/128. In the split-cubic six-anchor class k=1 occurs 9 times and k=3 once among 16 possibilities. Since delta is independent uniform, the prime density is (1/384)*(1/2)*(9*3/8+93/128)/16 =175/524288. For transpositions with six anchors, base prime density 1/128, the fixed cubic root is available with probability1/4, delta=0 with probability1/2, then f_0(1)=3/8. This contributes 3/8192=192/524288. Total:
    **367/524288 = 0.06999969482421875%**.
The independence here means uniform finite Galois kernel lifts, not independence of prime hits. In the earlier exact odd-coset prime scan through 1m there are 51 such candidate primes (24 split cubic); 26 have actual odd orbit hits. This prime density is NOT an index density; it cannot be inserted for e_+ or e_-.

## 5. An asymptotic improvement to the regular shell (no numerical claim at 1m)

Use h_p^odd the number of compatible odd hit classes (eligible ones for the regular correction). It is bounded by the number of geometric sextic-zero points in P+2J(F_p). In the exact finite Galois calculation already proved, each fixed cubic root is available with probability1/4 (s and 1+s squares); each sign of t passes the x-square test with probability1/2, and the extra two-descent test passes with probability3/4 (i nonsplit half, otherwise independent fair bit). Two t signs and two y signs therefore give mean 3/8 admissible points per fixed cubic root. The S3 action has mean one fixed root; hence by weighted Chebotarev
    sum_{p<=x} h_p^odd log p <= (3/8+o(1))x.
If restricted to split-cubic primes the mean is 3/16. This upper bound is on candidate points; actual orbit membership and eligibility can only lower it. Combine with the hit-count height integral in opposite_interval_cutoff.md: the same A(x,t) is bounded by 5.6t² with integrated excess <339, and for sufficiently large Y the new bound is A(x,t)<=(3/8+eps)x for x>=Y. Integration yields
    2 sum_{p>Y} h_p^odd/(p r_p)
      <= [8 sqrt(5.6(3/8+eps)) + 678/sqrt(Y)]/(sqrt(Y) log Y).
Thus asymptotically the constant 78 can be replaced by 8 sqrt(2.1)+o(1), about 11.594, and in the split-only population by 8 sqrt(1.05)+o(1). No effective Chebotarev threshold was obtained here, so the explicit 1m bound .007316 remains the one used above. This only controls a regular square shell, not raw odd-depth parity or escaping exceptional/very-large square factors.

Reproduction for the majorant: python code/verify/pr93_circuit_witness_lp.py, Python stdlib plus g++ C++17; fixed upward-rounded LP certificate, no optimization package needed. Scan, all constraints, exact final fraction and threshold replayed successfully. The prime-density consequences use the prior proved finite Galois ranks (split_prime_odd_descent_density.md). No full CI or independent review. The remaining task is to bound actual tail-hit/pair incidences or the quotient syndrome on intervals; neither prime density nor the finite CRT computation is such a bound.
