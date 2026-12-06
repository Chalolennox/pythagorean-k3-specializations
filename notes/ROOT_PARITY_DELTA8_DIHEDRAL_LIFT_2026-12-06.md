# Delta_8: exact dihedral lift reduction to a conic and a finite binary twist system

2026-12-06. AI-authored mathematical deduction, independent review pending. Follows ROOT_PARITY_RAMIFIED_CHARACTERS_4_RANK_2026-12-06.md. The K-side input and ramified character bits have been recomputed in Python. The unrestricted embedding problem is solved theoretically. The final unramified/split lifting test is specified in a standalone Magma script, not executed. Delta_8 is NOT determined yet. No claim about parity distribution or Problem H.

## 1. Explicit input

At translated n=8, t=-1095624421759/364237597441 and b=364237597441*theta+1095624421759. K and M are the usual fixed fields. A=K(sqrt b), B=M(sqrt b), C_A=C2 and r2(C_B)=3 by earlier certificates. In the fixed K basis of ramified_character_bounds.py, reduced mask 11391 gives the nontrivial character of A via the element
    a=891715526174190502048*theta^5-4755274010506740701792*theta^4
      +696218686040045516704*theta^3-3712743051093467261792*theta^2
      +28969896548196674656*theta-154488502329607475360.
The other reduced basis mask is 21990, complementary modulo the b line. These are squareclass representatives reduced by tracking binary basis masks, not literal copies of the much larger products from the previous kernel enumeration. Norm(a)=-207015600995572076159611161020616341116752359904509952. Its good norm part is 181*1143775645981565351. Exact K local checks as in previous code give a in span(b) at S and real places, and the ordered pairs (valuation of a, nontrivial Artin bit) at good support:
    181: (1,1)
    8456963754372181: (0,0)
    1143775645981565351: (1,1)
    47753800121867236572402232971235631: (0,0).
This certifies a nonzero unramified S-class character over A. It remains nontrivial after pullback to B, by norm surjectivity (real ramification argument in earlier note). In particular a,b are independent squareclasses over M.

## 2. Dihedral embedding obstruction

Use d0=a*b. Over K, the quaternion algebra (a,d0) ramifies precisely at the degree-one good primes over 181 and 1143775645981565351. At exceptional finite and real places one of a or d0 is locally square because a is locally in span(b). At other good primes both valuations are even. At good support where v(b)=1 and v(a)=0 or 1, the tame Hilbert symbol (a,a*b) equals the ramified-prime Artin bit calculated above, by the elementary valuation/unit-residue formula. Thus the two nonzero local invariants are exactly the two listed primes. Both are inert in M/K (earlier certified eligibility flags), and local degree two kills their Brauer invariants upon restriction. All others already vanish. Hence (a,a*b)=0 over M. By Hasse-Minkowski, the conic
    x^2-a*y^2=a*b
has a solution x,y in M. It has none over K. This is about an unrestricted dihedral embedding problem with specified quotient, not yet an unramified quartic extension.

Put L=M(sqrt a), E=L(sqrt b)=B(sqrt a), z=x+y sqrt a, so N_(L/M)z=a*b. Then H=E(sqrt z) is a D4 extension over M: a and a*b independent modulo squares, and z cannot be square in E since a squareclass of L that becomes square in E is either trivial or a*b, both having square norm to M. The automorphism of E/B negates sqrt a and sqrt(a*b). Its lift sends sqrt z to sqrt(a*b)/sqrt z; squaring negates sqrt z. Thus H/B is cyclic of order four with the required quadratic subfield E. Multiplying z by any c in M* yields the same construction, as the norm changes by c^2.

Conversely every unramified cyclic quartic lift over B, split at S and real places, is Galois over M: conjugation acts by inversion on the entire S-class group of B, as Cl_S(M)=0. A good ramified prime of B/M (one exists) has inertia of order two in the lift, so the group is D4, not the quaternion alternative. Its quotient on E/M is the specified V4 and rotation subgroup fixes B. The central extension of V4 by C2 with this specified rotation line is the same as that of H. Two solutions of this fixed central embedding problem differ by a quadratic character of M, equivalently by replacing z by c*z modulo E-squares. This follows by taking the pointwise ratio of the two Galois homomorphisms to D4 with the same quotient: the ratio lies in the central kernel and is a homomorphism. The twist search therefore exhausts all allowable unramified lifts, rather than just finding a sufficient candidate.

## 3. Finite exact twist system

Clear denominators of x,y by a positive rational square multiplier on z, which does not change the extension. If d is a common integer denominator in the integral power basis of the fixed M, use z'=d^2*z. It is integral in L and its norm to M is d^4*a*b. Let R be the rational primes dividing d plus S and the four good support primes of b. Outside R, both a,b,z' are local units and the tower E/L/M is unramified (residue characteristic odd). Thus any twist c giving an unramified extension must have even valuations at all M primes outside R. Its possible squareclasses form the exact pSelmerGroup(2, primes above R) in M, finite-dimensional; trivial fixed S-class group ensures dimension 7+#primes above R.

The local conditions on c*z' in L are exactly:
* at primes above S, class in span(b), so it becomes square over E;
* at other primes above R with even valuation of b, even valuation of c*z' (E/L unramified or split);
* at other primes with odd valuation of b, no condition (E/L ramified and the valuation doubles, so every quadratic extension induced by c*z' is unramified over E at odd residue characteristic);
* at real places of L where b>0, positivity of c*z'.
Outside R no further conditions. These ensure H/B is unramified and split at the designated places, since E/B already has those properties. Conversely they are necessary. Each is linear in squareclasses, so taking a basis of twists in M and adding one row for z' gives a single binary matrix. A vector in its left kernel with last coordinate one is precisely a solution. Absence of such a vector is a complete negative certificate, not a failed norm search. A conic algorithm timeout or failure to certify a factorization is inconclusive.

The Magma certificate code/magma/relative_delta8_quartic.m uses only the fixed M class and unit groups, one conic over M, the auxiliary absolute field L of degree 24 with its maximal order and local squareclass maps, and binary linear algebra. No varying B class group or L class group is needed. The auxiliary maximal order and factoring conic denominators may still be expensive. Rigorous mode by default. The script is handbook-checked, not executed.

## 4. Decisive consequence

The unique nontrivial A-character pulled up to C_B lifts to C4 if and only if it vanishes on C_B[2]. Since C_A=C2 and norm onto, this is exactly delta_8=1, not delta_8=0. A consistent twist system gives delta_8=1, nonsplit norm sequence and actual norm-kernel 2-rank 3. An inconsistent system gives delta_8=0, split sequence and actual norm-kernel 2-rank 2. The unconditional conic solubility alone does NOT choose between the two. The mod-two relative rank remains 2 in either case.

## 5. Provenance

Executed local Python/SymPy target8_reduced.py SHA256 336864320900e9c611fff6fd7e356d04545e4b35d9f7f14583103ae74ff10285; stdout SHA256 4eaf738dd709bf5ae3f83ab46f3a412bb91db25bc08941984899f4b7f0f42721. Repository reproduction script reconstructed from previous archived prelude and exact reduced-mask tail, not separately run. K factor products and residues exact; large-prime primality relies on previous rigorous Magma certificate. No conic solution computed, no final delta_8 result, no new Magma transcript. Main, canonical paper and PR83 unchanged.
