# Fixed class-group obstruction to the relative norm-squareclass mechanism (2026-12-06)

AI-authored proof given, independent review pending. Continues ROOT_PARITY_ARITHMETIC_SUPPORT_RANK_2026-12-06.md. Original nP branch; objective is a global arithmetic model for distinct eligible support, not synchronization or another local decay estimate. No new numerical computation, class group certificate, root-number distribution or rank result.

## 1. A universal finite obstruction

K=Q(theta), D(theta)=0, gamma=2theta(1-theta^2), M=K(sqrt(gamma)), sigma the nontrivial involution. S consists of all finite K primes above 2,3,23 and S' all primes of M above S. The extension is unramified at all finite primes outside S. At the two real embeddings gamma has opposite signs, so exactly one real place of K becomes complex in M. Let A_F be the ordinary ideal class group of the ring of S-integers (S' in M). Let j:A_K->A_M be extension of ideals. Set
    C = A_M / (2 A_M + j(A_K)).
This fixed finite elementary abelian 2-group, independent of n, is the relevant relative class obstruction.

Let D_F be the F2-vector space of finite-support valuation-parity vectors at primes of F outside the inverted set, and c_F:D_F->A_F/2A_F the class map. Its kernel equals the image of F^*/F^{*2}: if an integral representative divisor d of a vector has class in 2A_F, subtract twice a divisor representing half that class, leaving a principal divisor on the S-integer ring. Conversely the class of a principal divisor is zero. This is the elementary valuation form of Kummer localization; no class-number hypothesis.

Let D_sp be the subspace of D_K on split primes outside S. Norm on parity divisors nu:D_M->D_sp sends a split pair to the sum of its two bits, and an inert prime to zero (residue degree two). It is surjective. Its kernel consists of the invariant vectors: all inert coordinates and equal bits at each split pair. These are exactly the extended parity divisors j(D_K), since ramification outside S is absent. Define c:D_sp->C by lifting a vector to D_M and taking its ideal class mod 2 and j(A_K). This is well-defined, and surjective because D_M generates A_M/2. In particular the class c(p) of either prime above a split p is the same in C.

Claim: the image in D_sp of global norm squareclasses N=M-norms/K^{*2} is exactly ker c. Necessity follows by taking a representative norm N(x). Conversely if c(v)=0, choose a lift w of v; its mod-two ideal class lies in j(A_K) mod two. Subtract an extended parity divisor with that class (this leaves nu(w)=v), making the class zero. The resulting vector is the valuation parity of some x in M^*, by the preceding localization. Then N(x) realizes v. The norm preimage may have odd valuations at inert primes or equal odd bits at split pairs outside the chosen support; no assertion that it is an S'-unit or unramified outside the chosen support is made. This freedom is essential.

## 2. Exact finite-support norm rank formula

For any finite T of good K primes define N_T as the subgroup of norm squareclasses whose valuations outside S union T are even, and N_0 the fixed subgroup with valuations even outside S. Both are F2-spaces, finite dimensional by Kummer localization and the S-unit theorem. Let T_sp be the split subset of T, and C_T the span in C of c(p) for p in T_sp. The preceding result gives the exact sequence
    0 -> N_0 -> N_T -> F2^{T_sp} -> C_T -> 0.
In particular
    #T_sp = dim(N_T/N_0) + dim C_T.
For the support T_n of alpha_n=u_n-v_n theta outside S, the established root-number law and degree-one support identification give
    W_n = (-1)^(dim(N_{T_n}/N_0)+dim C_{T_n}).
Thus the missing parity is the parity of a norm-squareclass dimension plus a correction of bounded dimension in ONE fixed finite class group, not a new class field for every n. If C=0 the correction disappears. If C is nonzero its dimension alone does not fix dim C_{T_n}; the latter is a span rank, not a product of characters. No computation of C has been performed.

## 3. Curve-specific simplification: C is controlled by quadratic extensions of K

Let H/M be the class field for C, a subfield of the ordinary S'-Hilbert class field (unramified at finite primes, real places stay real, S' split completely). By class field theory Gal(H/M)=C. The quotient is invariant under sigma; indeed a*sigma(a)=j(N a) at the level of ideal classes, so sigma acts trivially in C (exponent two). H/K is Galois, a central extension of C2 by C. The real place of K where gamma<0 becomes complex in M. Complex conjugation at an embedding of H extending this place restricts nontrivially to M and has order two. It gives an order-two lift of sigma. Therefore Gal(H/K) is elementary abelian, not a non-split central extension. In particular H is generated over K by quadratic extensions of K.

Here is a finite linear algebra description. Let V_S be K squareclasses with even valuations away from S; equivalently quadratic extensions unramified at finite primes outside S, since the residue characteristic there is odd. Define V_* as the subspace of a in V_S satisfying:
- at every finite v in S, a lies in the span of gamma in K_v^*/K_v^{*2};
- at every real embedding where gamma>0, a is positive.
At the other real embedding M is complex, so no restriction. Then H=K(sqrt(a):a in V_*), and dim C = dim V_* - 1.

Proof: any quadratic K extension inside H is unramified outside S since M/K is unramified there and H/M is unramified; at v in S its local squareclass restricts to a square in M_w because H/M splits there; the restriction kernel is the span of gamma (zero when gamma is already a square). At a real place where M is real, H is real. Conversely for a satisfying these tests, M(sqrt(a))/M is unramified outside S' and split at S' and real places. It belongs to the S'-Hilbert class field. Its class character kills squares and j(A_K): at split primes of K the two Frobenius values upstairs agree so their product is trivial, and at inert primes Frobenius upstairs is the square of a Frobenius in the elementary abelian extension M(sqrt(a))/K. Extended primes in S are omitted. Therefore the extension factors through C. This proves both directions and the dimension formula, since gamma is in V_* and M corresponds to its one-dimensional span.

For a split prime p outside S, the class c(p) in C is evaluated by the quadratic Frobenius characters (a/p), a in V_* modulo gamma. Thus the correction can be computed from a fixed finite table of quadratic character vectors and their linear span. This is not the earlier ray-class parity law: a span rank need not be additive over prime divisors, and the remaining norm rank is not evaluated.

## 4. Next concrete work

Compute V_S in the sextic field using a certified class group and S-unit basis; form the finite local restriction matrix at the primes above 2,3,23 and the split real place. Find its kernel V_*, certify whether it equals span(gamma), and if not obtain explicit basis characters and the possible correction ranks. This avoids a degree-12 class group computation if the sextic squareclass basis and its local symbols can be certified. Only then investigate the varying norm-squareclass dimension using the special principal pencil alpha_n and the shared elliptic descent witnesses. The fixed obstruction is not the whole parity mechanism; no claim that N_T can be evaluated without knowing prime support. The previous ray-class obstruction for universal multiplicative characters is not contradicted.

Standard reference for the Kummer sequence: Stacks Project tag 03PK, https://stacks.math.columbia.edu/tag/03PK. Remaining inputs are elementary ideal theory, ordinary S-Hilbert class field theory, and complex conjugation. No new code or numerical certificate in this note. Main, canonical paper and PR83 unchanged.
