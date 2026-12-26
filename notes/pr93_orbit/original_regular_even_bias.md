# Original branch: regular eligible-even correction, uniform real-sector bias

PR93. AI-assisted (ChatGPT); **Proof given, independent human review pending** for the deductions; **Observed** for the executed exact scans. Absolute original W on odd n, not the reflected relative transfer. No full CI or proof of Problem H.

## 1. Correct the scope of the square-divisor approach

Use the exact odd-branch conventions in pr93_orbit/README.md. Put e_p=v_p(F_n), chi_p=(2uv(v^2-u^2)/p) for p>=5 dividing F_n, and L_n=(2uv(v^2-u^2)/|F_n|)=(-1)^([2|n]+[3|n]) from boundary_reciprocity.md and combined_sextic_reciprocity.md. In this formula use 1 at n=1 (denominator one); 2,3 do not divide F_n. The homogeneous formula for chi is invariant under primitive scaling. Define
  S_n=(-1)^(sum_{p=1 mod4, p>=5} e_p),
  H_n=(-1)^#{p>=5: e_p>0 even and chi_p=+1}.
Then the actual common correction C_n = L_n S_n H_n. Indeed at odd e_p its bit is the eligible bit XOR the inert bit, which equals the ineligible bit XOR the split bit. The ineligible odd-valuation parity is exactly L_n. At positive even e_p the correction bit is the eligible bit and the other two factors have trivial bit. Thus the square-divisor component alone does NOT represent the full correction, even after extracting L. This is the single-branch instance of the combined reciprocity calculation. At 23 the only original hit residues are ineligible, checked mod 23, so it contributes no H bit.

## 2. Executed finite certificate on the original nP branch

Adapt the existing exact eligible-prime BSGS scanner pr93_companion_cutoff_bsgs.cpp by checking the order r via each prime divisor. No rational sextic factorization. Independently evaluate each hit and the formal depth via the modular Kummer ladder, and test three consecutive returns for a nonzero affine slope modulo p^2. For every eligible row the derivative is nonzero; the first square lift is verified directly. Through 1,000,000 (last prime 999983): 5123 active primes, 11894 eligible hits, no exceptional lift among active primes. For a compatible root-hit residue modulo r_p in n=a mod 2, the even-valuation duty is gcd(2,r_p)/(r_p(p+1)), since p is odd and the normal proof in horizontal_regular_square_lift_tail.md applies. Sum these duties with upward rounding at scale 10^15. No independence between primes needed.

| cutoff | even-n bound | odd-n bound |
|---:|---:|---:|
|100|0.001221001221004|0.001221001221004|
|1000|0.001730739487722|0.001621945216084|
|10000|0.001765350429942|0.001664405854054|
|100000|0.001770915447090|0.001669643768376|
|1000000|0.001771258943340|0.001670018428494|

These are limiting incidence upper bounds on each specified branch for the fixed finite prime range, not finite-index frequencies.

## 3. Stronger reciprocal-order bound applies directly to original branch

Adapt simultaneous_wieferich_order_sieve_rank_two_tail.md from S=Q-T to S=Q, where Q is a geometric sextic-zero point on J over K, [K:Q]=12. Q and P are independent by the same involution and nontorsion proof (Q-T nontorsion implies Q nontorsion). Their canonical heights and vanishing pairing are unchanged by the torsion shift. At every accessible good p>23 a degree-one completion contains the root lift (simple root, y unit), and Q reduces to an element of <P>. Thus the rank-two small-vector pigeonhole bound in that note applies unchanged: at a prime of order r, some nonzero pair 0<=a,b<=floor(sqrt(r)) after negation and conjugation gives aP+bQ reducing to O at a degree-one prime over p. The same denominator norm estimate gives A(Y,R) log Y < 3 R^2 for R>=300, where A counts accessible original p in (Y,2Y] of order <=R.

To delete orders <=300 for Y>=1m we actually reran the full all-prime modular order sieve with base (1-t:1) (rather than (2:1-t)). The primitive order part A_r of w_r is stripped of primes 2,3,23 and earlier divisor orders; r times Q's Kummer denominator is evaluated mod A_r in the sextic algebra. This change uses the same differential addition formula: scalar factor b for the numerator and a for the denominator when base is (a:b). The primitivity proof in the preceding note applies since Q is neither O nor a 2-torsion point on any geometric D-zero mod p>23. Thus accessible p of exact order r divides G_r=gcd(A_r,Norm(z_r)). The complete nonunit G_r list is

