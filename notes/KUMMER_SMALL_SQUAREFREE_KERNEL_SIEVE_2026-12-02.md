# Small squarefree-kernel sieve for repeated rough indices

Proof given, human review pending. Complements KUMMER_VARIABLE_MULTIPLIER_SQUARE_SIEVE_BARRIER_2026-12-02.md. This is a conditional partial summability result with explicitly stronger analytic assumptions than the archived orbit-zeta GRH hypotheses. No generic repeated-prime closure, (L), (PG), (M), S2, or Problem H. No numerical execution. No PR83 change.

## 1. Exact reformulation

Write N_p=#J(F_p), d_p=ord(P mod p), R_p=N_p/d_p. At any odd auxiliary prime l not dividing d_p, (d_p N_p/l)=(R_p/l), since d_p N_p=d_p^2 R_p (both sides may be zero if l divides R_p). If l divides d_p the left side is zero, not necessarily the right. In the repeated case R_p=cq^2, for l different from q the latter character is (c/l). Consequently the actual-multiplier correlation is a correlation of index square classes, not a consequence of the quadratic Frobenius mean alone.

Define sf(n) as the unique positive squarefree integer D such that n/D is an integer square. Then N_p=c d_p q^2 implies sf(N_p)=sf(c d_p). We bypass the unknown index-character correlation on the subclass with small sf(c d_p) by using the square sieve on N_p itself.

## 2. Explicit assumptions

J is the fixed non-CM elliptic curve over Q. Use full product mod-l linear image for sufficiently large distinct primes l,r (from adelic openness). In this note assume Artin holomorphy and GRH for all nontrivial irreducible Artin L-functions of the full linear division fields Q(J[lr]) for these primes, and GRH for zeta_Q. These are stronger assumptions than the preceding orbit-zeta-only GRH: no deduction of the full Artin hypotheses from that earlier assumption is made. No PCC assumed.

## 3. Uniform quadratic correlation

Let h_l(g)=(det(I-g)/l). Its exact Haar mean is l/|GL2(F_l)|=O(l^-3), proved in the variable-multiplier note. For l,r distinct in (Z,2Z], the product h=h_l h_r on G=GL2(F_l) x GL2(F_r) has Haar mean O(Z^-6), and |h|<=1. Expand h=sum c_chi chi. By Cauchy-Schwarz and character orthogonality,
sum |c_chi| dim chi <= (sum |c_chi|^2)^1/2 (sum dim chi^2)^1/2 <= |G|^1/2=O(Z^4).
Here the exact sum of squares of degrees is |G| and the first factor is the Haar L2 norm of h, at most one.

For clarity, the needed uniform Artin conductor estimate is log A_chi=O_J(dim chi log Z). Indeed the extension L=Q(J[lr]) is unramified outside the fixed bad primes and l,r. For every nontrivial lower ramification group, the regular representation has codimension of invariants at least |G|/2, whereas any representation chi has codimension at most dim chi. The Artin conductor formula therefore gives a_v(chi)/dim chi <= 2 a_v(reg)/|G|=2 v(d_L)/|G|. The standard local different bound gives v(d_L)/|G|<=1+v(|G|) at each ramified rational prime v. Summing against log v is O_J(log Z), since the number of possible ramified primes is bounded, log |G|=O(log Z), and each v(|G|) log v<=log |G|. This proves the conductor bound; archimedean degree is dim chi.

Under the assumptions in section 2, the standard smoothed explicit formula with a fixed nonnegative smooth weight w supported in (1/2,3), w>=1 on [1,2], yields
sum_p h(Frob_p) log p w(p/X)
= X M_w(1) E h + O_J,w(sqrt X Z^4 log^C(XZ)).
For each irreducible separately the smoothed zero sum is bounded absolutely by O(sqrt X (log A_chi+dim chi)) using the usual unit-interval zero-count upper bound and rapid Mellin decay. Prime-power removal costs O(dim chi sqrt X log^C X) since |chi(g)|<=dim chi; ramified primes are handled with inertia invariants and removal, with no larger cost. The trivial representation contributes the main term and the usual RH error. Summing with the norm bound proves the formula. In particular the absolute correlation for l!=r is O(X/Z^6 + sqrt X Z^4 log^C X) when Z is a fixed positive power of X. This is a direct application of the standard Artin explicit formula, not the square-discriminant estimate of Cojocaru-Fouvry-Murty.

## 4. Uniform count for each small square class

Let D be any positive squarefree integer <=X (uniformly). Let L be auxiliary primes in (Z,2Z] outside the fixed bad set, n=|L| asymptotic to Z/log Z, take Z=X^1/10. For p in (X,2X] with sf(N_p)=D, D N_p is a square and each symbol (D N_p/l) is +1 except when l divides D N_p, when it is zero. Hasse gives D N_p=O(X^2), hence only O(1) auxiliary primes divide it. Thus the weighted nonnegative square moment
S_D= (1/n^2) sum_p log p w(p/X) |sum_{l in L} (D/l)(N_p/l)|^2
majorizes (1-O(1/n)) times log X times the desired count (for p in (X,2X]). The diagonal is O(X/n) by the prime number theorem or Chebyshev's estimate. The off-diagonal correlations have the bound in section 3, since the D-dependent factors have absolute value <=1. At primes p equal to l or r the weight vanishes for large X; fixed bad primes also vanish. Consequently
#{X<p<=2X: sf(N_p)=D} << (X/n+X/Z^6+sqrt X Z^4 log^C X)/log X
<< X^9/10 log^C X,
uniformly in D<=X. No claim of an asymptotic for a fixed D. The classical square-sieve method is adapted here to det(I-g), rather than the Frobenius discriminant; reference for the related method: Cojocaru, Fouvry and Murty, The Square Sieve and the Lang–Trotter Conjecture, DOI 10.4153/CJM-2005-045-7.

## 5. Partial summability consequence

Fix eps>0 with eps<1/10. Sum the uniform bound over D<=X^(1/10-eps), trivially using at most X^(1/10-eps) integers. Then
#{X<p<=2X: sf(N_p)<=X^(1/10-eps)} << X^(1-eps) log^C X.
For near-critical d_p>=sqrt X/log^A X, any fixed A, the inverse-square mass of these primes is O(X^-eps log^(C+2A) X), summable on dyadic X. This does not require accessibility or repeated-prime structure for the count, but on the repeated-prime subclass it proves conditional summability whenever sf(c d_p)<=X^(1/10-eps). In particular if c<=log^B X, sf(d_p)<=X^(1/10-2eps) suffices for large X (take eps<1/20 for this nonvacuous version), since sf(cd)<=c sf(d). Equivalently this controls orders d_p having a sufficiently large square divisor in the near-critical range. Neither this bound nor the earlier Hasse-Brun–Titchmarsh bounds cover the generic case where sf(cd_p) is large and q does not divide d_p(p-1).

## Scope

This is a proof certificate conditional on full linear Artin holomorphy and GRH as specified, not a claim under the earlier weaker orbit-zeta assumptions. The squarefree-kernel threshold is a sufficient cutoff from the elementary Fourier norm and union bound, not an optimal exponent. No bound on the fraction of repeated-prime cases having small kernel is claimed. No numerical computation required or claimed. Human review pending.
