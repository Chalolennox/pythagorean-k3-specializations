# Relative unit lattices and capitulation reduction of the complete special value

AI-derived; independent review pending. Continues d701d94, 67e3064. New exact unit norm index via capitulation, regulator factorization with specified logarithmic coordinates, cancellation of all torsion and torsion-norm factors in the four-field ratio, and divisibility of new 2-capitulation dimensions. Gives a simpler arithmetic product and its normalized limit under prior GRH, but no summable positive-excess estimate, no closure of inert negative tail, no positive/split tail or exact-neutral infinitude/finitude. Main and PR83 unchanged. Actual Python/SymPy checks of 80 coordinate determinants and 24 formal exponent identities; no actual class-group/regulator or L-value calculation.

## 1. Exact unit norm index and sign obstruction

Notation H is one of L,F_l,M_l,B_l from d701d94, E=HK, K=Q(sqrt(-3)). E/H is nontrivial quadratic finite-unramified for large odd l outside fixed exceptional set. Let r=r1(H), s=r2(H), n=r+2s; E has n complex places. U_H units, mu_H roots of unity, h_H class number, R_H regulator in usual weighted logs (real log abs, complex 2 log abs). Let c_H=|ker(j:Cl(H)->Cl(E))|, j ideal extension. Since norm after extension is squaring, kernel elementary abelian 2-group; write c_H=2^k_H.

Lemmermeyer, The Ambiguous Class Number Formula Revisited, Theorem1 eq.(2), https://arxiv.org/pdf/1309.1071, p.1 text and screenshot checked, gives # strongly ambiguous classes = h_H 2^(r-1)/[U_H:N U_E] for this finite-unramified quadratic extension, with r infinite ramified places. Every invariant fractional ideal of E is extended from H because all finite ramification indices are 1. Hence strongly ambiguous classes equal im j, of size h_H/c_H. Exactly
 [U_H:N U_E]=2^(r-1)c_H.
In particular c_H>=2 if r=0 (Hilbert 94 in this setting). This is an application of Chevalley's formula, not a new general class number theorem.

