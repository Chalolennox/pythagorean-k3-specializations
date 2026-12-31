# Exact common Selmer intersection at 2P (2026-12-16)

Status: Proof given, AI-derived; human review pending. Observed standalone Python standard-library certificate, not an independent Selmer-engine calculation. Continues common_selmer_coordinate_prime_exclusion.md and four_curve_common_kummer_descent.md. This is a theorem for the single specialization t=3/4, not an infinitude or root-number-density theorem. Main and PR83 untouched.

## 1. Statement

At t=3/4, let M=E^(d_E), L=K^(-6ab) be the two rank-bearing twists defined in four_curve_common_kummer_descent.md, and c the known common Kummer class therein. Under the established common cubic algebra identification,

    Sel2(M) intersect Sel2(L) = <c>,   c != 0.

In particular the reduced common Selmer group is zero. The proof combines a bound on the global ambient norm-square space with six independent linear obstructions. The explicit rational points representing c were established previously.

## 2. Maximal order and 2-class group

Here (u,v,a,b,F)=(3,4,7,25,-97543), with F=-23*4241, both prime. The original cubic is identified by alpha=5*x/2 with

    f(alpha)=alpha^3+7alpha-120=0.

This cubic is strictly increasing, with its real root between 4 and 5; being monic it has no rational root. Its discriminant is -390172. The integral basis (1,alpha,beta), beta=(alpha²+alpha)/2, has multiplication rules

    alpha²=-alpha+2beta
    alpha beta=60-4alpha+beta
    beta²=60+28alpha-3beta.

It spans an integral order of discriminant -97543. Since that discriminant is squarefree, this is the maximal order. The signature is (1,1). Its Minkowski bound is (4/pi)*(6/27)*sqrt(97543)<89.

All prime ideals of norm at most 88 generate the ideal class group. Include every degree-one and degree-two prime ideal above rational primes <=88, plus the two primes above 4241 for use in the certificate. Inert degree-three primes are principal. For odd primes the basis change has denominator 2, so the factorization of f modulo p gives the prime ideals. At 2 the displayed integral multiplication rules give three residue maps to F2, (alpha,beta)=(0,0),(1,1),(1,0). Thus 2 splits completely. The certificate labels these three primes using the distinct alpha values 0,1,3 modulo 4 of the corresponding 2-adic roots.

There are 31 prime-ideal columns in the certificate. Take the principal ideal relations of the rational primes and of the following sixteen elements A+B*alpha+C*beta (recorded as triples):

    (-5,-5,-5),(-5,-5,-4),(-5,-5,-2),(-5,-5,-1),
    (-5,-5,1),(-5,-5,2),(-5,-5,3),(-5,-5,5),
    (-5,-4,-3),(-5,-4,-1),(-5,-3,2),(-5,-2,-5),
    (-5,-1,-4),(-5,-1,1),(-5,3,5),(-4,-4,-2).

The stdlib script computes their exact integer norms by the multiplication matrix, divides out all primes in the specified set, and asserts no residual factor. It calculates ideal valuations at simple linear factors by Hensel lifting (and the split 2-adic factors by their separate lifted roots). In cases with one remaining nonlinear or ramified prime, its valuation follows from the residual norm exponent and its residue degree. Reducing all valuations modulo 2 gives a relation space of rank 30, exactly the coordinate hyperplane omitting the ramified prime (4241,alpha-3055). In particular every prime-ideal generator of norm <=88 has zero class modulo 2. This proves Cl(A)/2Cl(A)=0, hence also Cl(A)[2]=0. No assumption of class number one is made; the conclusion is absence of the 2-primary part only.

## 3. The ambient common descent has dimension at most seven

The only possible bad primes of M or L are 2,3,5,7,23,4241, by the explicit models. At an odd good prime both Kummer images have even valuations in the common etale algebra. At 7 the original good cubic and companion are split, and the two twists are ramified, with twist valuations -3 and +1. The torsion Kummer spaces of M and L project isomorphically to the complementary-pair valuation plane. Evaluating the torsion generators using the roots alpha=1,2,4 mod7 gives two subspaces of order four whose intersection is exactly the zero class; this is checked directly by the script, without using the general coordinate-prime exclusion theorem.

