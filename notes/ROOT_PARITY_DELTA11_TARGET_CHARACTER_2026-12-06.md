# Delta11: remaining character isolated; exact dihedral obstruction test (2026-12-06)

AI-authored deduction, executed K-side Python arithmetic, independent mathematical review pending. Continues ROOT_PARITY_DELTA_FREQUENCY_EXTENSION_2026-12-06.md. No decision of delta11 yet. The two larger factors of 10P+T already have rigorous Pocklington certificates; only the 88-digit factor of 11P+T is still a probable prime in the present calculation.

At translated n=11,
 t=-18451786408106133183649/41916048174422594852689,
 b=41916048174422594852689*theta+18451786408106133183649.
 Norm(b)=-36717718930088176556927103866650879391873096228652203430163657128764643002253303199291554162168651007678038056044893065564413023586756374.
The previously computed K genus-character space has dimension 3, with class rank 2 and ramified-prime evaluation rank 2; split ramified primes supply rank 1. Conditional on rigorous primality of all factors, C_A=C2^2 and delta11 in {0,1}.

Recomputed exact S-principal generators and exceptional localization kernel in Python; tracked squareclass masks relative to the original S-unit and prime generator basis, then enumerated all seven nonzero combinations. There are two representatives differing by b for the sole nontrivial class character annihilating the split-prime rows. Choose the smaller coefficient representative, mask 46113:
 a=(1468804949080*theta^5+1588985163496*theta^4+1146789025894*theta^3+1240621425022*theta^2+47718240922*theta+51622652002)/9.
 Norm(a)=-5587401938290877791350412912529043505764189696.
 Its good norm part is 37157059*181611589*17257011513996899591. All exceptional local tests and positive-real splitting conditions pass.

p | v(a) | ramified Artin bit | split in M
491 | 0 | 0 | yes
37157059 | 1 | 0 | yes
181611589 | 1 | 1 | no
3389375653 | 0 | 0 | no
17257011513996899591 | 1 | 0 | yes
3508570895328349628798327471834055168176634467861009858298270589846759855273072797046367 | 0 | 1 | no

Thus (a,a*b) is nonzero over K, with two nonzero invariants, but both disappear on restriction to M. The conic x^2-a*y^2=a*b is soluble over M. This is conditional on the outstanding primality certificate; no explicit conic point has been computed. The same exhaustive dihedral twist criterion as for delta8 decides whether this specific character lifts to C4. The annihilator of the known order-two norm images has dimension at most one, so a successful quartic lift proves delta11=1; a certified inconsistent affine system proves delta11=0. The other independent target character cannot lift because a strong ambiguous split prime detects it.

The good valuations of a and b are 0 or 1 and v(a)<=v(b) outside S. The three split and three inert support primes give nine free good prime ideals over M, hence the reduced twist space has dimension 16+9=25, independent of conic denominators. The homogeneous kernel has dimension r2(C_B)+1; the same matrix therefore also computes r2(C_B). If the test gives delta11=0 the norm sequence splits since C_A is elementary, and r2(R)=r2(C_B)-2. If delta11=1 it is nonsplit and r2(R)=r2(C_B)-1. No root-number distribution conclusion follows.

Standalone Magma script relative_delta11_quartic.m prepared from successful delta8 V3, with rigorous primality, target K rank and ramified matrix checks, checkpointed conic solve, exact reduced twist test and fail-closed driver. It is not executed in Magma. The owner can preserve SavedX/SavedY for restart; a timeout is inconclusive. No new frequency count: 20 confirmed zero among 21 sampled members, one unresolved. Main and PR83 unchanged.
