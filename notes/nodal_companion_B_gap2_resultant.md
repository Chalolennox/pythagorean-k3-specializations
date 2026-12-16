# Gap-two B/B cancellation: global finite support and exact ternary overlap density

2026-12-16. Continues 97724c4, nodal_companion_fourth_norm_orbit_cancellation.md. Owner asks to solve gcd(B_n,B_(n+2)). Partial closure: every common inert prime other than 3 divides one explicit fixed 95-digit composite. The 3-component is fully resolved in natural density. The remaining composite is NOT factored, so no assertion that gcd is always 1 or 3. Main and PR83 untouched, independent review pending.

## 1. Exact global bound via addition resultant

Let G(x)=N(1-x), where N has coefficients (46647,11663,-92304,-11634,-54,-11640,92376,11665,-46665) in descending order. As in the previous note, for Q and Q+2P put x=x(Q), w=x(Q+2P); x(2P)=1/4. The integral biquadratic relation is
 q(x,w)=(4x-1)^2 w²-2(4x²+17x+8)w+(x-8)^2=0.
Homogenize separately in x and w to degrees 2,2. Set R(x)=Res_w(q,G(w)), of degree16, D=Res_x(G(x),R(x)). These are the same elimination as the previous note, but for fixed lag TWO directly, not the nearest-neighbor forcing resultant. At every odd prime p, if H_n,H_(n+2) both vanish modulo p, the two reduced projective x coordinates solve the homogeneous equations. Successive homogeneous Sylvester determinants imply p|D, also in the infinity chart. All relevant degrees are retained; the fixed integral biquadratic addition identity extends over O. Exact SymPy computation gives
 D=2^42 * 3^37 * 5^6 * 17 * 23² * 29² * 61 * 197² * 3581 * 1185819221 * C²,
 C=18724463851963152156266079366447759200824376227831616125218257083102457483705246439720278914727.
The displayed small factors were all tested prime (each <2^64), the product equality was checked exactly, and C is coprime to them. All listed primes except 2,3,23 are 1 mod4, hence irrelevant to B=mu(H). C is composite, as certified by Fermat witness base2: 2^(C-1) mod C = 4249772126499903508108604730855303876874328408961894036099997832341469592028497761624448573197, not1. C=3 mod4, hence it does contain an inert prime of odd multiplicity, but its accessibility in this overlap is not known.

At23, the orbit has exact order10. Exact affine finite-field walk gives G(x) residues at indices 1..9:
 2,18,21,15,8,15,21,18,2.
At O the homogeneous H value is 46647=3 mod23. Thus 23 never divides H on the original orbit. Therefore the unconditional global conclusion is
 gcd(B_n,B_(n+2)) | 3*rad_inert(C) | 3*C,
 where rad_inert(C) is the product of distinct p=3 mod4 dividing C.
No prime outside this fixed finite set can contribute to gap-two cancellation, regardless of the height of nP. This is significantly stronger than the observed small gcds, but the finite set is not completely resolved.

## 2. Exact ternary contribution: density 11/27

Use the established formal group at3 from nodal_companion_fourth_norm_gaussian_split.md: P reduces to order3, [3]P has formal depth1, and w([3k]P)/3 is a restricted analytic isometry with unit linear reduction. For 3 not dividing n, t is in 3Z3. Translation by81P preserves t modulo81, so v3(H_n) is fixed within each mod81 disc if <4. For n divisible3, the reciprocal coordinate s=1/t=-w²+O(w^4) shows translation by81P preserves s mod3^5; v3(H_n) is fixed if <5. More precisely on the two k=+/-1 mod3 discs, Nrev(s(3k))/9 has a unique simple root and valuation v3(k-kappa). Thus in a mod81 disc with n divisible3 and v3(H)>=5, v3(H)=5+v3(j-j0), where n=n0+81j and j0 is 3-adic. The conditional probability of an odd valuation is 3/4.

Executed exact homogeneous ladder computations on all 81 residues, truncating at4 or5 as appropriate, for the pair n,n+2. Exactly 30 classes have both valuations fixed odd:
 2,3,5,11,12,13,14,20,22,23,29,30,32,38,39,40,41,47,49,50,56,57,59,65,66,67,68,74,76,77.
All others have a fixed even valuation in at least one component except four classes:
 n=4 mod81: (1,>=5)
 n=6 mod81: (>=5,3)
 n=73 mod81: (3,>=5)
 n=75 mod81: (>=5,1).
In each exceptional class the variable valuation belongs to the index divisible3 and hence the preceding simple-root law applies; it is odd with conditional density3/4. This gives exact natural density
 density{n:3|gcd(B_n,B_(n+2))} = (30+4*(3/4))/81 = 11/27.
Finite 3-adic cylinders have their ordinary index densities, and the deepest unresolved root cylinders have density tending to zero. No prime-independence assumption and no inference about other inert primes is involved. This density also holds along either parity class by CRT. The finite numerical prefix check in the prior note is consistent, but not the basis of the result.

## 3. Remaining obstacle and executed verification

Actually executed in container: exact resultant, product reconstruction, primalities of the small factors, Fermat compositeness witness, affine orbit walk at23, modular Kummer ladder for the 81 ternary classes, and additional finite residue counts through modulus3^8. The composite was tested by SymPy factorint(limit=1000000), Pollard p-1 with bound1000000 and bases 2,3,5,7,11, and ECM with B1=10000, B2=100000 and 70 curves; none split it. A larger streaming ECM invocation was unavailable in the container; not claimed executed. Exact composite-ring polynomial Euclidean algorithm also gives a monic gcd of degree2 modulo C with unit pivots, so this procedure did not split C. This does NOT certify that C has only two factors or that its roots are orbit-accessible. Script code/verify/pr93_fourth_norm_gap2_resultant.py reproduces the exact algebraic and residue certificates, not the failed factorization search.

Next meaningful target: resolve C or prove its possible common-root residue classes incompatible with the dual-isogeny image and orbit accessibility, factor-free if possible. Once excluded, the gcd would be exactly 1 or3 with known relative densities. Until then only the global divisibility and exact ternary density are proved. Even resolving C would control overlap, not force infinitely many new inert primes in individual B_n, nor settle M_n=1. No full CI or independent review.
