# Exact norm-lifting sequence and saturation of all six relative unit directions (2026-12-06)

AI-authored deduction, independent review pending. Follows ROOT_PARITY_RING_INVOLUTION_DEFECT_2026-12-06.md. Both branches; all statements about ring-class ranks use the domain of the preceding ring genus theorem (in particular every sufficiently large index). This does not prove a parity-distribution theorem or Problem H. The novelty here is an exact norm-lifting obstruction, and a finite certificate that it vanishes on an infinite progression, not a new support-count identity.

## 1. Candidate norm space

Use the preceding notation: K, M=K(sqrt gamma), b=theta-t, T good reduced support in K, T_sp its subset split in M, X_K and X_M the ring genus Kummer spaces. Let L be the direct sum of the local K squareclass groups at S and real places. Write D_b and D_bg for the direct sums of local spans of b and (b,gamma), respectively. Let
    Y = {c in V_(T_sp)(K): c_w in span(b)_w at split exceptional places, c_w=0 at nonsplit exceptional places}.
Here V_A(K) consists of squareclasses with even valuations outside S union A. In particular Y is contained in X_K. The image of the field norm X_M -> X_K is contained in Y: at a good inert prime norm valuation is even; at a nonsplit exceptional place the norm of any local class in span(b) is square; at split places the two local classes sum into span(b). Conversely every c in Y is a global norm from M by the Hasse norm theorem: at nonsplit exceptional places it is square, at all inert good places its valuation is even (unramified quadratic local norm criterion), and at split places norm is surjective. Complex places impose no condition.

## 2. Obstruction to lifting a norm into X_M

Define C = coker(V_T(K) -> L/D_bg), with the map given by localization. For c in Y choose a representative y in M* whose norm has squareclass c. Such a y exists by section 1. We may arrange that y has even valuation at every good prime of M outside the support over T. Indeed at split K primes outside T the two valuations have the same parity because their sum is even; at inert primes the single valuation may have either parity. In both cases multiply y by a base element k with exactly the necessary valuation parities at these finitely many K primes and even valuations elsewhere outside S. Such k exists since Cl_S(K)=0. The extension M/K is unramified outside S, so restriction of k shifts both split valuations (or the single inert valuation) by the required parity. This operation does not change the squareclass of the norm. Thus y represents a class in V_(T_M)(M).

At each exceptional place w choose a local base squareclass z_w such that y*res(z_w) has local class in span(b) at every place above w. At a split place the two local y classes sum into span(b), so taking z_w to be either one makes both resulting classes lie in that line. At a nonsplit place the local norm of y is square. For a quadratic extension the kernel of the squareclass norm equals the image of base squareclasses, by Hilbert 90: if N(y)=d^2 then y/d=z/sigma(z), so [y]=res([d*N(z)]). Hence a correcting z_w exists there too. The ambiguity of z_w in each case is exactly span(b,gamma)_w, using the kernel of squareclass restriction. The same argument covers real-to-complex places, or split real places; complex base places have no condition.

Define partial(c) to be the class of (z_w)_w in C. This is independent of the local choices by definition of D_bg. Any two global norm lifts differ modulo squares by restriction of a base squareclass, again by the quadratic norm kernel identity just proved. If both lifts are in V_(T_M)(M), their base difference lies in V_T(K), by unramifiedness outside S, so their local corrections define the same class in C. The construction is additive in binary squareclasses. Vanishing of partial is exactly the existence of a global base correction in V_T(K) making all the local conditions hold. Therefore
    X_M --Norm--> Y --partial--> C
is exact at Y. Since X_K restricts injectively to M and restriction of the norm is 1+sigma, rank(1+sigma on X_M)=dim Y-rank partial. No surjectivity onto C asserted.

## 3. Dimensions from K only

As in the preceding ring genus note, the fixed K S-unit squareclasses form a Lagrangian in L. The annihilator of the localization of V_T(K) intersected with D_bg-perp is exactly the surviving K unit directions U_b that are also orthogonal to gamma at every exceptional place. Its dimension is 11-uhatK-g, where g is the gamma Hilbert rank on U_b. Thus dim C=11-uhatK-g.

Let a_sp count the exceptional places split in M where b is nonsquare. Let u_sp be the rank of the K S-unit matrix of Hilbert symbols at split exceptional places and residue characters at every prime in T_sp. Applying the same Lagrangian argument to V_(T_sp)(K) and the local allowed subspace consisting of span(b) at split places and zero at nonsplit places gives
    dim Y = |T_sp| + a_sp - u_sp.
