# Universal local Kummer majorant degree-cost barrier

Proof given, human review pending. Extends KUMMER_RELATIVE_CHARACTER_COST_2026-11-29.md. No new arithmetic cutoff claimed.

## Proposition
Let q be an odd prime, V=F_q², G=(V direct sum V) semidirect H, with SL2(F_q) <= H <= GL2(F_q) and full translations N=V direct sum V. Let f be a nonnegative class function majorizing the indicator of b notin (g-I)V+<a>, for (g,a,b) in G. If E_G f <= K/q² with K independent of q, then L(f)=sum_rho |c_rho| dim rho >= q-O_K(1), where c_rho are its irreducible character coefficients. More generally E f <= K q^(-1-eta), eta>0, implies L(f)>=(q+1)(1-O_K(q^-eta)).

## Proof
Let f0(g)=E_{a,b} f(g,a,b), the projection onto irreducibles trivial on N. Put f1=f-f0. The stratum S of g with rank(g-I)=1 has proportion comparable to 1/q uniformly in H: H is the inverse image of a determinant subgroup D; for determinant 1 there are q²-1 nonidentity unipotents, and for each d!=1 in D there is one conjugacy class of diag(1,d) of size q(q+1). Thus |S|/|H| is between 1/q and 1/(q-1), using |H|=|D|q(q²-1). By nonnegativity and the mean bound some g in S has f0(g)<=K/q (or K q^-eta). For this g choose a in (g-I)V and b outside it. The obstruction occurs, so f1(g,a,b)>=1-f0(g).

By Clifford theory each irreducible rho nontrivial on N restricts to equal-multiplicity character spaces indexed by one H-orbit in the dual of N. Identify a character with a pair of covectors (lambda,mu). For rank-one pairs, the orbit has q²-1 elements, since SL2 is transitive on nonzero covectors; at most q-1 are fixed by g in S. For rank-two pairs no character is fixed by g in S, since two independent fixed covectors imply g=I. In the trace of rho(g,a,b) only fixed character spaces contribute, each trace bounded by its dimension (unitarity of finite group representations). Consequently |chi_rho(g,a,b)| <= dim rho/(q+1). Applying this to f1 yields
1-f0(g) <= |f1(g,a,b)| <= L(f1)/(q+1) <= L(f)/(q+1)
whenever the left side is positive. Hence L(f)>=(q+1)(1-K/q), or (q+1)(1-K q^-eta). QED.

## Sharp order and scope
The existing ordinary majorant F_q=C_q/(q-1) majorizes the relative event, has mean 1/[q(q-1)] and L(F_q)=q+1. Thus the order q, and leading constant 1 in the lower bound, are asymptotically sharp. The direct relative majorant R_q has L(R_q)=2q-2/q. Any nonnegative local majorant of the full q-primary relative obstruction also majorizes this first-level event if expressed at level q; the proposition itself concerns functions on G at level q only. It does not assert a lower bound for arbitrary higher-level or joint-level majorants, signed sieve combinations, conductor-weighted norms, or analytic cancellation. The bound obstructs improving the degree-weighted termwise explicit-formula error merely by replacing the local majorant. It does not prove that actual prime errors are large or that X^(1/4) is an absolute cutoff.

Next investigate arithmetic analytic input, including ramification/conductor structure, while noting that archimedean degree terms remain even if finite conductor is small. No independent Magma replay performed; proof is algebraic. No Problem H conclusion.
