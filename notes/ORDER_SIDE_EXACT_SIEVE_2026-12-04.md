# Order-side exact sieve through reduction order 450 (2026-12-04)

Follow-up to SUBGROUP_THRESHOLD_SELECTIVE_COVER_2026-12-04.md and SINGLETON_COVER_OBSTRUCTION_2026-12-04.md. Original nP branch only, J:y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP). AI-derived argument pending independent review. The objective here is individual central indices m>=2 with both eligible signatures S_{m−1}, S_{m+1} empty, not universal multiplier exclusion. No global emptiness or rank theorem.

## Exact reduction-order partition (proved)

For good primes p>=5, r_p=ord(P mod p). Write x(rP)=c_r/b_r² in lowest terms. Then p|b_r iff r_p|r. By the division-polynomial identity in F.54, psi_r(P) has this same prime support at good primes. Let w_n=psi_n(P), U_n=w_{n−1}w_{n+1}, V_n=w_n², Phi(U,V)=U^6−30U^4 V²−24U² V^4−V^6. At primes of exact order r, for 1<=a<r, w_a is a unit and p divides Phi(U_a,V_a) iff aP reduces to a sextic target. Since a and −a give identical x-coordinate, only 2<=a<=floor(r/2) must be checked (a=0 and ±1 cannot be targets; a=r/2 is harmless and is excluded by F.54). 

For fixed r, start with |w_r| and strip all factors shared with 6 and each w_{r/q} for distinct prime divisors q of r. Repeated gcd division, until gcd=1, removes the entire p-primary part without factoring w_r. The resulting integer W_r has precisely the prime support {p>=5:r_p=r}. For r=1 this support is empty since w_1=1. For every a in the half-period range compute gcd(W_r,Phi(U_a,V_a)); modular evaluation modulo W_r suffices. Factor these gcds, verify factorization, exact order and eligibility character (2t(1−t²)/p). Every eligible prime of exact order r must occur in at least one of these gcds; conversely all accepted factors have exact order r and a valid eligible class. Hence this is exhaustive at fixed r with no restriction on the size of p. Factoring large gcds can still be difficult for larger r.

For each p, let A_p be the eligible classes mod r_p. For central m, p occurs at either neighbor iff m mod r_p belongs to (A_p−1) union (A_p+1). Define B(r) as the union of these forbidden sets over all primes of exact order r. This union, unlike the universal covering index, directly describes the individual-index problem. The global ER condition is infinitely many m>=2 avoiding B(r) mod r for all r. Each prime contributes at most 24 residues, but B(r) is a union over potentially multiple primes; no uniform bound of 24 for B(r) itself is asserted.

## Reproducible executed certificate

Files:
- code/verify/pr92_order_side_scan.cpp
- code/verify/pr92_order_side_filter.py
- notes/data/pr92_order_side_gcd450.txt
- notes/data/pr92_order_side_verified450.txt

The C++ code uses GMP integer arithmetic and the standard division-polynomial recurrence at P with w_0=0,w_1=1,w_2=2,w_3=3,w_4=-20. It was compiled and executed for R=450 in the current session, and the Python filter was then executed on its output. Commands from the repository root:
  g++ -O3 code/verify/pr92_order_side_scan.cpp -lgmpxx -lgmp -o /tmp/pr92_order_scan
  /tmp/pr92_order_scan 450 > /tmp/pr92_order_gcd.txt
  python code/verify/pr92_order_side_filter.py /tmp/pr92_order_gcd.txt

The run completed through 450, emitting 37 nontrivial gcd rows, all completely factored (all emitted gcds happen to be small primes). The filter checks primality, exact order via prime divisors of r, sextic vanishing, nonzero Legendre character, and gap-two disjointness of the accepted classes. All 12 obstructing orders and their exact residue classes are in the output. Earlier chat results for <=200 and <=450 are now supported by this actual replay; no certificate beyond 450 claimed.

r | eligible p | number forbidden
39 | 83 | 8
51 | 547 | 4
84 | 149 | 4
92 | 197 | 4
163 | 307 | 8
338 | 631 | 4
356 | 757 | 8
385 | 9391 | 4
388 | 2293 | 4
416 | 2549 | 4
417 | 9283 | 4
426 | 823 | 8

All other positive orders through 450 have empty B(r). No prime-size cutoff imposed.

## Exact finite densities and tail conditions

Let delta_R be the periodic natural density of m avoiding B(r) for r<=R. Exact generalized CRT inclusion-exclusion through R=200 gives delta_200=21995275/34798218=0.632080499064636. The sum of forbidden densities for 200<r<=450 is 4124000429961/44347823560040=0.09299217185659066. The union bound, without independence assumptions, gives delta_450>=653009975557835323/1211322788122298280=0.5390883272080453. These are densities for finite order constraints, not global empty-pair densities. A positive delta_R for fixed R also follows from taking a common multiple of the finite orders, because 0 is not in any B(r).

Put b(r)=|B(r)|. For m in [1,X] and R<r<=X, the number obstructed by this order is at most b(r)(X/r+1)<=2X b(r)/r. Thus the intermediate-order obstructed proportion is <=2 sum_{R<r<=X} b(r)/r. The large-order exceptional count T(X)=#{1<=m<=X: exists r>X with m mod r in B(r)} needs separate control; for r>X the residue m itself is a positive representative, so a small forbidden density b(r)/r does not control early obstructions. Indeed m=3 passes all constraints through order 450 but t_2=3/4 has eligible p=4241 with order 1029. There is no contradiction.

Sufficient conditions for positive lower density of globally empty pairs: delta_infty=lim_R delta_R>0, sum_r b(r)/r finite, and T(X)=o(X). For each fixed R subtract the intermediate bound and T(X) from the finite-sieve count delta_R X+O_R(1), take liminf as X tends to infinity, then let R tend to infinity. This gives lower density >=delta_infty. Upper density <=delta_R for every R, hence the natural density would equal delta_infty. All three hypotheses remain unproved, and in particular summability should not be inferred from the short finite table. This reformulation trades a prime-size cutoff for an exact finite order sieve plus a large-order tail; it does not remove the latter. It is distinct from the earlier uniform block common-radical bound and universal multiplier construction. No change to canonical paper or PR83.