There is no minus one here: Y is a norm-candidate squareclass space, not a class rank quotient by b. Thus
    max(0,dim Y - (11-uhatK-g)) <= rank(1+sigma) <= dim Y.
On the previously certified translated progression from 7P+T, uhatK=10,g=0, so the only possible lifting defect has rank at most one. Equivalently the single obstruction is evaluation of the local corrections against eta=2(1+theta^2) under the Hilbert pairing. Its vanishing is not established in general.

## 4. Full relative-unit saturation on original branch

The exact K-side computation at 8P gives uhatK=7,g=4, and combined rank 11 even when only the finite b-rows are used together with all fixed gamma rows. In the archived 11-element S-unit basis the finite b-rows are
    0,0,0,1264,1361,1792,512,734,174,1506
and fixed gamma rows (including its nonzero real row) are
    1172,1027,2005,1031,768,0,0,69.
The binary rank of the combined matrix is 11. This is certified in code/verify/ring_norm_lifting.py. By finite local persistence, retaining the seed finite-place rows gives a whole infinite arithmetic progression n=8 mod L8 on the original branch. L8 is not evaluated. It retains the rank 11, regardless of other support or the real sign. The ordinary b-matrix already contains these finite rows, and the enlarged one only adds rows. Hence uhatK+g=11, C=0, and Norm(X_M)=Y on the whole progression. The seed has good odd valuations which persist, so the ring genus formula applies.

Let h=6 be the number of nonsplit exceptional places for M/K (five finite and one real), and a_eq count such places where b has the nonzero squareclass gamma. Then e=h-a_eq and Delta_a=a_sp-a_eq. Combining the earlier d=e-g-1 and tilde_rho=|T_sp|+Delta_a+uhatK-uhatM with rank N=tilde_rho-d yields
    rank N = |T_sp|+a_sp-5+uhatK+g-uhatM.
When C=0, this equals dim Y=|T_sp|+a_sp-u_sp. Substitution proves uhatM=u_sp+6 on the original progression. All six additional relative unit directions are saturated there; this is not a claim that the total uhatM=14 (u_sp itself may vary). In general comparison gives
    rank partial = 5-uhatK-g+uhatM-u_sp,
so the six-direction defect 6-(uhatM-u_sp) equals dim C-rank partial.

## 5. Computation and limits

All 18 previously rigorously factored/verified rows were recomputed on the K side, with candidate dimensions and obstruction bounds in notes/data/ring_norm_lifting.csv. In all 18, dim Y=0, independently of any M-rank computation. Thus the earlier zero involution ranks are already forced by absence of candidate norms, not by a nonzero lifting obstruction. The 8P full-rank certificate uses only the rigorous seed factors and exact local computations. Three later complete factorizations from main:data/factorizations.json were also checked locally with exact product and SymPy primality tests (PRP for large integers, not all separately rigorously recertified here): 10P+T (|T_sp|,a_sp,u_sp,dim C)=(4,2,6,1), 11P+T=(3,2,5,1), 12P=(3,3,6,0). They too have dim Y=0, subject to primality. The 12P 119-digit factor has a previously supplied rigorous Magma certificate, but the extended replay does not separately certify all factors. No parity conclusion from these finite cases.

Original local executed source /mnt/data/ring_norm_lift/norm_lifting.py SHA256 5e9811253bc31f64b7709ab000e37c2e7d283ba0ba9e8a5694c206fbd2984676; output SHA256 ddb2ae642b3efa41e2501b314ceaec8ed09d2f2dc10dad114b5358a94ef25bfa. Archived Python source reconstructed from the preceding repository script plus the executed new loop and full-rank witness assertion, not separately rerun after reconstruction. The later three exploratory rows are documented here; extended source not committed.

On the obstruction-free progression, the involution rank is now a K-only invariant and all six relative unit directions are saturated. However dim Y still contains the full eligible support count. Stabilizing u_sp and a_sp merely reduces its parity to the original distinct-prime parity. No evenness theorem, pairing, parity variation, or exclusion of eventual W=-1 is proved. The 21 small examples have no nonzero norm-image direction and hence cannot test its parity in the growing regime. Main, canonical paper and PR83 unchanged.
