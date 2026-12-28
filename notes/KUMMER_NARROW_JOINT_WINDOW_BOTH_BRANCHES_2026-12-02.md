# Actual sextic joint-index window, both orbit branches, through 10^7

Executed exact replay, human review pending. This is a family-specific numerical investigation and elementary quotient reduction, NOT an asymptotic joint-support theorem, S2, weighted-tail or Problem H proof. PR83 untouched.

## Exact two-branch formulation

J:y^2=x^3-2x^2+2x, P=(1,1), T=(0,0), h=x^6-6x^5-15x^4+100x^3-189x^2+162x-54. For good p excluding 2,3,23, an eligible coordinate x satisfies h(x)=0, 2(1-x)x(2-x) is a nonzero square and x^3-2x^2+2x is a square. Both y signs give the same subgroup and branch-membership tests. Let G=J(F_p), N=|G|, d=ord(P), I=N/d, Q=G/<P>. Let j be the order of the class of an eligible U in Q. Then R=[G:<P,U>]=I/j. In particular every odd prime q|R divides I, so the existing complete eligible-prime table permits exhaustive screening without recomputing N for every prime.

The nP branch is accessible iff U belongs to <P>; the nP+T branch iff U-T belongs to <P>. Put H=<P,T>, e=[H:<P>] in {1,2}, I*=I/e. The union of the two branches is exactly U in H, since T has order 2. Define R*=[G:<P,T,U>]. The quotient map G/<P,U> -> G/<P,T,U> has kernel of order 1 or 2, so odd valuations of R and R* agree exactly, and odd valuations of I and I* agree. If U is accessible on either branch then R*=I*. This is the narrower two-branch obstruction that matters to the actual orbit; controlling its support does not require controlling every unrelated rank-two subgroup. For U accessible on the shifted branch only, j=2 and R=I/2; if accessible on nP, j=1 and R=I. j=2 alone does not imply shifted accessibility in a noncyclic quotient.

## Executed replay

Input: notes/data/pr92_active_order_eligible_primes_1e7.tsv, 131581 rows, columns p,d,k,N,nx. This is the archived exact C eligible-prime table crosschecked against the owner's Magma run, not a new independent recount of all N. See KUMMER_ACTIVE_ORDER_CROSSCHECK_2026-12-01.md and KUMMER_WEIGHTED_MOMENTS_NUMERICS_2026-12-01.md. The new script is code/verify/pr92_narrow_joint_window.js (commit 2a98a3417a28a57ee82111eeff9de350927b3db7). The actual scan function was executed in the connector-side JS environment before committing; archived JSON output notes/data/pr92_narrow_joint_window_output.json (commit a163ef21b3cbcc4a8d47eda3fa5af9d0004d1062). Node CLI wrapper provided for independent replay but not executed as a CLI here.

For each row factor I and retain odd prime factors q with q^4>p and q^2<p (strict exact power window). This gives 655 screened primes and 657 pairs. For these primes independently recompute all eligible x using gcd(h,x^p-x), deterministic finite-field splitting, square roots, and the eligibility predicate; verify count nx, verify exact order d of P by scalar multiplication and factor stripping. Use BSGS in <P> with exact point keys, then factor-strip j from I by testing [j/l]U in <P>; verify the resulting relative order. Determine R=I/j exactly and the two branch membership conditions independently. Check the archived nP count k at every screened prime. For cyclic q-primary cases (v_q(N)=1 or p!=1 mod q), also check equivalence q|R iff [N/q]U=O, since q|I implies [N/q]P=O. All 831 such candidate tests agree. No exceptional noncyclic q-primary pair was encountered. All operations on residues use exact safe integer Number arithmetic for p<=10^7; reductions after products and q^4<=p^2 on the retained q range stay below 2^53 (indeed q^4 for screened factors can be larger if q>sqrt p, but the comparison is exact as a boolean because such q^4 is then far above p; q^2<=I^2<=O(p^2) is safe). No primality or point-count recount of unscreened table rows is claimed.

## Results

Prime intervals up to 10^3, (10^3,10^4], (10^4,10^5], (10^5,10^6], (10^6,10^7]:
eligible [30,194,1674,13588,116095];
screened [1,5,29,121,499];
joint-index witness primes [1,2,1,0,8];
nP [1,1,1,0,1];
nP+T [0,0,0,0,7];
either [1,1,1,0,8].
No prime in the screened window is accessible on both branches with a witnessing coordinate. 12 (p,q,x) witnesses, 12 distinct primes, 11 accessible on either branch, 4 on nP and 7 on nP+T. The sole nonaccessible witness is p=1637,q=7,I=70,R=7. Every witness is of exact form R=cq with c=1 or 2. Largest witnessing q=421 at p=8961019, N=8963090,d=10645,I=842,R=421,x=3384150,y=3755752, accessible on shifted branch only. Complete witness coordinates are in JSON. This prime is an interior-window obstruction, not just a near-quarter endpoint. All 11 active witnesses have T not in <P> (otherwise their branch membership would agree), hence I*=I/2. Ten have I*=q; one (p=3417977,q=43,I=172) has I*=2q. This is exact finite evidence for prioritizing the actual family-specific isolated-prime case, even after joining branches.

## Scope and next proof target

The census does not show that the 11 active witnesses are all such primes globally, or that the density tends to zero. It shows that the obstruction cannot be removed by a universal algebraic exclusion for either branch. It also shows why studying only the nP branch's active table underestimates the combined problem: seven additional shifted-branch witnesses in the last decade. The exact necessary and sufficient active event is U in H, not simply local q-divisibility. The narrower unweighted support target is lim_{L->infty} limsup_X (# p<=X with some eligible U in H and an odd q>L dividing I*)/pi(X)=0; this would not by itself prove the broader joint-support target or weighted uniform integrability. The previously archived independence and full odd affine image explain why fixed-level eligibility/2-primary conditions alone cannot force absence of odd joint-index events; arithmetic estimates on actual orbit reductions are still necessary. No new asymptotic power boundary is claimed.
