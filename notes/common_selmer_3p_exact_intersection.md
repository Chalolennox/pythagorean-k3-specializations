# Exact common Selmer intersection at 3P (2026-12-16)

Status: Proof given, AI-derived; human review pending. Observed standalone C++17 and Python standard-library arithmetic certificates. Continues common_selmer_2p_exact_intersection.md and four_curve_common_kummer_descent.md. No claim of general infinitude, individual Selmer ranks, or root-number density. Main and PR83 untouched.

## 1. Statement

For t=-40/9 (3P on the original branch), the common Selmer subgroup of the rank-bearing twists M=E^(d_E) and L=K^(-6ab) is exactly <c>, with c their known nonzero common rational Kummer class. In particular the reduced common dimension is zero. Unlike the 2P proof, this certificate does not need to show absence of class-group 2-torsion.

## 2. Maximal order and the one-dimensional class-group alternative

At (u,v)=(-40,9), a=-1519=-7²*31, b=1681=41², F=-2377273841=-307*7743563. Both factors of |F| are prime by trial division. The cubic field is obtained from the original x-root by alpha=41*x/2:

    f(alpha)=alpha³-1519alpha+29520=0.

It is irreducible modulo 11. Its polynomial discriminant is -9509095364=4F. The only possible prime dividing the order index is 2. Modulo 2 the polynomial factors as X(X+1)². The quotient (f-X(X+1)²)/2=-X²-760X+14760 is nonzero at the repeated root 1 mod2, so Dedekind's index criterion excludes 2. Thus the maximal order is Z[alpha], signature (1,1), and the Minkowski bound (4/pi)*(6/27)*sqrt(9509095364) is <27600.

The C++ certificate enumerates rational primes <=27600, factors f modulo each by exhaustive root enumeration, and imposes the rational-prime principal relations modulo 2. Inert primes are principal; a split (1,2) pair has one free coordinate (the degree-two prime equals the degree-one prime modulo 2); at a completely split prime the third coordinate is the sum of the first two; at a prime of type (1²,1) the simple prime is principal modulo 2. All ideal-class generators of norm up to the Minkowski bound are included. This yields 2447 free coordinates before further principal-element relations.

For coprime integers A,B in the rectangle |A|<=2500, 1<=B<=20, take eta=A+B*alpha. Its norm is A³-1519*A*B²-29520*B³. Retain elements whose norms are fully factored over the factor base. At every dividing rational prime p, B is a unit, and precisely the linear prime with alpha=-A/B mod p divides eta. Its ideal valuation is v_p(N(eta)), since its residue degree is one and no other prime above p divides eta. This includes the ramified linear factors. Thus each row is an exact principal ideal relation. The observed deterministic run reaches rank 2446 after 16690 smooth elements. All pivots except coordinate 2 occur. The free coordinate represents the prime (3,alpha-1); the prime (3,alpha) has coordinate 1 and reduces to zero. Consequently the actual class group modulo 2 is a quotient of this one-dimensional relation quotient. Either it is zero, or (3,alpha-1) is nonzero while (3,alpha) is zero. We need not decide which alternative holds.

## 3. Uniform ambient dimension bound of ten

The bad primes of M or L lie among 2,3,5,7,31,41,307,7743563. At 7 the valuation of a is even and both curves have good reduction; at 31 the exact local test below shows their common Kummer image is zero. Elsewhere outside S={2,3,5,41,307,7743563} both curves have good reduction (at odd primes), hence the common classes have even valuations outside S.

The ambient norm-square space H with even valuations outside S has at most 15-6=9 valuation dimensions: the six primes in S have respectively 2,3,3,3,2,2 primes above them, and the norm condition imposes one independent parity constraint at each. The all-even valuation kernel has dimension at most 1+h, where h=dim Cl(A)[2]<=1: use the ideal-square exact sequence, Dirichlet's unit rank one and the norm sign of -1 to remove one dimension.

If h=0, dim H<=9+1=10. If h=1, the allowed norm-square valuation vector assigning 1 to each of (3,alpha) and (3,alpha-1) and zero elsewhere maps nontrivially to the class group modulo 2, by the relation certificate. Every valuation vector coming from a global class must be trivial in Cl(A)/2. Hence the valuation image has dimension at most 8 rather than 9, and dim H<=8+2=10 also in this case. This compensation is crucial: a potentially nontrivial 2-class group does not cost an extra ambient dimension when its class is detected on the allowed valuations.

