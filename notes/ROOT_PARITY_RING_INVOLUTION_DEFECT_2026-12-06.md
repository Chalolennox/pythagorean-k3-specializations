# Involution descent defect and genuinely relative ring genus characters (2026-12-06)

AI-authored proof, independent mathematical review pending. Continues ROOT_PARITY_RELATIVE_RING_CLASS_GENUS_2026-12-06.md. Both branches. The new deduction concerns the Galois involution on the ring genus character spaces, not a further numerical lower bound on class ranks. No parity-distribution or Problem H conclusion.

## 1. Involution and descent

Use K,M=K(sqrt gamma), b=theta-t, T_F the reduced good support of beta=v theta-u, V_T(F) the squareclasses with even valuations outside S union T_F. Let X_F be the subspace locally in span(b) at each finite S and real place. These define the elementary ring-class extensions, with dim X_K=tilde_r_A+1 and dim X_M=tilde_r_B+1, by the preceding ring genus theorem. Work where an odd good valuation exists; the theorem also holds if the splitting involution in its central extension proof comes from a real place of F becoming complex in F(sqrt b). This latter case covers both n=1 seeds in both fields (negative real theta; gamma positive there, b negative). No assertion for specializations with neither kind of ramification. Every sufficiently large index is covered by F.18.

Restriction i:X_K -> X_M is injective because its only possible nontrivial kernel is gamma, which is not in X_K at positive real theta where b>0 and gamma<0. Let sigma be the involution of M/K and N=1+sigma on X_M, so N^2=0. X_M is sigma-stable since the support and conditions are stable.

Every invariant M-squareclass descends from K. Indeed if c in M*/M*2 is invariant and nontrivial, M(sqrt c)/K is Galois of order four, either cyclic or biquadratic. At the positive real theta embedding M is complex. Complex conjugation gives an order-two lift of the nontrivial M/K automorphism. This is impossible in C4, so the extension is biquadratic and c is the restriction of a K-squareclass. The trivial class descends too.

Let Z be the subspace of V_T(K) whose local class at each exceptional finite and real place lies in span(b,gamma). Then X_M^sigma=i(Z), with kernel <gamma> on Z. To see this, at a nonsplit exceptional place restriction on squareclasses has kernel span(gamma), so the inverse image of the line span(b) in M is span(b,gamma) in K. At split places the same description holds with gamma zero. Outside S the fixed extension is unramified, hence restriction preserves valuation parity at each prime above a K-prime. Thus any descended class meeting the M support restrictions meets the K support restrictions and conversely. Complex places have no squareclass conditions.

Consequently define d=dim X_M^sigma-dim X_K=dim Z-dim X_K-1>=0. Rank-nullity for N gives
    tilde_rho = dim X_M-dim X_K = d + rank N.
Moreover N(X_M) is contained in i(X_K): the class of the M/K field norm of any x in X_M belongs to X_K. At split exceptional places the norm sums the two local classes in span(b), at nonsplit places it sends the span of the base element b to squares. At good primes outside T valuation parity remains even; the real conditions follow by the same split/nonsplit norm rule. Restriction of the field norm is 1+sigma. Hence sigma acts trivially on X_M/i(X_K), the character dual of the mod-two relative Picard norm kernel (quotient by b cancels). A canonical exact sequence of binary spaces is
    0 -> X_M^sigma/i(X_K) -> X_M/i(X_K) -> N(X_M) -> 0.
This distinguishes relaxed exceptional descent from genuinely non-invariant characters.

## 2. Bounded defect and explicit formula

Let e= sum_w (dim span(b,gamma)_w-dim span(b)_w) over finite S and real places, counting precisely the places where gamma is not in span(b). Let U_b be the kernel of the enlarged unit obstruction over K, including all good support residue restrictions. Let g be the rank on U_b of the local gamma Hilbert-symbol map at exceptional and real places. The Lagrangian duality of the preceding note gives
    dim Z - dim X_K = e - g,
    d=e-g-1.
