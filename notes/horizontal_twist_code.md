# Horizontal sequences from the twist correction code

Continues twist_correction_code.md. Independent review pending. The statements distinguish products of fixed twist sequences from the choice of a common twist for a prescribed finite window.

## Four fixed twists give a periodic horizontal signal

Write L_{i,n}(q) for the same-twist correction on branch i=0,T, with any fixed choice of CM anchor at each index. Take n>=2. Let S_{i,n} be the set of primes at least 5 in the homogeneous sextic at nP+i. For u,v positive integers congruent to 1 mod 24 and prime to 11 put

    H_{i,n}(u,v) = L_{i,n}(1)L_{i,n}(u)L_{i,n}(v)L_{i,n}(uv).

The control factors cancel, so this product also equals the four actual global root numbers multiplied together. By the polar form of the correction code,

    H_{i,n}(u,v) = (-1)^sum_{p in S_{i,n}} (x_p(u)y_p(v)+x_p(v)y_p(u)).

Here x_p is valuation mod 2 and y_p is the nonsquare bit of the p-adic unit part. Only primes dividing uv can contribute. Each membership event is periodic in n because it depends on nP+i modulo p. Thus every such fixed product is periodic even though its four factors might have different behavior.

For u=4945=23*5*43 and v=97 only p=23 contributes, because 5,43,97 have no sextic root and (97/23)=-1. The order of P mod 23 is 10. Direct enumeration gives H_0=-1 precisely at n=2,8 mod 10 and H_T=-1 precisely at n=3,7 mod 10. Therefore

    H_{0,n}(4945,97) = H_{T,n+5}(4945,97).

Geometrically 5P reduces to T mod 23. In particular the product of these eight correction signs is +1. On either branch H changes at lag one on 4 out of 10 indices. Hence at least one of the four fixed correction sequences on that branch has lag-one changes of upper density at least 1/10. This does not identify the untwisted member.

For u=12865=83*5*31 and v=73 only p=83 contributes. The order of P is 39. The negative sets are {12,16,23,27} and {3,9,30,36} mod 39. Both have minimal period 39 and no shift identifies the two sets. Thus the lag-five relation for the first product does not extend to a universal alignment for these fixed products.

## An infinite group of periodic sequences

Every p in the union of the supports can be isolated by fixed u,v. Choose k from the products of subsets of {5,17,31} so k=p mod 24. Their residues are all eight units. For k=1 replace k by 145=5*29. None of the primes of k divides the sextic, as checked by enumeration. Put u=pk. Choose v a prime equal to 1 mod 24, a nonsquare mod p and a nonsquare mod exactly one prime of k, and a square mod the other primes of k. CRT and Dirichlet's theorem allow v outside any prescribed finite set. Then (u/v)=+1 by reciprocity, so even if v hits the sextic it contributes nothing. This isolates (-1)^[p in S_{i,n}].

The union of supports on either branch is infinite by the square-class argument in the preceding note. For p in this union the order m_p of P mod p tends to infinity as p grows, since each nonzero jP reduces to the identity at only finitely many good primes. There are at most 12 hits per period m_p, by the six roots in t and at most two lifts per root. Hence a minimal period is at least m_p/12. Under pointwise multiplication these products generate an infinite countable elementary abelian 2-group of periodic sequences, isomorphic to a countable direct sum of copies of Z/2. Adjoining all shifts to the generators makes this group shift invariant. This conclusion gives unbounded periods, without asserting that any single fixed product has infinite period.

## Arbitrary finite windows with one common twist

Fix finitely many distinct slots (s,i) with integer offsets s and branches i. For all sufficiently large n each S_{i,n+s} has a prime not present in any other slot. In fact each has a private prime of odd sextic valuation.

To prove this, use the zero divisor D(1-x)=0 on J, where D=t^6-30t^4-24t^2-1. Its twelve lifts are a single Galois orbit. D is irreducible over Q, and the norm of (1-t)(1+t^2) at a root is -3456, a nonsquare. Different translates by sP+i are disjoint in characteristic zero. Any intersection would identify whole orbits. A translation with nonzero P coefficient cannot stabilize a finite nonempty set, and T does not stabilize the divisor because D is coprime to 27t^6-27t^4-32t^3-27t^2+27, the translated sextic up to scalar. These finite disjoint divisors remain disjoint away from finitely many primes by properness of the good integral model, after excluding bad reduction and primes where the divisors fail to extend as stated. Thus every pairwise overlap of prime supports is contained in a finite set depending only on the offsets and branches.

Enlarge that finite set by 2,3,11. If for one slot there were infinitely many indices with all odd-valuation primes in this set, the signed square classes of the corresponding sextic values would lie in a finite set. Each class yields only finitely many t by Faltings applied to the smooth genus-two model y^2=d D(t). The orbit has finite fibers over t, a contradiction. This is an ineffective eventual statement.

Choose one private prime per slot. A common positive q equal to 1 mod 264, coprime to every support in the window, can be assigned nonsquare or square residue independently at the chosen primes and square residue at every other support prime. Then

    L_{i,n+s}(q) / L_{i,n+s}(1) = product_{p in S_{i,n+s}} (q/p).

Consequently every sign word in the fixed window is attainable with a single q shared by the entire window. There is no universal deterministic finite-memory prediction of the next bit from the preceding bits alone that works simultaneously for all such q, even if the rule depends on n. The twist can depend on the window and target word. This does not imply full pattern complexity for q=1 or any other particular rational q.

Also, a single invertible affine transformation of the twist variables cannot implement any nonzero fixed horizontal shift eventually on a branch. The polar rank of its sign function on the common twist space is exactly 2|S_{i,n}| by CRT. A fixed shift implemented by such a transformation would make the ranks eventually periodic and bounded, contradicting unbounded simultaneous support proved in twist_correction_code.md.

## Reproduction

Run scripts/verify_horizontal_twist_code.py alongside scripts/verify_period9_global.py using cypari2. The checker verifies both residue tables and 32 four-sign products by direct PARI global root numbers. On slots (2,0),(2,T),...,(9,0),(9,T) it certifies a private prime per slot and a basis of sixteen common twist primes:

    73,97,193,241,313,337,409,433,457,577,601,673,769,937,1009,1153.

It checks all 256 single-prime sign ratios by direct root numbers. The span has size 65536 by exact binary enumeration. This last enumeration uses multiplicativity on unit twists and does not represent 65536 separate global root-number runs.
