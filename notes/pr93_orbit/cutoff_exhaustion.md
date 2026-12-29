# Rectangular reciprocity completion and exhaustive finite cutoffs

PR #93. AI-assisted with ChatGPT. Proof and [exact verifier](../../code/verify/pr93_orbit/verify_cutoff_exhaustion.py) supplied, independent human review pending. Uses the existing [common pole lemma](joint_pole_tower.md). This is a finite-cutoff saturation theorem, not a factorization-free proof of full dimension or Problem H.

## 1. Algebra: arbitrary old columns can be retained

All matrices below are over F3, with sign entries represented by integers +1,-1. Let A be ANY k-by-m sign matrix, k>=1. We claim there is a k-by-M sign matrix C=[A | D] satisfying

$$CC^t=-I_k,\qquad M-m\le 2(1+k+\tbinom{k}{2}).$$

No parity restriction on k and no condition on the rank of A are needed. In particular A may contain all the old columns, evaluated on both retained and newly discovered rows. Let B=-I-AA^t. Its diagonal is constant, lambda=-1-m. Put u=(1,...,1)^t and u_i=u-2e_i, u_ij=u-2e_i-2e_j. These are sign vectors. For i<j,

$$u_{ij}u_{ij}^t-u_iu_i^t-u_ju_j^t+uu^t
=4(e_ie_j^t+e_je_i^t)=e_ie_j^t+e_je_i^t.$$

Thus

$$B=\lambda uu^t+\sum_{i<j}(B_{ij}-\lambda)
(u_{ij}u_{ij}^t-u_iu_i^t-u_ju_j^t+uu^t).$$

Collect coefficients on the at most 1+k+binom(k,2) sign vectors. Replace each coefficient by 0,1,2 modulo 3, and append that number of columns of the corresponding type. This gives DD^t=B as required. Repeated columns correspond to distinct primes, not repeated use of a source coordinate. For k=1 the sum is empty. For k=0 there is nothing to cover.

Starting without any old columns one can also take the first k rows of a Sylvester Hadamard matrix of size 2^a, where a is the least positive odd integer with 2^a>=k. Its Gram is 2^a I=-I in F3, with fewer than 4k columns. Completion is more useful for retaining previous columns.

## 2. Consequence for transfer and rotations

For the forward cross-prime map C from F3^M to F3^k, the reciprocal matrix is -C^t. The coisometry identity gives

$$C(-C^t)=I_k,\quad
\mathbb F_3^M=\operatorname{im}(-C^t)\oplus\ker C,\quad
\dim\ker C=M-k.$$

The decomposition is orthogonal for the standard dot product. The right inverse is a genuine inverse on its k-dimensional image. In general (-C^t)C is only a projection, not the identity on the whole source. Every target has exactly 3^(M-k) source preimages. In particular the dimension of the reached target is M-dim ker C=k, without any determinant or square-size requirement.

Partition the k rows into original and reflected directions, k=k_X+k_Y. The two row blocks are orthogonal and each has Gram -I. Thus their reciprocal images inside the source are disjoint, and the dimensions of both projected images are exactly their row counts. For rotations on the full selected row spaces separately, both k_X and k_Y must be even. When that holds we may transport chosen square-minus-identity actions onto the reciprocal images. If M-k is odd, append three copies of any sign column (three distinct primes): the Gram identity is unchanged, and the kernel becomes even dimensional. Pair a basis of that kernel to construct a compatible whole selected-source action. This does not produce an independent rotation on the full ordinary companion or prove that either entire original dimension is even.

## 3. Arithmetic realization on nested infinite progressions

Use S and B0 from the common pole lemma (finite S includes 2,3). Start with any nonempty progression in n=3 mod 4, n=1 mod B0. Use the driver, sextic N and D and eligibility conventions of [inverse block growth](inverse_block_growth.md). Fix a finite set of occurring inert sextic primes p_i outside S, with their orientations frozen on this progression, and any already chosen common poles q_j. They give disjoint rows and columns. The ordinary-companion cross-prime convention at a negative-valuation pole gives A_ij=(p_i/q_j), and its reversed symbol is -(p_i/q_j). (See [reflected companion](reflected_companion.md).) A common pole supplies a coordinate in both companions. For a joint map one may identify the common-pole labels in the two source copies (diagonal subspace), so that the same column acts on original rows through the reflected companion and on reflected rows through the unreflected companion. The map is on signed ternary labels, not a rational morphism between elliptic curves.

Apply Section 1 to these actual entries. For each additional sign column use the common pole lemma to obtain a fresh q outside S with all k required symbols, excluding every previously used prime and preserving the current progression. At every finite step this is possible even for repeated sign patterns, and the new pole occurs to odd depth at every index of a further infinite progression. Thus C is a matrix of genuine prime-symbol transfers at all indices of that progression. Reciprocity applies since every row and column is 3 mod 4. In particular every selected row is reached, including arbitrary rows that were not chosen to fit a pre-existing square matrix.