## 4. Exact local images

At p=3,5,31,41, f splits into three simple roots. Use their increasing residues, lift to p^48, and identify the local norm-square space via each factor's valuation parity and normalized unit quadratic character (two bits per factor). The original roots are 2*alpha/41 and the companion roots are 6*a*alpha²+738*u*v*alpha+4*a². Multiply by d_E or -6ab respectively for the short twist model. For each rational 2-torsion point the standard Kummer formula uses the root differences at the other two factors and their product at the selected factor. The Python script checks the resulting squareclass vectors. At 3,5,41 the L image is supplemented by one rational x-coordinate (respectively 15,2,5043) in the short twist model: the product of all three differences is a square in Qp, so these are actual local-point classes. In every case both generated images have order four, equal to the full local Kummer image size for odd p and split 2-torsion. The observed masks are

    p=3:  M={0,10,34,40}, L={0,10,34,40}, common={0,10,34,40}
    p=5:  M={0,20,45,57}, L={0,20,40,60}, common={0,20}
    p=31: M={0,27,45,54}, L={0,30,39,57}, common={0}
    p=41: M={0,15,51,60}, L={0,20,40,60}, common={0,60}.

All decisions use finite valuations below the precision bound; the root lifts are simple, so the p-adic residues certify the exact squareclasses. At 307 and 7743563 the discriminant has odd valuation one, so the earlier odd-F common-line theorem applies. The cubic local algebra is Qp times a ramified quadratic field. If R is the simple rational root, use w²=-3R²+6076, alpha=(-R+w)/2, and calculate normalized unit and valuation in the quadratic factor (w is a uniformizer). The rational coordinate is determined by the norm-square condition. The common c has masks 1 and 3 respectively. Explicitly c is represented by N(m0)*m0, m0=-44280+1519alpha, since m0=(41/3)*m in the original discrepancy formula. This also confirms c is nonzero.

## 5. Rank-nine global obstruction matrix

For eta=A+B*alpha+C*alpha² of norm N, the class N*eta has square norm N^4, and is in H when N is S-smooth. The obstruction map is the quotient of the local norm-square spaces by the displayed common subspaces, at 31,3,5,41,307,7743563. The script represents each coset at the split primes by its smallest binary mask (the linear normal form obtained by reducing against a highest-bit echelon basis of the subspace). These four masks use six bits each; append the two one-bit membership obstructions at the ramified primes. This coding is linear over F2. The following exact witnesses (A,B,C,N,mask) were checked:

    (369,-40,0,1042705809,50331682)
    (-882,-19,0,1350,36218112)
    (-510,-11,0,377610,37487906)
    (-45,-1,0,6750,19563810)
    (-17,-1,0,50430,16938082)
    (0,-1,0,29520,163840)
    (9,-1,0,16578,53093642)
    (22,-1,0,6750,5305418)
    (1640,-99,1,2646969840,38052170).

All nine masks are linearly independent, giving obstruction rank at least nine. In the common Selmer intersection every obstruction vanishes. The ambient bound ten gives dimension at most one, and the already known nonzero c gives dimension at least one. Thus the intersection is exactly <c>. No dyadic or archimedean Kummer calculation is needed for this upper-bound proof.

## 6. General criterion and limitations

For a specialized irreducible cubic field let V be the space of allowed valuation vectors satisfying the norm parity constraints, h its 2-class-group dimension, and k the rank of the class-group-mod-2 image of V. Then the norm-square ambient bound is dim V + unit rank + h-k (the norm sign removes one unit dimension in an odd-degree field). In particular if the allowed valuation vectors surject onto the class group modulo 2, the h term cancels entirely. Independent explicit obstruction witnesses can then certify minimal common intersection without a full class-group calculation, as at 3P. This is a criterion, not a claim that the surjectivity or full obstruction rank persists on an infinite progression. Both individual Selmer groups may be larger. No implication for the original absolute root-number distribution follows yet.

Replay commands:
    g++ -O3 -std=c++17 code/verify/pr93_common_selmer_3p_ideal.cpp -o /tmp/common3p && /tmp/common3p
    python3 code/verify/pr93_common_selmer_3p_local.py

Observed elapsed execution times 0.15s and 0.003s, excluding compilation and discovery. Raw output archived. No full CI, independent human review or independent Selmer engine. 
