# Common-field norm translation without equality of values (2026-12-08)

AI-authored deduction, independent review pending. Owner asks whether the constant negative root-number control can be related to the original orbit by norm translation, not equality of values, with infinitely many sign reversals. Continues CONSTANT_ROOT_NUMBER_SHARED_ORBIT, REVERSE_DISCRIMINANT_VARIABLE_QUADRATIC_NORM, COMPOSED_REVERSE_NORM_FIELDS, ROOT_PARITY_CENTRE_NORM_INTERSECTION, ROOT_PARITY_ACTUAL_NORM_MAGNITUDES and ROOT_PARITY_RESIDUAL_NORM_FILTRATION. No H proof.

## 1. Exact common-field bridge

For primitive t=u/v set G=1323u^6+38416v^6, xi=7(28v^3+3u^3 sqrt(-3)). In L=Q(sqrt(-3)), Norm(xi)=G. The control has W^-=-1 by the archived published theorem. Let E=N1*N2*N3 denote the positive squarefree product of distinct eligible rational primes of the original family, not the full signed sextic. A precise non-equality notion of norm translation is existence of eta in L^* such that Norm(eta)=E, or equivalently rho in L^* with Norm(rho)=E/G, eta=rho*xi. Since G is already a norm, these are equivalent to E being a norm. E is prime to 6 and 23, and squarefree. Hence E is a norm iff every p|E is 1 mod3. Necessity: inert prime valuations in rational norms are even. Sufficiency: the Eisenstein integer ring is Euclidean, so every rational split prime is an absolute element norm, and multiplication realizes E (E=1 trivially). Norm membership of E is also equivalent to membership of each Ni because their supports are pairwise disjoint and squarefree. The ratio need not be integral; insisting on integral multiplier norm imposes divisibility and would be much more restrictive. A norm ratio is not a root-number ratio: all values are positive, while the specialized curves have distinct reduction types.

Exact BigInt replay against main:data/factorizations.json and notes/data/root_parity_norm_values.csv, using p mod3 and archived primalities:
nP: common-field bridge holds at 3,6,9 of 9 complete rows. W=+1 at 6,9; W=-1 at 3.
nP+T: holds at 2,3,4,5,8 of 10 complete rows. W=+1 only at 2 of those five.
At 7P, W=+1 but the bridge fails (eligible inert prime 1504836637469463028067). Hence the bridge neither implies nor is necessary for root reversal.
At 9P, E=1, eta=1, rho=1/xi. The full sextic has odd inert primes (599,27269502419,949422469729513196700385704989772978754361), so this bridge concerns reduced eligible support only; |F|/G is not an L-norm there.
At 6P, E=6907*42860533277935211047396357, and
6907=80²+3*13²,
42860533277935211047396357=6530453443547²+3*266902666154².
Thus eta=(80+13 sqrt(-3))(6530453443547+266902666154 sqrt(-3)), rho=eta/xi is a nontrivial exact norm translation at a known positive root specialization. At 3P, 307=8²+3*9² gives a counterexample to any claim that existence of this norm translation forces reversal. Representations computed in container SymPy sqrt_mod and integer Euclidean/Cornacchia loop and checked by integer equality. No new primality certificate.

## 2. Fixed multiplicative translation is finite even without equal values

Let F=u^6-30u^4v²-24u²v^4-v^6. E| |F|. The two homogeneous polynomials F and G are coprime over Q. Exact SymPy resultant in t:
Res(D(t),1323t^6+38416)=7^12*101^4*46838347²=3159840016625933533880589969980809.
For primitive (u,v), gcd(F,G) divides this integer. Proof: if p|v then F is a p-unit; otherwise the resultant Bezout identity evaluated at t=u/v in Z_p bounds the minimum valuation of F and G. This also proves a uniform gcd bound for E and G. If E/G is a fixed positive rational c=a/b in lowest terms, write E=a k, G=b k, then k=gcd(E,G) divides the resultant. Hence G<=b*resultant, bounding |u| and |v|, so only finitely many rational t and orbit indices. The same holds for a finite set of ratios. In particular a fixed rho in L^* or finite set of norm multipliers cannot give infinitely many norm translations even if equality E=G is relaxed. This is a distinct elementary resultant obstruction, not a Faltings assertion about all variable translations. G grows along the non-torsion orbit in the sense that only finitely many indices have bounded G.

## 3. Variable translation and remaining obstruction

For an unrestricted varying rho_n, no fixed-ratio finiteness theorem applies. Its existence requires the split-support criterion above, and W^-/W=-1 precisely when f_n*(-1)^omega(E)=+1. The norm property itself cannot enforce the latter: one can multiply a squarefree split-supported norm by a fresh split prime, preserving norm membership and flipping the distinct-prime parity. This is a general-domain obstruction, not an orbit-level no-go. One can always split E=E_split E_inert by p mod3; E_split/G is an L-norm at every index. But this automatic translation has no independent sign information and leaves both prime-count parities. A meaningful infinite reversal theorem would require an additional arithmetic constraint on the actual orbit, such as unbounded occurrences of E_inert=1 and even omega(E_split) on the original branch, or the earlier residual norm criterion. Neither is proved, and the split-only restriction is not necessary for H. No assertion that the earlier finite center-plus-element-norm intersection concerns these variable norm ratios. Main and PR83 unchanged.