Now take any increasing sequence of finite prime cutoffs Y_j tending to infinity. Inductively choose an index in the previous progression and fix its local states at all primes <=Y_j (p>=5), and any earlier rows. This is a finite set of conditions. For a sextic divisor, reduction of the actual point modulo p^(e+1), where e is its valuation, fixes both valuation and eligibility. For a nondivisor, the homogeneous sextic is nonzero modulo p on the projective parameter and this too is fixed by reduction modulo p. The elliptic group return conditions contain a progression through the chosen index and inside the old progression. As all previous rows and poles persist, the matrix of symbols for the enlarged row list and all old columns is well-defined. Append columns by the preceding construction.

This proves that for every j there exists an infinite subprogression P_j, nested in P_(j-1), on which **all** inert sextic axes outside S at primes <=Y_j, on original and reflected sides jointly, are covered by the selected common poles. Previously included rows and columns retain their entries; the reciprocal embeddings themselves are recomputed when rows/columns are added. The row lists may also contain previously retained larger primes. This is not a claim about a stable direct-limit embedding of the source or any infinite intersection of the progressions in Z.

At a fixed finite cutoff the shared eligible split sextic axes are supplied by same-prime reflection (scaling by the unit h and sqrt(-1)); their direct images fill the shared split directions on each target side. Subtract the split components of the pole images using those direct images. For the odd base indices both orientations are nonexceptional by the dyadic/local charts of [reflected sign rank](reflected_sign_rank.md) and [reflected companion](reflected_companion.md). Thus the split axes present no further rank restriction. The exceptional finite list S is excluded from the pole-prescription theorem: its local states can instead be retained and counted directly, or its axes supplied from the same-parameter companion sextic copies (not an independent cross-prime prediction). With this finite bookkeeping the combined maps cover the entire truncated target. The extra even-depth coordinates of the uncorrected model are a separate summand; their finite-cutoff count is fixed by the local valuation congruences, not by C.

Writing a_Y,b_Y for the two truncated raw cubic dimensions, r_Y,s_Y for ranks of the corresponding projected, saturated transfer maps including the split and exceptional bookkeeping, we obtain exactly

$$r_Y=a_Y,\quad s_Y=b_Y,\quad
\dim U_{\le Y}-e_{\le Y}-r_Y-s_Y=0$$

on the constructed progression. This is a statement about auxiliary cubic root spaces, not elliptic Mordell-Weil ranks. If additional axes beyond the cutoff are retained in the array, project to the cutoff rows when computing these ranks. One may choose the index at each successive stage arbitrarily large, and require visits to a fixed open real arc by irrational rotation, as in the earlier pole tower.

The quantifiers are important: for every Y there is a progression with cutoff saturation. This is stronger than a construction of a hand-selected block of a prescribed square size; it is not saturation of the untruncated space at infinitely many indices. A fixed cutoff/source budget cannot give uniform full saturation on any progression, since the unbounded inert-growth theorem implies arbitrarily many genuine inert axes on that progression. An adaptive extension avoids this fixed-budget obstruction but no bound on the unknown tail at the chosen index is proved. The possibility of infinitely many indices of zero **untruncated** defect remains open.

## 4. Exact rectangular example at 10P

From the [completed owner-supplied factorization](ten_full_transfer.md), the inert sextic rows are precisely 547 and 466602132860635906136208871393487444339, both original. Take the actual common poles (7,79,1831,2351,3271). The verifier checks the odd depths and negative odd twist valuations in both companions; the sign array is

$$C=\begin{pmatrix}1&1&-1&1&1\\-1&-1&-1&-1&-1\end{pmatrix},
\qquad CC^t=\begin{pmatrix}5&-3\\-3&5\end{pmatrix}=-I_2\bmod3.$$

All nine inert root labels are reached from the 243 selected companion labels, with exactly 27 preimages per label and a distinguished two-dimensional reciprocal source. The two shared split axes supply the remaining dimension of X_10, giving 81 original roots, as independently proved in the completed factorization note. No whole F9 action exists on the five-dimensional selected pole source itself; the reciprocal two-plane has one. This example is separate from the odd-index infinite-progression theorem. It verifies the actual auxiliary transfer coefficients, not merely an arbitrary matrix.

Run python code/verify/pr93_orbit/verify_cutoff_exhaustion.py with assertions enabled. The verifier completed 5074 exact algebra checks (exhaustive small inputs plus fixed-seed larger instances) and the actual 10P test. The algebraic identity proves completion for all matrices; the finite checks do not prove the pole lemma or infinite saturation. No full CI claimed.
