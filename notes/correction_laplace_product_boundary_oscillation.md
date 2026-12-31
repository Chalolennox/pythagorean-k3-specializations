# Correction Laplace product and conditional boundary oscillation at s=1

2026-12-21. Exact conditional result, independent review pending. Continues matched_control_irrational_fourier_target.md and horizontal_correction_support_unbounded_dichotomy.md. No assertion of exclusion of eventual negativity.

For original nP, K_n=A_n triangle I_n and C_n=(-1)^|K_n|, W_n=g_n*C_n with g_n=(-1)^n sign(F_n). Define the finite entire function
    L_n(s)=prod_{p in K_n}(1-2 exp(-p(s-1))).
Then L_n(1)=C_n exactly and L_n(s)->1 as real s->+infty. Each p supplies a distinct simple real zero s_p=1+log(2)/p, and the sign flips there. The exponential in p is a deliberately chosen Laplace damping, not a claimed canonical L-function; it ensures convergence for any possible infinite prime population on Re(s)>1 (unlike a naive p^(1-s) damping).

For ANY subset S of the primes >=5, L_S(s)=prod_{p in S}(1-2 exp(-p(s-1))) converges locally uniformly on Re(s)>1, because sum_p 2 exp(-p delta)<infty for every delta>0. If S infinite, its simple real zeros 1+log(2)/p accumulate at 1, and sign(L_S(s)) flips at every such zero. Thus the normalized real phase L_S(s)/|L_S(s)| takes both + and - infinitely often as s decreases to 1, avoiding zeros. No nonzero continuous or holomorphic extension to 1 is possible. Magnitude may nevertheless tend to zero; no positive limsup of |L_S| is claimed.

## Conditional diagonal construction on the actual orbit
Assume W_n eventually equals a fixed w in {+1,-1}. Start with any nonempty regular arithmetic progression and refine to even step. On every refined progression both signs of g_n occur with positive relative density by irrational real rotation and the nontrivial real sextic boundary. Since C_n=w*g_n for all late n, both signs of C_n occur there. For any finite set of primes, membership bits in K_n are locally constant at regular actual orbit points; freeze them by p-adic arithmetic returns.

Construct nested nonempty APs recursively. At stage j freeze membership of the first j rational primes >=5 and retain all previously frozen membership conditions. If S_j is the finite set of primes whose bits are frozen, their sign product c_j is constant. Choose a sufficiently late point on the current AP with C_n=-c_j (possible since C takes both signs on that AP). There is then an odd number of K_n primes outside S_j, hence at least one fresh prime. Freeze one of them to belong to K_n by another return progression. This yields at least one new permanently included prime at each stage, as well as a decision eventually for every fixed prime.

After stage j, choose two arbitrarily late, increasing actual indices n_j^+ and n_j^- in the resulting AP with C=+1 and C=-1 respectively. As j increases, both sequences of membership indicators converge pointwise to the same subset S, and S is infinite. For every compact set on Re(s)>1, the functions L_(n_j^+) and L_(n_j^-) both converge uniformly to L_S(s). Proof: for Re(s)>=1+delta the tail products have uniform bound exp(sum_p 2exp(-p delta)) and the difference of two such products agreeing at the first j primes is bounded by exp(sum_p 2exp(-p delta))*sum_{p>p_j}2exp(-p delta), which tends to 0. This applies independently of unbounded values of F_n or cutoffs.

Yet at the critical point itself L_(n_j^+)(1)=+1, L_(n_j^-)(1)=-1 for all j. Thus
    both interior analytic limits agree,
    their exact critical-point values are opposite,
    the common interior limit has infinitely many real sign-changing zeros approaching 1.
This is a precise conditional boundary oscillation model for the actual correction. It strengthens the pointwise prime-cutoff observation to a common analytic limiting function with two incompatible boundary-value sequences. A proof of boundary-regular convergence at 1 on all such locally frozen orbit sequences would exclude eventual constancy. But interior convergence alone does NOT imply boundary convergence: oscillation and opposite endpoint values are consistent with a boundary singularity or a layer of nonuniform convergence. No contradiction or proof of such regularity is asserted.

Even without assuming eventual constancy, the finite-product representation is exact. Infinite S case is an abstract analytic statement; existence of the two prescribed orbit subsequences here is conditional on eventual constancy of W. The construction does not claim that every possible diagonal limit is infinite or exhibits both boundary phases.
