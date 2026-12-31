# Exact four-dimensional frequency space and signed endpoint Galois group

2026-12-18. PR93. Proof given, independent human review pending. Strengthens original_transfer_nonmorphic_transcendental_frequencies.md from individual transcendence to algebraic-linear independence. Uses actual executed exact finite certificates. No claim of polynomial/algebraic independence of these real numbers; no absolute-sign or rank-H conclusion. Main and PR83 untouched.

## 1. Full signed endpoint Galois group

Let N(t) be the degree-eight numerator of d. Exact factor-degree patterns modulo primes (all squarefree, leading coefficient unit) from code/verify/pr93_frequency_rank.py:
 13: 1,1,1,2,3
 19: 1,7
 29: 1,2,5
 43: 8
Thus the Galois group on roots of N is transitive, contains a 7-cycle which fixes one root, hence is 2-transitive, and contains a transposition (fifth power of the cycle type at 29). Conjugating the transposition using 2-transitivity gives every transposition. The splitting group is S8.

Let K split N, let t_i be its roots and D_i=(1-t_i)(1+t_i^2). The point Q_i=(1-t_i,sqrt(D_i)) lies on J. The squarefree mod-13 factorization is
  constant * (t+2)(t-5)(t-3)(t^2-3t-6)(t^3+t^2+t+3).
K is unramified at 13 (unit leading coefficient and separable reduction, so all roots lift over an unramified extension). At any prime of K above 13, the roots have distinct reductions and exactly one root reduces to 5. The only possible zeros of D_i modulo 13 are 1 and +/-5; 1 and -5=8 are not roots of the reduction. The norm/product of all D_i is 1123200/46647^3 of normalized 13-valuation 1. Thus exactly the distinguished D_i has valuation one, all others valuation zero. By transitivity, for each i there is a prime above 13 whose parity-valuation vector is the i-th unit vector. The eight D_i are independent in K*/K*^2. Kummer theory gives degree 2^8 for L=K(sqrt(D_i):1<=i<=8) over K and every individual sign-change automorphism. Its Galois group over Q is a subgroup of the signed permutation group, with full order 2^8*8!, so is C2^8 semidirect S8.

## 2. All nine points are independent modulo torsion

Every Q_i is Galois conjugate to every +/-Q_j. The exact simple roots t=0 mod17 and t=15 mod19, and nonzero squares D=1,9 respectively, lift by Hensel to degree-one local embeddings of a conjugate point. The corresponding J reductions (1,1) mod17 and (5,3) mod19 have nonzero y. Exact point counts #J(F17)=20 and #J(F19)=22. If Q_i were torsion, its prime-to-p order would divide these counts at the respective primes of good reduction. Hence its order divides 2: 17 and 19 themselves are excluded by the other prime, and gcd(20,22)=2. But neither displayed reduction is 2-torsion. Thus every Q_i has infinite order.

Suppose sum_i [m_i]Q_i+[k]P is torsion. The individual sign-change automorphism at i fixes all other Q_j and rational P. Subtract its image to see [2m_i]Q_i torsion, hence m_i=0. Then k=0 by non-torsion of P. This proves rank >=9 for the auxiliary J over L (not for original specialized E_t).

J has no complex multiplication: the two ordinary good reductions above both have Frobenius trace -2; their ordinary endomorphism algebras are Q(sqrt(-64))=Q(i) and Q(sqrt(-72))=Q(sqrt(-2)). The characteristic-zero geometric endomorphism algebra injects under good reduction after making endomorphisms defined over a finite extension. A CM quadratic field cannot embed in both distinct quadratic fields, hence End^0(J)=Q and End(J)=Z.

## 3. Algebraic-linear independence of normalized real logarithms

Let Q_a and Q_c be the positive-y points above real roots alpha,beta, with normalized logarithms a,c, and h=q(P). With the algebraic invariant differential choose a nonzero real period Omega and real logarithms u_a=Omega*a,u_c=Omega*c,u_P=Omega*h. Claim 1,a,c,h are linearly independent over Qbar.

Suppose an algebraic linear relation gives a proper algebraic Lie hyperplane V containing (Omega,u_a,u_c,u_P). Its exponential in J^4 is (O,Q_a,Q_c,P). By Wuestholz's analytic subgroup theorem there is an algebraic subgroup H with Lie(H) contained in V and containing this point. A multiple of the point lies in the connected component H^0. Every homomorphism J^4 -> J vanishing on H^0 is an integer row vector (End(J)=Z). Its coefficients in the last three coordinates must vanish by Section 2. By Poincare reducibility a proper abelian subvariety of J^4 has annihilating homomorphisms to J whose common kernel has identity component precisely that subvariety (the quotient is isogenous to a power of J). Hence H^0 must be {O} x J^3. Its three-dimensional Lie algebra is contained in the hyperplane V, so equals V. But the supposed logarithm vector has nonzero first coordinate Omega, contradiction. This version uses the same subgroup theorem as the preceding nonmorphic proof and avoids assuming a stronger formulation.

