# Independent sextic-side verification, both branches n=1..9 (2026-12-06)

AI-authored proof and executed Python certificate; independent mathematical review pending. Follow-up to ROOT_PARITY_GENUS_BOTH_BRANCHES_2026-12-06.md. The class rank r_A and unit norm index u_K have now been evaluated separately, without Chevalley's ambiguous class number formula, for all 18 rows. The same calculation over the degree-12 base M (specialized degree-24 field B) remains open. No claim of full independent root-number verification or of Problem H.

## 1. Direct unramified-character rank

Let F=K (or more generally a number field with odd ordinary S-class number), b=theta-t, A=F(sqrt b). Here S contains the finite primes over 2,3,23, S_A all extensions. Assume A/F quadratic and ramified at some finite or real place. Let H/A be the maximal elementary abelian unramified extension split at S_A and at all real places. Gal(H/A) is the ordinary S-class group modulo 2. H/F is Galois, because the defining conditions are invariant. The automorphism of A/F acts by inversion on the 2-primary class group since c*sigma(c)=j(N(c)) is trivial on that part (base odd S-class number). Thus Gal(H/F) is a central extension of C2 by an elementary abelian 2-group. At any ramified place of A/F, the inertia subgroup of H/F has order two, since H/A is unramified there (or split at the real place). It provides an involution lifting the nontrivial element of Gal(A/F). Therefore H/F is elementary abelian.

Write T for S enlarged by the odd-valuation primes of b outside S. Let V_T consist of squareclasses of F having even valuations off T. The subspace V_b is specified by [a] in span([b]) at each finite v in S, and a>0 at each real place where b>0. Then H=F(sqrt a : [a] in V_b). Necessity: unramified at good primes where A/F is unramified, and split over S_A and real places of A. Sufficiency: at odd good primes where A/F is ramified, every quadratic extension of F becomes unramified over A (two distinct ramified quadratic extensions differ by the unramified quadratic class, or are equal); elsewhere both extensions unramified. At S the kernel of local squareclass restriction is the span of b. Therefore r_A=dim V_b-1, since b lies in V_b. This is a class-field character computation, not an ideal class-group enumeration or a genus-formula inference.

## 2. Executed certificate

code/verify/independent_A_and_units.py repeats the Minkowski proof of Cl_S(K)=0 and the 11-dimensional S-unit squareclass basis certificate. For every good prime of each row, exact rational LLL and bounded short-vector search produce an integral generator with norm a power-product of 2,3,23 times p to exponent one; membership at the degree-one prime verified by residue and norm also checked by exact determinant. These generators independently enlarge the 11-element basis to V_T: their good valuations are the coordinate unit vectors. The code uses exact HNF lattices of prime powers, local unit square enumeration modulo q^(2e+1) at dyadic primes and q at odd primes; real signs by rational root isolation. Successive kernel restriction eliminates only independent image directions. The assumption of ramification needed for the involution lift is verified by an odd valuation or a negative real embedding on each row.

Independently compute u_K from the binary local norm-symbol matrix on the fixed 11 unit classes. At finite primes in S with b nonsquare, enumerate explicit norm values -b, 1-b*t^2, t^2-b and multiply independent local squareclasses until reaching the known size of the quadratic norm subgroup in the local squareclass group: 2 at odd p, 2^([K_v:Q2]+1) at dyadic primes. This proves completeness, rather than assuming that a finite residue search generates all norms. Square b imposes no restriction. At good odd-valuation primes outside S the unit norm test is a quadratic residue test. At infinity it is a sign test. The Hasse norm theorem identifies the resulting matrix rank with the global unit norm index. No target H_K or genus formula is used in either computation.

Run: python code/verify/independent_A_and_units.py 9. All 18 rows completed. Exact factor products and SymPy primality tests repeated; the eight rows n<=4 have only <2^64 prime factors, the other ten marked PRP in this replay. Existing rigorous certificates for specific factors not rechecked. Source and CSV archived; original execution source SHA256 8911019691c1ef52f764684c03b1e9fa95cdd4e3c48715b07bbcd432b7d5fd9e, CSV SHA256 1071e685fff063db86dc427e36301fe67e8f0e4eb6df8f356517ed597ecbbda3 (original CRLF), raw stdout SHA256 93321cb41098ba43d8b5f8e8c536085d1d6dbea633bca5ecc3787f3e79f55c51. Repository source reconstructed from executed source and prior certificate; CSV line endings normalized.

## 3. Results

n | r_A(nP) | u_K(nP) | r_A(nP+T) | u_K(nP+T)
---|---:|---:|---:|---:
1|0|4|0|6
2|0|6|0|4
3|0|4|0|8
4|0|5|0|6
5|0|8|0|4
6|0|7|0|7
7|0|6|1|10
8|0|7|1|7
9|0|8|0|9

A separate comparison to the earlier CSV verified r_A+u_K=H_K for all 18 rows. The nonzero r_A cases are exactly 7P+T and 8P+T; not a theorem that r_A is always zero on the original branch. This validates one side of the new genus mechanism through independent arithmetic calculations, although shared archived prime support and the class-field theorem are still inputs.

## 4. Outstanding degree-24 side

The local Python environment has no Magma, Sage or PARI/GP binary. SymPy round_two on M's degree-12 defining polynomial and three alternative primitive-element polynomials raised ClosureFailure. No maximal-order result or independent r_B or u_M value obtained. The same direct unramified-character method works in M provided the already derived odd S'-class-number result is correct. Use the fixed M's pSelmerGroup at S' and at the additional good odd-valuation primes, IsLocalSquare restrictions, and real signs; separately compute unit Hilbert-symbol ranks. This avoids constructing B's maximal order. Direct ClassGroup of B is a further stronger check. The global genus identity is a theorem subject to review, but a factorization-free root-number computation or a new parity distribution law has not been demonstrated. Main, canonical paper, PR83 unchanged.
