# Prime-counting-scale target H_pi and oriented reversal-pair criterion (2026-12-07)

AI-authored deduction, independent human review pending. Owner proposes making the prime-counting-scale positive-root count the research target. Continues TORUS_HYBRID_DIRECT_PROBLEM_H_BRIDGE_2026-12-07. No new arithmetic execution or proof of H or H_pi.

## 1. Target and logical strength

Let P_W(N)=#{1<=n<=N: W(E_(t_n))=+1} on the original nP branch. Define
 H_pi: limsup_(N->infinity) (log N/N) P_W(N)>0.
By the prime number theorem this is equivalent to P_W(N)>=c*pi(N) for some fixed c>0 along an unbounded sequence of N. It implies H, but H alone permits arbitrarily sparse positive indices and does not imply H_pi by logic. A positive liminf would be a stronger all-sufficiently-large-windows result and is not the initial target. The failure of H_pi means P_W(N)=o(N/log N); this includes both H^- and the possibility that H holds but its positive indices are too sparse for this quantitative target.

## 2. Exact reduction to oriented endpoint averages

The preceding hybrid theorem supplies m_N>>N/log N disjoint pairs of indices in [1,N] on which W_hyb,N reverses, with W=W_hyb,N D_N. Here D_N is the combined actual rough-order support/baseline and far rare sign. These objects and the shift depend on N. Orient each pair (a,b) so W_hyb,N(a)=+1 and W_hyb,N(b)=-1; the orientation need not be chronological. Let P_N^+,P_N^- be the respective endpoint sets of these pairs, both of size m_N. Define
 mu_+(N)= (1/m_N) sum_(a in P_N^+) D_N(a),
 mu_-(N)= (1/m_N) sum_(b in P_N^-) D_N(b).
The exact count of positive full root numbers among the 2m_N endpoints is
 m_N + (1/2) sum_(pairs (a,b)) (D_N(a)-D_N(b))
 = m_N [1+(mu_+(N)-mu_-(N))/2].
It is nonnegative and at most P_W(N). Therefore a sufficient estimate for H_pi is
 limsup_(N->infinity) [mu_+(N)-mu_-(N)] > -2.
Equivalently along infinitely many N a fixed positive proportion of at least one oriented endpoint set has the favorable tail sign (+ at P_N^+, or - at P_N^-). There is no need to bound the total number of omitted prime witnesses, and no joint independence assumption is made. The condition uses actual tail parity with all cancellations retained. It is sufficient, not necessary for H_pi since other indices may give positive full root numbers.

## 3. Unoriented sufficient criterion and exact obstruction

For each pair, if D_N(a)=D_N(b), exactly one endpoint has W=+1. If (D_N(a),D_N(b))=(+1,-1), both have W=+1; if (-1,+1), neither does. Hence
 P_W(N) >= (m_N/2) [1+(1/m_N) sum_(pairs) D_N(a)D_N(b)].
A sufficient estimate is limsup_N (1/m_N)sum D_N(a)D_N(b)>-1. The oriented criterion in section 2 is at least as flexible for the same pairs; even perfect tail reversal is allowed if a positive proportion has the favorable orientation.

Conversely failure of H_pi forces P_W(N)/m_N=o(1). From the exact count it follows that mu_+(N)=-1+o(1) and mu_-(N)=1-o(1), and that all but o(m_N) of the pairs have (D_N(a),D_N(b))=(-1,+1). This is a necessary condition for failure of the quantitative target, not just for H^-. It forces asymptotically perfect antisynchronization with the known hybrid sign on these oriented endpoints. The statements do not require density or convergence of D_N outside the chosen endpoint sets. All asymptotics use the same moving-window hybrid construction and a uniform lower bound m_N>>N/log N.

## 4. Research implication

Prioritize a fixed gap from perfect adverse orientation on the existing disjoint reversal pairs, or one of the two marginal endpoint estimates. This would give the prime-counting-scale bound directly for the true global root numbers, without separately proving eventual nonneutrality of K or sparsity of all the far-prime witnesses. It is not claimed that any such bound has been proved: the rough-order support sign may compensate using primes of valuation one as well as even-valuation masks and rare hits. No new external input, no main or PR83 change.
