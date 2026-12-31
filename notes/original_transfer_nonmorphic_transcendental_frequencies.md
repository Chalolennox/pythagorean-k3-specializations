# Transcendental frequencies and impossibility of a fixed substitution for the transfer

2026-12-18. PR93. Proof given, independent human review pending. Resolves the fixed-substitution question raised in original_transfer_optimal_symbolic_encoding.md. Uses previously verified exact transfer, endpoint Galois certificate, and gap frequencies; no new numerical fitting, no assumption of GRH or BSD, no full absolute-sign conclusion. Main and PR83 untouched.

## 1. Normalized elliptic logarithms

Let J/Q be y^2=z^3-2z^2+2z, P=(1,1) non-torsion. Let q:J(R)->R/Z be the real elliptic group coordinate from original_transfer_sturmian_encoding.md (oriented so h=q(P) is positive). Use the same algebraic invariant differential to identify the Lie algebra and the real period Omega.

Lemma: for any real algebraic point S of J of infinite order, every lift q(S) to R is transcendental.

Proof: choose a real elliptic logarithm u of S and a nonzero real period Omega with u/Omega equal to the chosen lift. Suppose u/Omega=r is algebraic. On the algebraic group J x J, the logarithm vector (u,Omega) lies on the algebraic Lie line V spanned by (r,1). Its exponential is the algebraic point (S,O). By Wuestholz's analytic subgroup theorem, there is an algebraic subgroup H with Lie(H) contained in V and (S,O) in H. Since (S,O) has infinite order, H has positive dimension, necessarily one, so Lie(H^0)=V. Projection of H^0 onto the second copy of J is nonzero by its differential, hence an isogeny with finite kernel. A positive integer multiple of (S,O) lies in H^0 and in that kernel, contradiction. The argument works also for CM curves. Thus no normalized logarithm of a non-torsion algebraic point is algebraic.

In particular h is transcendental, not merely irrational or nonquadratic.

## 2. Trace argument for actual transfer frequencies

Write a=q(Q_a), c=q(Q_c), with Q_a and Q_c the positive-y points above t=alpha and beta from the previous notes. Section 3 of original_transfer_sturmian_gap_law.md proves that all sixteen points above the degree-eight numerator N(t) are a single Galois orbit: irreducibility modulo 43 and
 Norm_{Q(t)/Q}((1-t)(1+t^2))=1123200/46647^3,
with odd 13-valuation, imply degree 16. In particular the Galois orbit of each endpoint contains both signs with equal multiplicities. Let L/Q be a common finite Galois extension containing all these points, D=[L:Q]. In the elliptic group, the traces of Q_a and Q_c are O, whereas the trace of P is [D]P.

For integers i,j,k with k nonzero, the point S=[i]Q_a+[j]Q_c+[k]P cannot be torsion: its trace is [kD]P, of infinite order. By the lemma every lift of q(S) is transcendental. Thus any affine combination i*a+j*c+k*h+d with rational coefficients and k nonzero is transcendental (clear rational denominators first; adding a rational constant does not alter transcendence).

In particular the established odd opposition density

    gamma=2-2a-2c-2h ~0.07685480232922639

is transcendental. This conclusion uses the Galois certificate, not decimal digits. Similarly the actual per-index first-return cylinder masses
 M5=-2c+10h-2,
 M8=M9=1-2a-2h,
 M17=2a-2c-32h+10,
 M22=2c+24h-8
are each transcendental, since their h coefficient is nonzero. Alternatively the exact identity 10h=3+M5+M8-gamma by itself proves that not all three frequencies can be algebraic.

The full opposition density D_opp=1/2-delta_J(1-2gamma) from original_orbit_nodal_transfer_density.md is also transcendental, since delta_J=2/r*(1-1/(2(p+1))) is nonzero rational. This is a claim for the original nP branch, not the rational-circle height density, nor either absolute sign density.

## 3. No fixed substitution, even after a coding

A morphic word here means the infinite limit of a fixed prolongable substitution on a finite alphabet, followed by a letter coding (equivalently standard morphic representations). The odd binary transfer g_m=1_A({h+2mh}) is uniformly recurrent: every occurring finite block avoids partition boundaries at its actual phases, so it is realized on a nonempty open interval of starting phases. Minimality of irrational rotation, or a finite subcover by inverse translates of this interval, gives bounded gaps between occurrences of that block.

Durand's theorem (Theorem 3 of Decidability of uniform recurrence of morphic sequences, arXiv:1204.5393) says a uniformly recurrent morphic word is primitive substitutive. A primitive substitution has algebraic letter frequencies because its integer incidence matrix has algebraic Perron eigenvalue and normalized eigenvector (solve linear equations over the algebraic numbers). Any letter-to-letter coding combines frequencies by finite sums, so frequencies of a primitive substitutive word are algebraic. But the frequency of 1 in g is the transcendental gamma. Contradiction.

This proves the odd transfer is NOT morphic, not just nonperiodic or non-Sturmian. In particular it is not k-automatic for any integer k>=2. The six-letter word of the optimal symbolic encoding cannot be morphic because its letter-projection is g. None of these conclusions requires a complexity bound.

The full transfer cannot be morphic either: finite-state transduction preserves morphic words (Dekking; Sprunger, Tune, Endrullis and Moss, Theorem 20), and a two-state alternating erasing transducer extracts the odd-index word. Independently, the full word is uniformly recurrent: for any actual finite block the finite local exceptional factors are fixed on some index congruence progression (all occurring d values nonzero, finite valuations), and parity is fixed there. The real signs hold on an open neighborhood of the starting real phase, so irrational rotation on that progression supplies bounded gaps. Its transcendental opposition density then gives the same contradiction by Durand.

The first-return gap word on alphabet {5,8,9,17,22} also cannot be morphic: the non-erasing morphism j -> 1 followed by j-1 zeros recreates g after its finite initial zeros; morphic words are closed under morphic images. Every suffix of g is still uniformly recurrent and has the same transcendental frequency, hence is nonmorphic. The same argument rules out eventual morphicity of the transfer.

## 4. Significance and remaining arithmetic issue

The five synchronized Sturmian words are a valid exact description, but they cannot be replaced by a fixed finite-alphabet substitution, even with an output coding. This does not exclude a nonstationary S-adic representation (changing substitutions supplied by a continued fraction). It is a rigidity result for the relative sign, not for the individual absolute signs.

Under eventual negativity of the original sign sequence, the odd companion positive-bit word is eventually g. Thus independent proof that the odd companion has a limiting algebraic positive-bit frequency, or that it is morphic, would prove infinitely many positive original signs. Neither assertion for the actual companion is established; the parity-tail problem remains.

## References

- G. Wuestholz, Algebraic points on analytic subgroups of algebraic groups, Ann. of Math. 129 (1989), 501-517. Analytic subgroup theorem in the form used here is also Theorem 0.4 in https://home.mathematik.uni-freiburg.de/arithgeom/lehre/ws20/tast.pdf .
- F. Durand, Decidability of uniform recurrence of morphic sequences, Theorem 3, https://arxiv.org/abs/1204.5393 .
- D. Sprunger, W. Tune, J. Endrullis, L. S. Moss, Eigenvalues and Transduction of Morphic Sequences, Theorem 20, https://arxiv.org/abs/1406.1754 (Dekking's closure theorem).
- For PF letter frequencies, see Lemma 1.1 in https://www.math.uni-bielefeld.de/~frettloe/papers/fak1D.pdf .

All conclusions are theoretical deductions from these established theorems and the repository's exact algebraic/interval certificates; no new computation or independent human certification claimed.
