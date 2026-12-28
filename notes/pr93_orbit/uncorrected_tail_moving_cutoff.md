# Uncorrected calibration: exact interval equality for its inert tail, also at growing cutoffs

PR93. AI-assisted: **Proof given, independent human review pending**. Continues opposite_interval_cutoff.md, original_regular_even_bias.md, and fixed_prime_correction_convergence.md. This concerns the genuine uncorrected control M_n from genuine_common_twist_transfer_square.md, and distinguishes its own prime product from the correction multiplying it. No all-prime original correction bound or root-sign infinitude claimed.

## 1. Distinguish two meanings of "tail of the uncorrected version"

On odd n, write G_n=W(M_n)=-sgn(F_n)=(-1)^{sum_{p=3 mod4} v_p(|F_n|)}, W_n=G_n C_n. The equality uses F_n=-1 mod4 and the exclusions at 2,3 (also 23 on odd n). Let I_+,I_- be any fixed positive-measure real intervals on which G is +1 and -1 respectively, e.g. those in opposite_interval_cutoff.md. The total negative real arc measure is ell=0.2038673129... .

The q test concerns C^{>Y}, not the prime factorization of G. If W is replaced by the exact uncorrected sign G, its relative correction is 1 and q_+=q_-=0 for every cutoff. If the known linear factor L_n=(-1)^[3|n] is retained as a model correction but is not absorbed in the controlled part, its negative conditional frequency on each real interval is 1/3, so q_++q_-=2/3<1, with no arithmetic hypothesis. If L is controlled, its residual is again 1.

The OTHER, nontrivial interpretation is the inert prime tail of the genuine control:
    B_Y^0(n)=(-1)^sum_{p<=Y,p=3 mod4} v_p(F_n),
    T_Y^0(n)=(-1)^sum_{p>Y,p=3 mod4} v_p(F_n).
Then G=B_Y^0 T_Y^0 exactly. Thus on I_+, T_Y^0=B_Y^0; on I_-, T_Y^0=-B_Y^0. For every fixed finite cutoff, B_Y^0 is approximable in density by periodic valuation truncations (same non-atomicity argument as fixed_prime_correction_convergence.md). By irrational rotation on every fixed congruence class, it has the same limiting negative frequency b_Y on both intervals. Consequently
    q_+^0=b_Y, q_-^0=1-b_Y,
    **q_+^0+q_-^0=1 for EVERY finite Y.**
This is an equality, not a strict bound, and is not a contradiction with the positive signs of G. The tail of a root-sign product and the tail of its relative correction are different objects.

Globally the negative density of T_Y^0 on odd indices is
    ell+(1-2ell)b_Y >= ell.
The same lower bound holds after restricting to any fixed odd congruence progression, with its own b_Y. In particular no fixed prime cutoff removes the inert tail even of this completely understood exact control. In contrast merely setting the relative correction equal to 1 solves the correction test tautologically. This uniformly quantifies the escaping ordinary-prime parity obstruction; compare the fixed-progression octic inert escape in nodal_arbitrary_inert_cutoff_escape.md.

## 2. Uniform digit truncation without excluding exceptional primes

The preceding interval equality can in fact be proved when the prime cutoff grows roughly logarithmically along specified prefixes. This also gives a moving-cutoff version of the original correction test itself.

