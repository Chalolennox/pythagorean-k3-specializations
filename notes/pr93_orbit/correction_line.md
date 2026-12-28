# Removing a persistent correction line and alternating between two real arcs

PR #93. AI-assisted with ChatGPT. Proof given, independent human review pending. See the [finite verifier](../../code/verify/pr93_orbit/verify_correction_line.py). This gives a simultaneous descent at 7P and a conditional growth theorem. Infinitely many successful descents remain open.

## A single normalization on both arcs

Use the [common correction space](uncorrected_companion_rotations.md)
$$
Y_n=X_n\oplus B_n,\qquad \widetilde Z_n=Z_n\oplus B_n,\qquad
B_n=V_1(-D_n)\oplus V_{N_n}(D_n)\oplus V_{N_n}(-D_n).
$$
Here X and Z encode the corrected signs W and V. Let $G_n=(-1)^n\operatorname{sgn}F_n$ be the uncorrected original sign. Take
$$
n\equiv7\bmod1239430,\qquad
I_+=(-3,-2),\qquad I_-=(-13,-12),
$$
where the intervals refer to $t_n=1-x(nP)$. Each interval recurs on every subprogression by real equidistribution. On both, $d(t)>0$ since $|B(t)/A(t)|<2$ in the [twist formula](companion_cubic.md). Thus $R_n=+1$ by the [odd-index transfer](../original_orbit_nodal_transfer_density.md). The sextic is negative on $I_+$ and positive on $I_-$, so the two control signs are both positive on $I_+$ and both negative on $I_-$.

At $p=2479847$ the verifier gives $\operatorname{ord}_p(P)=1239430$, $t_7=1677467\bmod p$, with $F(t_7)=0$ modulo p and
$$
-2t_7(1-t_7^2)=394690^2\bmod p.
$$
Thus a distinguished line L in the first, reflected summand of B persists throughout the progression. It has generator with residue $394690v_n^2\bmod p$ lifted simply at p, zero elsewhere. This prime gives no original direction. No assumption of squarefreeness is needed.

On $I_+$ keep B unchanged. On $I_-$ set the L-coordinate to zero in B, keeping every other coordinate. Call the result $B_n^\circ$. Both spaces
$$
X_n\oplus B_n^\circ,\qquad Z_n\oplus B_n^\circ
$$
now have even dimension everywhere on these two return sets. On $I_-$ these are codimension-one subspaces of the controls, not the full uncorrected spaces. Apply [reverse transfer](reverse_transfer.md) with kernel $B_n^\circ$ to either. A given whole rotation can be transferred by a suitable lift precisely when this kernel has even dimension. Equivalently
$$
W_n=V_n=(-1)^{\dim B_n^\circ}.
$$
The removal is possible before computing the remaining parity. It changes which parity of B suffices on the second arc.

## Nontrivial descent at 7P

Here $t_7=-1471207920/119924401\in I_-$. The three reflected primes are $2479847,6272027,346414885467478394713$. The modulus is squarefree. Removing L leaves the last two directions in B. Write x for the two original coordinates, b for these two remaining reflected coordinates and h for the four extra [companion coordinates](vector_transfer.md) (empty on the original). Let T rotate successive pairs by $(r,s)\mapsto(-s,r)$.

On the reduced controls take
$$
J(x,h,b)=(b,Th,-x),\qquad S(x,h)=(x,h,Tx).
$$
Then $J^2=-I$ and $JS(x,h)=S(Tx,Th)$. Projection of the new copy therefore recovers the corrected action, even though the zero-padded copy loses x under projection after J. The verifier checks the directions and the identities on all 81 and 6561 reduced control vectors, with 9 and 729 corrected vectors respectively.

## What eventual failure would require

Suppose only finitely many indices in the displayed progression visiting either interval have $W_n=V_n=+1$. All sufficiently late visits then have $W_n=V_n=-1$.

**Claim.** In every subprogression, on each interval, arbitrarily many distinct primes can then be forced to contribute to B simultaneously, outside any finite exclusion. In fact an alternating chain of visits can be selected so each successive step retains every prime power in the previous sextic, gains an odd number of correction dimensions and gains at least two distinct new primes. The newly added primes can exceed any bound specified before that step. Each finite stage persists on a further subprogression.

**Proof.** Start with any sufficiently late visit. Freeze its full sextic support, any exclusions and any primes up to the chosen bound. Also fix the index modulo 6. For a prime with exponent e this uses congruence of the point to precision $p^{e+1}$, as in the [return argument](unit_return_arc.md). At a nondivisor keep it a nondivisor. At a divisor, monicity makes t integral locally and the normalized original coefficient $D_n/v_n^4=2t_n(1-t_n^2)$ has fixed reduction. The local X dimension and the reflected dimension remain unchanged. For the two lifted terms at even depth, the coefficients involve $N_n/p^e$. Passing between real signs can exchange the two terms. Their **sum** stays fixed, because the change of $v_n^6$ is a square unit and the sign merely interchanges the two coefficients. Equivalently label the two lifted terms by the signed sextic before comparing them.

Choose a later visit to the opposite interval in the refined progression. Write $N_{\rm new}=N_{\rm old}Q$ with Q coprime to the old modulus. The old B dimension contributions remain fixed. The whole B parity flips since the corrected sign stays negative and G flips. Thus the new primes contribute an odd number of dimensions to B. The new X dimension is even in the sense that its **increment** is even.

Moreover $Q\equiv3\bmod4$ by the change of G, and
$$
\left(\frac{D_{\rm new}}{Q}\right)=+1
$$
by the [period-six Jacobi identity](boundary_reciprocity.md) and preservation of the old symbols. If Q had just one prime divisor p, its exponent would be odd and the symbol would make p eligible for X. This would increase X by exactly one, a contradiction. Thus at least two new primes occur, at least one contributing to B. Repeat, freezing the newly obtained support as well. The result holds in both intervals since every finite refinement returns to both. This proves the claim.

In particular a uniform bound for the number of contributing B primes on even one of these two intervals in any subprogression would suffice for infinitely many simultaneous positive signs in their union. We have no such bound. Growth of B alone does not imply an odd or even final parity.