Indeed enlarging the local allowed subspace D_b to D_bg by dimension e decreases the annihilator unit space U_b by g dimensions; the rank-nullity formula for the two local restriction maps gives the stated difference. Five of the seven S-primes and one real place of K are nonsplit in M. Thus 0<=d<=5, universally in the domain of the ring genus theorem. At positive real theta gamma contributes one to e because b>0. This correction is determined by the exceptional squareclasses and the enlarged K-unit kernel, not the rank of the M-character space.

## 3. Independent 18-row evaluation

Executed local Python/SymPy certificate: recompute the eleven fixed S-unit squareclass basis and their Hilbert-symbol rows with b, recompute gamma Hilbert rows, and evaluate e by local squareclass comparisons. The gamma rank on U_b equals rank(stacked b and gamma rows)-rank(b rows). All good valuations in the 18 archived members equal one (factor products rechecked, large prime primality from rigorous Magma transcript), so no extra conductor rows are needed. Use independently Magma-verified r_A,r_B to obtain rank N by subtraction. This is an independent computation of the descent defect, not a separate direct enumeration of X_M or its sigma action.

Results in notes/data/ring_involution_defect.csv (branch 0 original, 1 translated): d equals the observed rho in ALL eighteen rows, so rank N=0 in every row. Thus all initial relative characters descend from K with relaxed exceptional-place constraints; the early sample never enters the non-invariant-character regime. This explains their small relative ranks without suggesting that these ranks remain small.

At 7P+T the e-vector in the seven S-prime order followed by negative and positive real theta is [1,1,1,0,1,0,0,0,1], sum 5. The surviving K-unit direction eta=2(1+theta^2), represented by (2a)*delta with a=1-theta, has all nine gamma Hilbert symbols +1. Hence g=0 and d=4. The previously certified translated progression has uK=uhatK=10, so U_b is exactly the eta line there. Its finite exceptional squareclasses are fixed; e is also constant since the only nonsplit real place has b>0 always. Therefore on the whole progression d=4 and
    tilde_rho = 4 + rank N.
In particular tilde_rho>=4 and its parity there is exactly rank N mod 2. On the earlier original-branch 256-eligible-prime CRT progression, tilde_rho>=242 by the ring genus formula and uhatM<=14, Delta_a>=0. Therefore rank N>=237, so the involution is provably nontrivial there. These are structural statements about different regimes, not evidence for parity variation.

## 4. Why the obvious involution pairing does not decide parity

Over F2 every representation of C2 is a direct sum of trivial one-dimensional blocks and two-dimensional Jordan blocks for sigma. Rank N counts the number of two-dimensional blocks, which need not be even. Even an invariant nondegenerate alternating form on X_M by itself is insufficient: the two-dimensional regular module with swapped basis has the standard invariant alternating form but rank(1+sigma)=1. In order to deduce evenness by a pairing argument one would need an additional condition, e.g. an appropriate nondegenerate invariant pairing B such that B(x,sigma x)=0 for every x, making B(x,(1+sigma)y) alternating. No such pairing/condition has been established for these character spaces. The involution is actually trivial on the relative quotient, so merely pairing relative characters by sigma cannot solve parity. This is an obstruction to a particular naive argument, not a theorem that no pairing or arithmetic relation could exist.

After simultaneous stabilization the root number equals C*(-1)^(d+rank N); the bounded d can be fixed as above by retaining the unit kernel and exceptional conditions. On the translated saturation progression d=4 is already fixed, so the unresolved growing component is rank N. Neither the zero ranks of the early sample nor the large lower bound on another progression imply that its parity varies. Do not increase the CRT rank bound as a substitute for a parity theorem. No Problem H advance asserted.

## 5. Reproducibility and limitations

Local script /mnt/data/ring_involution/involution_defect.py SHA256 5566fea440201e1abb6979e0176904a453dd14b59bc3d263bbf0b2d6d74ceb47; stdout SHA256 5a4f39ac8f259c42c1dc8f768b7099a5ee22e5daa5ddd4f65530f178dda609cd. Repository script code/verify/ring_involution_defect.py is reconstructed from the previous archived forced-unit source and the executed tail, with stronger assertions for the seed, real ramification at n=1, and rank N=0; not separately executed after reconstruction. CSV is transcribed from the observed output. No new M-unit computation, no direct ring-class algorithm, no new prime scan. Independent mathematical review pending. Main and PR83 unchanged.