For a real Y sufficiently large let j_p=ceil(2 log Y/log p) for p<=Y, p>=5, p!=23. Then Y²<=p^j_p< pY² (allow equality). At a good prime let r_p be ord(P mod p), d_p=v_p(z(r_p P))>=1, with z the formal parameter at O. Since P is nontorsion d_p is finite. There is NO regularity or non-Wieferich assumption on d_p. If h is a sextic hit class mod r_p, P_h=hP has finite integral x and a unit ordinate: D(1)=-54, D(+-i)=-8 and D is separable outside 2,3,23. All points P_{h+r_p k} near this reduction have the same properties. The formal logarithm is an isometry in the formal group at p>=5, so for different integers k,k'
    v_p(z([r_p(k-k')]P))=d_p+v_p(k-k').
The unit derivative of x along formal translation (2y, up to sign) and the unit derivative of D give
    v_p(D(t_{h+r_pk})-D(t_{h+r_pk'}))=d_p+v_p(k-k').
On this residue disc x and t are integral, so v_p(D(t_n))=v_p(F_n). Thus the set where v_p(F_n)>=d_p+j_p lies in at most one class of k mod p^j_p (possibly empty). There are <=12 hit classes h. Nonhits, including the pole chart, have v_p(F_n)=0.

Define each local valuation-dependent sign with a temporary +1 assignment on v_p(F_n)>=d_p+j_p, retaining its true value elsewhere. This truncated local sign is periodic mod r_p p^j_p: on hit classes valuations below threshold agree under that translation, as do eligibility and the threshold condition. This works both for the inert parity factor (-1)^v_p(F_n) and for the actual local correction factor in C, because eligibility depends only on the reduction and distinct-prime count. Underlying prime values may be enormous; the modulus does not depend on d_p.

For every subcutoff Z<=Y use these same digit depths (set by Y). All truncated finite products then have a common even period
    M_Y=2*lcm_{5<=p<=Y, p!=23} (r_p p^j_p).
The number of odd indices n<=N where any such product differs from its true finite product is at most
    12 sum_{5<=p<=Y,p!=23} (N/(r_p p^j_p)+1).
After division by the number of odd indices this is at most
    24*pi(Y)/Y²+24*pi(Y)/N
(up to an immaterial rounding convention). This is uniform over every subcutoff and does not sum an infinite union.

By Hasse r_p<3p, and j_p log p<=2 log Y+log p. The elementary Chebyshev estimate theta(Y)<=2Y for large Y (e.g. the central-binomial recursion in opposite_interval_cutoff.md) gives pi(Y) log Y<=2theta(Y)+sqrt(Y) log Y<=5Y for large Y. Hence
    log M_Y <= log2+2 theta(Y)+(2 log Y+log3)*pi(Y) <=16Y
for sufficiently large Y. All bounds concern the common modulus even if some factors have shorter actual periods.

## 3. Growing-cutoff equidistribution via continued fractions

Let omega be the normalized real rotation of P, irrational. Let Q_N be the largest continued-fraction convergent denominator of omega not exceeding sqrt(N); Q_N->infinity. Put Y_N=floor(log(Q_N)/50) for sufficiently large N. At prefixes N=q_j² with q_j an increasing sequence of convergent denominators this grows as (log N)/100. At all other prefixes this particular adaptive cutoff may grow more slowly.

The common modulus M=M_{Y_N} satisfies M<=Q_N^.32 (for all large N), hence for any fixed nonzero integer Fourier frequency a, |a| M<Q_N. The best-approximation property of convergents gives
    ||a M omega|| >= ||q_{j-1} omega|| > 1/(q_j+q_{j-1}) >=1/(2 Q_N),
where q_j=Q_N. The normalized geometric exponential sum along every residue class modulo M among n<=N is O(M Q_N/N)=o(1) for each fixed a, uniformly in that residue. Since M is even, odd residue classes remain odd. Approximation of fixed interval indicators by trigonometric polynomials (or the discrepancy inequality) now gives uniform equidistribution on each such class. Consequently for ANY bounded M-periodic sign product its negative frequency on a fixed real interval equals its negative frequency in the entire odd prefix up to o(1), uniformly in the product. The replacement error from Section 2 tends to zero, even conditionally on a fixed positive-measure real interval (divide by its measure).

Thus for every cutoff Z<=Y_N, including Z=Y_N itself, the inert finite product B_Z^0 and the actual finite correction C^{<=Z} have negative frequencies differing between the opposite intervals by o(1), uniformly. For the literal uncorrected inert tail this proves
    **q_+^0(N;Z)+q_-^0(N;Z)=1+o(1) uniformly in Z<=Y_N.**
Its global negative frequency remains >=ell-o(1) uniformly. Hence on an asymptotically positive fraction of indices there is an inert odd-valuation prime above a prime cutoff tending to infinity, even when the reference sign is explicitly known. Along N=q_j² the moving cutoff is logarithmic.

## 4. What transfers to the original problem

For the actual correction C use T_{Z,N}=C/C^{<=Z} and B=C^{<=Z}, for ANY moving Z(N)<=Y_N. The previous opposite-interval two-sided proof uses only the difference of controlled negative frequencies being o(1), now proved uniformly even at a growing cutoff. For intervals of equal positive measure ell' with opposite G and empirical tail negative frequencies q_+(N),q_-(N), it yields
    Pr_N(W=sigma) >= ell' * |1-q_+(N)-q_-(N)|-o(1)
for either sign sigma. A common-prefix strict gap below or above 1 on an unbounded subsequence therefore suffices for infinitely many signs. This is a genuine extension of the finite-cutoff criterion, but still does NOT prove such a discrepancy for the full original arithmetic correction. No uniform tail smallness follows from finite-product equidistribution.

The auxiliary comparison M_n is useful precisely because its prime tail is controlled by a real geometric identity. The above equality shows why ordinary-prime tail parity cannot in general be assumed to decay merely by increasing a prime cutoff. The object to control in the actual problem is the relative correction (symmetric difference of the two prime populations), not the inert prime population alone.

Proof given, independent human review pending. No new factorization or estimate of the actual q sum is claimed. All new arguments use standard formal-group valuation isometry and elementary continued-fraction/rotation bounds; no assumption about distribution of large actual prime divisors.