Thus every nontrivial Qbar-linear combination of 1,a,c,h is nonzero, and every nonconstant algebraic-affine combination of a,c,h is transcendental. This is algebraic-*linear* independence, not algebraic independence in the polynomial sense.

## 4. Entire odd-word frequency space

The four distinct per-index first-return masses M5,M8=M9,M17,M22 are the rows of the following integer coefficient matrix multiplying (1,a,c,h)^T:
 [-2, 0,-2, 10]
 [ 1,-2, 0, -2]
 [10, 2,-2,-32]
 [-8, 0, 2, 24]
Its determinant is -8 (exact certificate). Consequently these four masses are themselves linearly independent over Qbar. In particular ALL ratios of two distinct masses are transcendental (except the identical masses at 8 and 9); every normalized gap frequency f_j=M_j/gamma is transcendental. Apart from f8=f9 and f5+f8+f9+f17+f22=1, there are no algebraic-affine linear relations between the five normalized gap frequencies. This follows because gamma=M5+2M8+M17+M22 and multiplying any proposed affine relation by gamma reduces it to a homogeneous relation among four independent masses.

More generally a cylinder frequency of the odd binary word is a sum of lengths of affine cut cells e_j-2kh. Hence belongs to span_Q(1,a,c,h). The M_j are themselves cylinder frequencies (1 0^(j-1) 1). Their independence gives exactly four as the dimension of the Q-span of ALL odd binary finite-word frequencies, and also the dimension of their Qbar-span over Qbar. The same holds for the six-letter coding since its projection gives the binary word. All finite cylinder frequencies can be computed as rational-affine expressions; deciding algebraicity or equality is now coefficient comparison, not numerical tolerance.

This yields new necessary conditions for any eventual companion agreement under original eventual negativity: one algebraic ratio between two distinct positive-return gap frequencies (other than the certified 8=9 identity), or any extra exact algebraic-linear relation between the four independent masses, rules it out. The actual arithmetic companion has not been proved to have such a relation.

## 5. Full transfer and finite local cylinders

All full-word block frequencies, also conditioned on any fixed progression, lie in the same four-dimensional space. Here is the extra local justification beyond the odd case. Fix a starting residue modulo the exceptional order r from original_orbit_nodal_transfer_density.md. For a block of fixed length L, the offsets with exceptional class are finite; write n=s+r k. On each such offset the depth-one formal step and simple zero give a unique p-adic root kappa_j in Z_p of d(t_(s+rk+j))/p, and analytic isometry after scaling. Two distinct offsets cannot share the same root: their p-adic points would lie in the degree-16 algebraic endpoint orbit and differ by nonzero integer translate of P, already excluded by rational translation and Galois iteration in the gap-law note. Choose a fixed K separating the finitely many distinct roots. Off unresolved cosets modulo p^K every local sign is fixed at that precision. In each unresolved coset only one local sign can vary, with valuation and normalized residue distribution coming from a simple root; its probabilities are rational geometric sums (valuation parity and half of the unit residues). So each joint exceptional-sign cylinder has exact rational probability. Additional fixed congruence conditions restrict k to finite p-adic cylinders and a coprime modulus; the same argument on these cylinders gives rational probability. Real cylinder lengths are in span_Q(1,a,c,h), independent of each finite local truncation by irrational equidistribution, and the unresolved root-measure tails tend to zero. Hence every joint real/local block frequency is a rational linear combination of real cell lengths.

Allowing conditioning on fixed progressions and fixed-lag coordinates gives exact rank four, since it includes the odd gap cylinder masses. For ordinary full contiguous word frequencies only the upper bound four is asserted here.

## References and checks

Executed code/verify/pr93_frequency_rank.py with Python/SymPy: modular factor degrees and squarefreeness at 13,19,29,43; exact resultant and odd 13-adic valuation; degree-one good reduction point witnesses and point counts; -8 determinant. No large degree splitting-field computation needed. Standard specialization of endomorphisms and ordinary classification: https://www.hyperelliptic.org/tanja/conf/summerschool08/slides/CM.pdf and https://swc-math.github.io/aws/2024/PAWSLi/2023PAWSLiNotes6.pdf . Wuestholz analytic subgroup theorem as stated in Theorem 0.4 of https://home.mathematik.uni-freiburg.de/arithgeom/lehre/ws20/tast.pdf . No new CI or independent review.