Therefore a common Selmer class has even valuations away from S={2,3,5,23,4241}. Let H be the space of global norm-square classes with even valuations outside S. Above the five primes of S there are respectively 3,2,2,2,2 prime ideals. The norm-square condition imposes five independent parity equations (at least one residue degree is odd at each rational prime), so the valuation image has dimension at most 11-5=6.

The kernel of this valuation map consists of units modulo squares: for an element with every valuation even, its principal ideal is the square of an ideal, and the absence of 2-class torsion makes that ideal principal. Dirichlet gives unit rank one, and the norm-square condition removes the sign dimension because N(-1)=-1. Thus the kernel has dimension one. Consequently dim H<=7. This argument gives an upper bound; it does not presume that arbitrary allowable valuations are realized.

## 4. Six genuinely global independent obstructions

In the alpha basis the previously established common class c is represented by N(m0)*m0, where m0=540-21alpha (the factor 5 relating m0 to m changes this product by a square). Its norm is a square, and the earlier explicit rational points put it in both Selmer groups.

At 3,5,23,4241 the cubic local algebra is a product Qp times a quadratic field (unramified at 3,5; ramified at 23,4241). The norm-square kernel identifies with the quadratic factor's squareclass space, by the norm condition on the rational factor. For odd p this space has dimension two. Each of the two local Kummer images has dimension dim E(Qp)[2]=1. Direct evaluation of c in these spaces yields respectively the binary masks 1,3,1,1 (low bit valuation parity, high bit nonsquare normalized unit). Thus c is nonzero and the common local condition is exactly its line at all four primes.

Define a linear map H->F2^6: two coordinates test the unit squareclasses at the first two split factors at 7 (the third follows from the norm), and four coordinates test membership in the line <c_p> at the four primes above. Every common Selmer class is in its kernel.

To certify rank six it is enough to give six classes in H, not in the individual Selmer groups. For eta=A+B*alpha+C*beta of norm N, use N*eta: its norm is N^4, a square, and its ideal support is in S whenever N has no other prime factors. The certificate verifies this for each witness. With bits ordered as the two tests at 7 followed by 3,5,23,4241, the witnesses (A,B,C,N,obstruction mask) are:

    (-40,-40,18,102400,4)
    (-40,-32,22,11923200,1)
    (-40,-32,40,106168320,34)
    (-40,-8,11,1884160,60)
    (-40,-6,6,81920,59)
    (-40,7,1,16560,12).

For completeness, to evaluate at the quadratic factor, let R be the simple rational root of f in Qp and write alpha=(-R+w)/2, w²=-3R²-28. Multiplying eta by 8 yields coefficients

    A'=8A-4BR+C(R²+w²-2R),
    B'=4B+2C(1-R)

in 1,w. Multiply both by N for the witness. At the ramified primes w is a uniformizer; the valuation is min(2v_p(A'),2v_p(B')+1), and the unit residue is obtained by dividing by that power of w. At the unramified primes the valuation is min(v_p(A'),v_p(B')); the character of the normalized unit is the Legendre character of its residue norm. The script uses R modulo p^32 and verifies all required valuations are small enough for the residue decisions. This is arithmetic in the common algebra, not a Selmer solver.

The six masks have rank six over F2. Hence dim ker<=7-6=1. Since the common subgroup contains the known nonzero c and lies in this kernel, it is exactly <c>. In particular H has dimension exactly seven, and no 2-adic or archimedean Selmer classification is needed for this intersection theorem.

## 5. Limits and replay

The proof neither computes the individual Selmer dimensions nor shows that this global rank-six mechanism recurs along a progression. Even a zero reduced common group at infinitely many specializations would not alone determine absolute signs: the two individual quotient dimensions must still be compared or otherwise bounded. For extending the calculation, the new concrete targets are a global class-group/unit bound and a full-rank obstruction matrix at 3P and further specializations. At 3P the field discriminant is much larger, so the elementary Minkowski search may be impractical without a more efficient number-field algorithm.

Observed execution of code/verify/pr93_common_selmer_2p_certificate.py: PASS, runtime 0.002 seconds (certificate replay, not discovery search). Raw output in notes/data/pr93_common_selmer_2p_certificate_output.txt. No independent CAS, full CI, or human review. No claim of general infinitude.
