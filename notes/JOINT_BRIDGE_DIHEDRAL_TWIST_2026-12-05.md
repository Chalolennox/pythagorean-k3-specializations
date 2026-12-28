# Nonlinear bridge: dihedral embedding obstruction and cyclotomic repair (2026-12-05)

AI-authored proof given, pending independent human review. Continues JOINT_BRIDGE_SECOND_CHARACTER_2026-12-05.md. No parity recovery theorem, no conclusion on H or H^-. Use the sextic irreducibility and degree-24 splitting field from the preceding notes.

## 1. Original biquadratic embedding is obstructed

Put K=Q(theta), D(theta)=0, D=t^6-30t^4-24t^2-1, beta=B(theta), B=t(-t^3+30t+2), k=Q(s), s=theta^2, g=s^3-30s^2-24s-1. The preceding root-stabilizer field is L=K(sqrt(69),sqrt(beta)), of degree 4 over K. The four nonabelian central extensions of this labelled C2^2 quotient by C2 have obstruction class (69,beta)+r(69,-1)+s'(beta,-1) in Br(K)[2], with r,s' in F2. This follows from the central-extension cocycle with nonzero mixed term and the two optional square terms, using (a,a)=(a,-1). Equivalently these are the D4 and Q8 embedding problems (D4 has order eight).

Exact local Hilbert-symbol table (columns (69,beta), (69,-1), (beta,-1)):
real: +,+,-
23 theta=5: -,-,+
23 theta=-5: +,-,-.

At either real embedding beta<0: the cubic has two negative roots and a positive root, as seen from signs at -1,-1/2,0,31, and beta=theta^2(a2+a3)^2 with the other oriented roots distinct imaginary. At the two simple roots modulo 23 the completions are Q23. At +5 beta is a unit congruent to 20 (nonsquare). At -5 theta=409 mod529, beta/23=7 mod23, and 69/23=3, a square. Apply the odd-prime Hilbert formula. The real place requires s'=0, +5 requires r=1, and -5 requires r+s'=0. Inconsistent. Thus there is no D4 or Q8 lift over K of the original quotient, without any ramification restriction.

## 2. A twist with everywhere trivial quaternion obstruction

Set A=-69 and B0=-2 beta. Claim (A,B0)_v=+1 for every place of K. The exact polynomial identity
 beta B(-theta) g'(s)^2 = 69 * 3^8 * s^2
shows Norm_{K/k}(beta) has squareclass 69. Res(D,B)=3^9*23, so only 2,3,23 and infinity need checking.

* Infinity: B0 is positive at both real embeddings; complex symbols trivial.
* 23, theta=+5: B0=-40 mod23 is square; A has valuation 1. At theta=-5 use A=23*(-3), B0=23*(-14 mod23). The odd-prime formula gives +1 at both. For the remaining place, g mod23=(s-2)(s+9)^2 and disc(g)=3^9*23. The quadratic factor over Q23 has discriminant of valuation one (the linear factor is coprime modulo 23), hence is ramified with residue F23; s=-9 is nonsquare in F23. Thus K/k is quadratic nonsplit there. Norm_{K/k}(B0)=4 Norm(beta) has squareclass 69; the norm projection formula reduces the symbol to (-69,69)=1 over k.
* 2: g mod2=(s+1)(s^2+s+1) is squarefree, so k has unramified local factors of degrees 1 and 2. In either, s^3=1+2s^2 mod4. If s=r^2, then r^3 has residue 1 in F2 or F4 and r^6=1 mod4, contradiction. Thus K/k is nonsplit at both places. Apply the same norm projection formula and (-69,69)=1.
* 3: g(3z-2)/27=z^3-12z^2+12z-3 is Eisenstein. Thus k has one totally ramified degree-three place, residue F3, with s=1 mod3. Hensel gives two K places theta=+/-1, each degree 3 over Q3. At the plus place beta=1 mod3, so its local norm is 1 mod3. Total Norm_{K/Q}(beta)=3^9*23; hence the minus local norm has valuation 9 and normalized unit 2 mod3. Twisting by (-2)^3 changes neither normalized unit. Projecting the Hilbert symbols to Q3, A=3*(-23), with unit 1 mod3, and the second argument has valuation/unit (0,1) or (9,2); both symbols are +1.
* Other finite places: both arguments units, odd residue characteristic.

This proves the global quaternion is split, via the local-global theorem for the norm conic. A and B0 are independent squareclasses, already at the -5 place above 23: both have odd valuation and their product has nonsquare unit (-3)*(-14) mod23. Hence there exists w in K(sqrt(A)) with norm B0. The field M=K(sqrt(A),sqrt(B0),sqrt(w)) is D4 over K: w cannot become square in the biquadratic field, since that would make w or w/B0 square over K(sqrt(A)), contradicting their nonsquare norms B0 or 1/B0. Lifts of the two basic generators can act by sqrt(w)->sqrt(B0)/sqrt(w) and sqrt(w)->sqrt(w) respectively, with the first flipping sqrt(A) and the second flipping sqrt(B0). Both are involutions and their commutator is the nontrivial central involution. This is an existence proof; no explicit w or ramification certificate is supplied.

## 3. Repair of the original quotient after cyclotomic base change

Let K'=K(i,sqrt(2))=K(zeta_8). The three nontrivial squareclasses in the twisted quotient have distinct nonzero valuation vectors at the two degree-one places above 23: A=(1,1), B0=(0,1), A B0=(1,0). In contrast, all squareclasses from -1,2 have zero vector. Therefore K' intersects K(sqrt(A),sqrt(B0)) trivially over K. Since K'/K is abelian and the maximal abelian subfield of M/K is the twisted biquadratic quotient, M intersects K' trivially over K as well. It follows that MK'/K' has Galois group D4, and its biquadratic quotient is precisely K'(sqrt(69),sqrt(beta)). Thus adjoining eighth roots of unity repairs the original obstruction; the base change is unramified away from 2.

## 4. Exact nonlinear Frobenius square and remaining problem

For a good degree-one prime of K unramified in M, define x,y by (-1)^x=(A/p), (-1)^y=(B0/p). The square of any Frobenius representative in D4 is z^(xy) with z the central involution; this follows from the involution lifts and their central commutator. This is a genuinely nonlinear invariant, independent of the choice of lift or conjugacy representative. On rational primes p=1 mod8 it uses the original two characters without any change; more generally the twists are the rational characters (-1/p),(-2/p). The indicator for identity of the original quotient is (1+x_orig)(1+y_orig) in F2. The missing split-cubic parity itself equals total multiplicity parity plus the discriminant-character parity. These are different targets and must not be conflated.

No global evaluation of the central square product over the prime divisors of u-v theta is established. Squaring is not a homomorphism on D4, so ordinary Artin reciprocity cannot be applied to the full principal ideal. In the quadratic subfield K(sqrt(A B0)) the rotation subgroup is cyclic order four; split primes have inverse Frobenius at the two conjugate places and taking both cancels. A useful next step is to seek a canonical choice of a relative ideal over alpha with controlled norm and evaluate its cyclic quartic symbol, or prove an obstruction to such a choice on the orbit. Existence of M does not prove any such reciprocity identity, or constrain the remaining Liouville parity or even-valuation correction.

## Replay

Run python code/verify/bridge_dihedral_twist.py (SymPy required, no orbit archive). The exact polynomial and local residue checks were executed in a local Python environment; stdout in notes/data/bridge_dihedral_twist_output.txt. The norm projection, global existence and disjointness proofs above are mathematical deductions, not claims that an explicit number field was constructed or certified by a CAS. PR83 and canonical paper unchanged.