32:2113, 36:229, 39:83, 51:547, 72:4073, 84:149, 92:35657,
96:173, 136:1151, 156:2141, 163:307, 196:397, 202:1601,
220:2269, 227:467, 265:2063, 280:557, 288:541, 292:9281.

All 19 are squarefree by exhaustive trial-square division, largest 35657. Consequently there is NO accessible p>1m of order <=300 on the original branch, and no accessible P-Wieferich prime p>23 of such orders regardless of size. The rational log and height certificate in the preceding rank-two note was also replayed and passed. Applying its dyadic summation verbatim now gives for original accessible primes
  sum_{p>Y} 1/(p r_p) <= 20/(sqrt(Y) log Y), Y>=1m.
This is not a claim about all P-Wieferich primes.

## 4. A positive conditional mean through a moving cutoff

Fix 0<eta<1 and X_N=N(log N)^(1-eta). Let H_N^reg(n) contain all regular eligible-even factors for p<=X_N; write H_n=H_N^reg(n) H_N^esc(n). The escaping factor contains exceptional primes of ANY size and regular primes above X_N. All sign-density statements below use odd n<=N. For fixed Y>=1m, the upper prefix-density disagreement between H_N^reg and the fixed regular product through Y is at most
  24 sum_{p>Y accessible}1/(p r_p) <= 480/(sqrt(Y) log Y).
Indeed each regular prime contributes at most 12 square-hit classes mod p*r_p, count <=12(N/(p r_p)+1); division by the odd-index count introduces the factor two, and pi(X_N)=o(N). This is an actual uniform moderate-prime deletion, not an exchange of an infinite union with a density limit.

Together with Section 2 at Y=1m this proves
  limsup frequency_odd(H_N^reg=-1) <= 0.001670018428494 +480/(1000 log(10^6)) <0.0364136.
More importantly, the SAME bound holds conditionally on EVERY fixed real phase interval I of positive Haar measure, without a factor 1/measure(I). Proof: each fixed finite prime product is approximable in density by periodic digit truncations (fixed_prime_correction_convergence.md). These periodic functions have the same distribution on every fixed real interval by equidistribution on progressions. The moving-product approximation error tends to zero uniformly in the iterated prefix-density sense just proved; on any fixed I divide by its positive measure and let Y->infinity. Consequently the limiting conditional distribution of the moving product exists and agrees with the whole-odd-branch limiting distribution. In particular
  lim Mean_odd(H_N^reg | I) > 0.9271728.
This is a positive conditional bias for a substantial, explicitly identified component of the actual correction, not for the full omitted parity. The same phase-independence reasoning works jointly with any fixed finite-prime factors and on any fixed congruence progression; the numerical 0.0364136 bound is only asserted on real intervals of the entire odd branch, not arbitrary additional congruence restrictions. It extends the earlier translated relative-sign result to actual eligible-even corrections on the original branch.

## 5. Exact remaining burden

Write K_N(n)=L_n S_n H_N^esc(n), so W_n=U_n^geom H_N^reg(n) K_N(n), with U_n^geom=-sgn(F_n) on odd indices. If W eventually equals -1, then on any fixed positive-control real interval K_N=-H_N^reg eventually, and on any negative-control real interval K_N=H_N^reg eventually. Hence on every fixed interval with U^geom=+1 the required negative K_N density is >0.9635864, and on every fixed interval with U^geom=-1 it is <0.0364136. This produces a quantitative near-perfect phase compensation obligation on the raw split-prime parity plus exceptional/very-large square primes. It is NOT a proof that K_N cannot satisfy it. The same criterion follows without assuming eventual negativity: a violation of the required frequencies by a fixed positive margin forces positive original signs on positive upper density of the relevant interval. Alternatively include any fixed cutoff C^<=Y among the controlled factors; its product with the moving regular factor outside Y has phase-independent limit, so the omitted raw split/escaping-square product must have conditional negative-density sum exactly one on equal-Haar opposite-sign intervals under eventual negativity. This identifies precisely the factors requiring the strict <1 bound.

Reproduction: python code/verify/pr93_original_regular_even_bias.py (Python 3.10+, g++ C++17, SymPy for the inherited height certificate, assertions enabled). The scan, independent square-lift checks, adapted all-order sieve through 300 (about 80 s) and height certificate were executed as separate local components; the committed script assembles them with exact regression assertions. No new large rational factorization, no full CI, no independent human review. Original positive-sign infinitude, the raw split-prime parity and unbounded exceptional/very-large square tail are open.

[Two-sided interval test and sharper regular bound](opposite_interval_cutoff.md) improves the moving-shell constant from 480 to 78 and gives the sign-density consequence for either direction of the sum discrepancy.
