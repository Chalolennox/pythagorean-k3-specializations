# Full rational unit circle: infinite norm translations by the congruent-number-6 curve (2026-12-08)

AI-authored deduction, independent review pending. Continues ROOT_PARITY_MULTINORM_SQUAREFREE_RATIO_FINITENESS and ROOT_PARITY_QUADRIC_PRIMITIVE_MULTINORM. The original norm-only recurrence remains open. The larger rational unit circle admits an explicit infinite family with automatic translation.

## 1. Correct full-circle norm field

For any primitive rational t=u/v, v>0, let A_circle=(1-t²)/(1+t²), B_circle=2t/(1+t²), D=t^6-30t^4-24t²-1, F=v^6 D, F*=|F| with all factors 2,3,23 removed. Good means p>=5, p!=23. At a good sextic hit, v, t, 1-t², 1+t² are p-units, by the D evaluations at the excluded residues. Eligibility is chi_gamma=(gamma/p), gamma=2t(1-t²), without using orbit descent. The forbidden class for common-field norm translation is chi_-3=-1, chi_gamma=+1. Equivalently both chi_-3 and chi_d are -1 for d=-3gamma=-6t(1-t²). Thus the full-circle analogue of the second integer radicand is d_full=-6uv(v²-u²)=v^4*d, not 2u. The earlier simplification d=2t at the sextic primes uses the original orbit; 2u cannot generally be substituted on the larger circle. On the original orbit v is square and chi_(3(t²-1))=+1 at a hit, so the local good-prime tests agree. The reduced eligible norm M is the product of good eligible primes, as before. It is an element norm from Q(sqrt(-3)) iff every such prime is 1 mod3 (squarefree support and Eisenstein Euclidean norm). No sign condition.

## 2. An infinite algebraic law outside the original orbit

Impose gamma(t)=-3w², with w!=0. Equivalently A_circle B_circle=-3(w/(1+t²))². Since gamma is a unit at every good sextic hit, so is w. Hence chi_gamma=chi_-3 there, and every eligible prime is split in the constant field. Thus M/G is a norm, for the same negative control G from the earlier notes. No prime-factorization computation is needed to certify this implication.

The law is equivalent to (3w)²=6t(t²-1). Put x=6t, y=18w. Then y²=x³-36x, the congruent-number curve for 6. The rational point R=(-3,9) is of infinite order: 2R=(25/4,-35/8), not integral, contrary to Nagell-Lutz if R were torsion. All nonzero multiples have nonzero y (otherwise torsion). The t coordinates of positive multiples are distinct since x identifies only opposite points. Therefore infinitely many rational circle parameters satisfy the law. This is an independent elliptic orbit, not our original J orbit. It also gives an integral split quadratic algebra: d_full=(3wv²)²=s², s a nonzero integer since d_full is an integer rational square.

## 3. Full primitive integer witnesses, no factorization

Let X=F* (or X=2^eps F* for either eps). For s=abs(3wv²), choose
 A=1, B=0, C=s(X+1), E=X-1, k=2s.
Then (A²+3B²)(C²-d_full E²)=X k² by a difference-of-squares identity. Since every good p|F* is prime to 2s, C and E are nonzero mod p and k is a unit. Thus all three support-primitivity conditions hold. Dividing C,E,k by their common gcd preserves identity and primitivity. This proves infinitely many explicit solutions of the CORRECTED full-circle integer equation, not of the original formula with radicand 2u at arbitrary t. Here the second quadratic algebra is split rather than a genuine quadratic field; this is a sufficient construction, not a general equivalence for every t with exceptional local places. It yields a genuine norm translation of the reduced eligible product into the fixed field, even though the full second algebra is split. In the trivial excluded D=0 case no support argument is needed; D has no rational roots.

Actual container Python Fraction arithmetic, exact elliptic addition, isqrt and gcd replay for first four positive multiples of R. Factorint used only on first two F*. All gamma identities, s² identities, full primitive integer equations and gcds PASS. Rows:
m | t | w | s | F*
1 | -1/2 | 1/2 | 6 | 7
2 | 25/24 | -35/144 | 420 | 11673602351
3 | -529/2738 | -35673/101306 | 7919406 | 30235053112133498741
4 | 1442401/117600 | 1726556399/49392000 | 1450307375160 | 7200227466112124925097913468082254401
At m1 reduced (C,E,k)=(8,1,2), d_full=36, identity 8²-36=7*2². At m2 reduced (C,E,k)=(490291298784,1167360235,84). No factorization of m3,m4. No claim of new primality proof for m2 beyond SymPy factorint.

## 4. Finite intersection with the original orbit

Our J is y_J²=(1-t)(1+t²). Adding W²=6t(t²-1) gives a quadratic cover of J, branched precisely at the two points above t=0 and two points above t=-1 (simple zeros), with even orders at t=1 (the ramified point T) and O (pole of t of order two). Thus the cover is geometrically connected, has four simple geometric branch points, and by Riemann-Hurwitz has genus 3. Faltings gives finitely many rational points on its smooth projective normalization, hence finitely many nondegenerate common rational t and original indices. No effective bound and no claim intersection is empty. The existence of this explicit family proves the full-circle version is strictly easier in the sense of admitting a direct infinite construction, but does not prove finiteness of all translations on the original orbit. More general support-dependent allocations not requiring the global gamma squareclass remain possible there. No assertion of root-number reversal or root-number distribution.

Main and PR83 unchanged.