At every real place E is complex and norms are positive; at every finite place all units are local norms because E/H is unramified or split. Hasse norm theorem (also explained in Lemmermeyer's Theorem1) gives U_H intersect N E^*=U_H^+, the totally positive units. Let sigma_H be rank of the unit signature image in F2^r, interpreting minus as1. Then [U_H:U_H^+]=2^sigma_H. The obstruction to a totally positive unit being a norm of a UNIT is
 [U_H^+:N U_E]=2^(r-1-sigma_H)c_H.
Do not confuse norm of an arbitrary field element and norm of a unit. If r>0, all units of H have absolute norm sign +1: the finite-unramified quadratic Artin character on a principal ideal equals sign of field norm (88b2628), and a unit has trivial ideal. Thus sigma_H<=r-1. This does not force signature rank maximal or every totally positive unit to be a unit norm.

## 2. Relative regulator with exact normalization

Define t_H=[mu_H:mu_H intersect N U_E]. It is 1 or2 since squares of base roots of unity are norms; if r>0 it is 2 (mu_H={+1,-1}, and -1 is not a norm). Set
 i_H=[U_H/mu_H : (N U_E)*mu_H/mu_H]=2^(r-1)c_H/t_H.
Let U_E^0={u in U_E:N u in mu_H}; this is the kernel on free unit lattices (not necessarily exact norm one). Its rank is s because rank U_E=n-1 and norm image has rank r+s-1. At each of the s complex places of H, choose one of its two complex places upstairs. Define R_H^- as absolute determinant of the s by s matrix of 2 log|u| at these chosen embeddings, for a basis of U_E^0/mu_E; if s=0 set R_H^-=1. Sign choices of the complex pairs and lattice bases do not affect the determinant. This is a specific relative regulator convention, not silently equated with every literature normalization.

Exact identity:
 R_E=i_H R_H R_H^-.
Proof by log coordinates. Norm T maps the E log hyperplane to H log hyperplane by retaining the singleton coordinate above a real place and summing the two coordinates above a complex place. It maps the E log lattice onto a sublattice of index i_H in H log lattice. Choose a basis of this image, lifts to E unit log lattice, and a basis of the kernel; together these are a basis since the image is free. On hyperplane coordinates with one coordinate deleted, the map taking the first r+s-1 base norm coordinates plus one second coordinate of EACH complex pair is an integer unimodular coordinate map: omitted last norm coordinate follows from sum zero, and the first coordinate of each pair follows from its sum and its second coordinate. Choose the omitted E coordinate to be the first coordinate above the last base place. Under this map the lattice basis matrix is block triangular, with determinants i_H R_H and R_H^- on diagonal. Taking determinant proves formula without unspecified powers of2. Equivalently covolumes give the same answer: norm Jacobian on hyperplanes is 2^(s/2)*sqrt((r+s)/n), kernel covolume is 2^(s/2)R_H^-, and full/base covolumes sqrt(n)R_E and sqrt(r+s)R_H.

Define q_H=[Cl(E):im j]=h_E c_H/h_H, and T(H)=h_H R_H/(q_H R_H^-). Then old C(H)=(h_H R_H/w_H)^2/(h_E R_E/w_E) equals
 C(H)=2^(1-r) t_H (w_E/w_H²) T(H).
This completely eliminates independent norm-index variables, leaving the class quotient index and explicitly defined relative unit determinant. The class quotient includes 2-primary capitulation effects; no assertion it equals the kernel of norm on all of Cl(E).

## 3. All torsion factors cancel in four-field ratio

Use affine full image for sufficiently large odd l over L and over LK (from previous open-image results). F_l/L has degree l² and stabilizer GL2 in G=GL2(F_l) semidirect V. Stabilizer has full normal closure in G: conjugating by translations and taking commutators with scalar -1 produces all V. Therefore F_l contains no nontrivial Galois intermediate field over L. Any root of unity generates a Galois extension of L, hence mu_F=mu_L; the same over LK proves mu_FK=mu_LK. Both F and L have real places, so t_F=t_L=2.

B_l/M_l has group V of odd order l². The commutator subgroup of affine G contains V (same scalar argument); all abelian subextensions of B/L therefore lie in M. A root of unity adjoined to L generates an abelian extension, so mu_B=mu_M, and similarly mu_BK=mu_MK over LK. The torsion norm obstruction is also identical for M and B. For zeta in the common mu_M=mu_B, if zeta is N_(BK/B) of a unit, take N_(BK/MK) and commute norms to see zeta^(l²) is N_(MK/M) of a unit. Since the quotient mu_M/(mu_M intersect N U_MK) has exponent<=2 and l² odd, zeta itself is a unit norm downstairs. Converse is by inclusion. Thus t_B=t_M. This uses the exact odd-degree base change, not an estimate of the number of roots of unity.

Consequently in the old four-field C_l ratio all t and w factors cancel exactly. Since r_F=4l,r_L=4,r_M=r_B=0, put
 T_l=T(F_l)/T(L) * (T(M_l)/T(B_l))^(1/D_l), D_l=(l²-1)(l²-l).
Then C_l=2^(-4(l-1)) T_l, and complete special value becomes
 L_l(1)=pi^(-4(l-1)) T_l.
This is a simpler exact class quotient / relative regulator expression, with no discriminant, roots-of-unity or separate unit norm index. Prior normalized GRH estimate yields
 log T_l=4(l-1)log pi+O(l/sqrt(log l)), T_l^(1/l)->pi^4.
No new rate on the positive excess; target remains sum_l (loglog(3l))^beta/l * max(0,log T_l-4(l-1)log pi)<infinity. The normalization has changed but the analytic problem is equivalent.

## 4. Exact restrictions on variation of capitulation kernels

For any odd-degree base change H'/H among F/L and B/M, E'=H'K, ideal extension and norm commute with the capitulation maps (disjoint quadratic base change; standard ideal norm identities, including ramified primes). Thus extension maps C(H) into C(H') and norm maps back. Since norm after extension is raising to odd degree, on elementary 2-group C(H) it is identity. Hence C(H) is a direct summand and c_H divides c_H'. In particular k_F>=k_L and k_B>=k_M. No analogous simple statement for arbitrary class numbers.

More in B/M: the V-action on C(B) is defined by the Galois action, and C(B)^V equals the image of C(M). Indeed inclusion gives fixed classes, and for a V-fixed class c the extension of its norm to M is product over V of conjugates, equal to c^(l²)=c. Over algebraic closure of F2 the V-module is semisimple (odd order); its weights are all characters of V. GL2 acts transitively on the l²-1 nontrivial characters, so their multiplicities in C(B) after scalar extension are equal, say m_l>=0. Hence
 k_B-k_M=(l²-1)m_l.
This is an exact discrete restriction on the new capitulating classes, not a bound on m_l. It does not identify the GL2 invariants of C(B) with C(F), since that extension degree is even. Do not use semisimplicity for GL2 in characteristic2. In particular one cannot infer equality or cancellation between k_F-k_L and (k_B-k_M)/D_l. Nor does discreteness of these indices control the real-valued relative regulator ratio.

## 5. Verification and remaining limitation

Executed Python/SymPy exact coordinate determinant checks for all 80 signatures 0<=r,s<=8 excluding (0,0), including kernel basis tests, and 24 formal exponent cancellation checks at l=3,5,7,11,13,17,19,23. All PASS. These test the lattice normalization and algebraic exponents, not units/class groups of the large number fields. No actual class number, regulator, or L-value computations. The key remaining issue is a uniform estimate of the combined quotient class number times regulator ratio to error much smaller than O(l/sqrt(log l)), or a collective positive-excess bound. Classical capitulation and unit norm formulas alone do not give this. Product convergence, inert negative tail and exact-neutral infinitude remain open.