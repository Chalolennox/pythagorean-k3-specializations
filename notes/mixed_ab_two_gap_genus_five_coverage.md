# Two moving square-root coordinates: genus-five coverage theorem and exact local lifting

2026-12-17. AI-derived proof, independent review pending. Continues mixed_ab_variable_gap_reflected_selector.md, mixed_ab_rotation_principal_selector.md, joint_quartic_character_norm_ideal.md. Initial PR93 head c6b681871e0991c5867198f19d9bc78f2a6089f9. Original odd branch, good primes p>=5 outside23. New sufficient coverage condition for every nonexceptional square target when the reduction subgroup is large, including odd-index restrictions; exact local lifts; two-gap norm budget. No global simultaneous selector, mixed parity evaluation, or Problem H theorem. Main and PR83 unchanged.

## 1. Exact quotient recovery

For a selected p|N_n, b=B(-t_n) is a nonzero square. Seek odd indices i=n+k,j=n+l with x(iP),x(jP) units and x(iP)=b*x(jP) mod p^e. Each x(mP) is a rational square, so r_i/r_j supplies a root of b. Unlike the single-target mechanism, neither x-coordinate is prescribed individually.

Executed exact Python finite-field point additions at the previous accessible/inaccessible witnesses and the three smaller archived selected primes. For p<=12113 enumerated the full subgroup of P, with odd index restriction (if the order is odd, every residue admits an odd index). For p=2479847 used only the first10000 nonzero multiples (5000 odd indices), found20 ordered coordinate-value pairs, and verified the displayed pair by independent binary multiplication. No exact full reduction order claimed for this p. All nine tested cases succeed:
 p,n,b,ordP (blank means not determined),distinct unit x values searched,number of ordered coordinate-value pairs,witness i,j
307,3,150,163,81,44,237,165
12281,5,8178,1534,384,23,233,109
2479847,7,2203277,,5000,20,2873,9
2089,377,1,527,263,263,1,1
2477,25,494,1192,298,78,229,3
1229,329,711,616,154,33,257,27
1229,137,845,616,154,42,67,19
12113,2125,8507,3069,1534,372,1339,1
11369,263,6685,1422,356,17,283,15
Counts are of distinct ordered x values (denominator determines numerator), not pairs of all group elements. Each pair satisfies the target equality and both indices are odd. The first three primes fail the direct target condition; 11369 has a target on J outside <P>. The three larger selected primes in the four archived fully factored odd F values have NOT been tested for quotient accessibility. Reused the prior prime certificates; no new prime scan.

## 2. Genus-five parameter curve and the exact exceptions

Let J':Y²=X³+4X²-4X and R=(2,4), dual isogeny sends R to P. The genus-one quartic V: s²=f(z)=z⁴-2z²+2 is birational over F_p to J' by
 X=2(z²-1+s), Y=2zX, inverse z=Y/(2X), s=X/2-z²+1.
The smooth projective models are isomorphic. Its z² is the x-coordinate of the dual image in J. For a square b choose h in F_p* with h²=b. The curve C_b has function field defined by
 s1²=f(z), s2²=f(h z).
Its two projections to V are (z,s1) and (hz,s2). For b!=1 and b²!=-1 the two quartics have disjoint simple root sets over the algebraic closure: the squared roots of f are 1+-i, and the ratios of these are 1,+-i. The fiber product is geometrically connected and is a degree4 cover of P1, branched at the eight distinct roots, with two points of ramification index2 above each. Riemann-Hurwitz gives 2g-2=-8+16=8, so g=5. Each projection to V is degree2 and ramified. z=0,infinity account for at most8 geometric points of C_b.

The exceptional b=1 has trivial quotient with i=j=1. The b²=-1 case is excluded from the genus-five theorem. On our discriminant orbit exact polynomial resultants are Res(D,B(-t)-1)=1579284=2²*3³*7*2089 and Res(D,B(-t)²+1)=437884381268=4*139457*784981. Thus the latter exception is restricted to the two listed good rational primes (no assertion they actually hit the selected orbit). Exact SymPy resultant computations executed. For all nonexceptional b, a point of C_b with finite nonzero z gives unit coordinates x1=z², x2=b z².

## 3. Uniform subgroup and parity coverage via connected Lang covers

Let U=<2R> inside J'(F_p), d=[J'(F_p):U]. Odd-index multiples are precisely the coset R+U. The map Lang=Frob_p-1 on J' is a separable etale isogeny with kernel J'(F_p). It factors through the quotient J'/U, giving a finite etale Galois cover of J' of degree d and group G=J'(F_p)/U. A rational point Q of J' lifts to an F_p-point of J'/U exactly when Q belongs to U: choose T with Lang(T)=Q; the coset T+U is Frobenius fixed iff Q in U. Translate the base of the cover by R to select R+U. Pull back this translated cover separately along each projection C_b->V=J', and take the joint cover W of C_b. Its degree is d². To apply Hasse-Weil it is essential to prove W geometrically connected; an assumption of statistical independence would not suffice.

Proof of geometric connectedness. Over the algebraic closure the translated Lang covers are connected etale abelian covers with group G (translation changes no geometric character). The geometric monodromy image of the joint cover is a subgroup of G×G. If proper, there is a nontrivial character of prime order ell of G×G annihilating that image. Equivalently the pullbacks to C_b of two geometric etale characters of the two elliptic curves sum to zero, at least one nonzero. Each individual pullback is injective on such characters: a nontrivial connected degree-ell etale cyclic extension of the elliptic function field cannot be contained in the ramified degree2 extension giving C_b. This is true also for ell=p because the covers are etale.

For odd ell apply the involution of C_b changing the sign of s1 and fixing s2. The first projection changes by the hyperelliptic involution of the genus-one quartic (translation composed with inversion), which acts by -1 on geometric abelian etale characters; the second projection is unchanged. Subtract the two relations. Twice the first pullback is zero, impossible at odd ell unless both characters vanish. For ell=2, over the algebraic closure the three nontrivial unramified double covers of a genus-one quartic with four branch roots a1,...,a4 are represented by adjoining sqrt((z-ai)(z-aj)), with the complementary pairs giving the same squareclass. Indeed the divisors are even, and the three distinct nonzero squareclasses exhaust the two-dimensional geometric unramified quadratic character group. For the second quartic use its own four roots in the z-line (scaling by h changes only a square constant). On C_b a rational function of z becomes square iff its squareclass is in the span of f(z) and f(hz), by the elementary biquadratic extension criterion. Since the branch sets are disjoint, the product of representatives from the two elliptic quartics, at least one nontrivial, has a partial two-element support in one branch set, and cannot be in this span (which has all or none of each four-element set). Hence no mixed order-two relation either. This proves geometric connectedness, including noncyclic G and even d. Standard inputs: Lang isogeny and etale covers of an elliptic curve; Riemann-Hurwitz; Hasse-Weil for smooth projective geometrically connected curves. No numerical point-count assertion used to establish the theorem.

Since W->C_b is etale, g(W)=1+4d². Therefore
 #W(F_p) >= p+1-2(1+4d²)sqrt(p).
At most8d² points lie over z=0 or infinity. In particular the following sufficient criterion holds:
    p+1 > (2+8d²)sqrt(p)+8d².                 (*)
Under (*) there exists a rational point of W away from these excluded fibers, hence both images on J' lie in R+U. Their dual images are odd multiples of P and their x-coordinate quotient (taking the second as numerator) equals b. This proves local ratio coverage for EVERY nonexceptional square b, not just b=B(-t_n), when (*) holds. The number of suitable C_b points is at least [p+1-(2+8d²)sqrt(p)-8d²]/d² because the rational fibers of the Galois cover have d² points. This is not a count of distinct odd index pairs, although it guarantees existence.

Since #J'(F_p)=#J(F_p)<=p+1+2sqrt(p) and ord(2R)>=ord(P)/2, d<=2(p+1+2sqrt(p))/r_p. Thus r_p/p^(3/4)->infinity is sufficient asymptotically, or a sufficiently large fixed multiple of p^(3/4) for all sufficiently large p. For example r_p>=8p^(3/4) suffices for sufficiently large p. This order condition is not established for all relevant discriminant primes. No GRH or independence assumption is used. Exact independent group counts at the small witnesses:
 p,#J',ordR,d,criterion
307,326,326,2,false
12281,12272,3068,8,false
2089,2108,1054,4,false
2477,2384,2384,2,true
1229,1232,1232,2,true
12113,12276,3069,4,false
11369,11376,2844,8,false.
At 2477 and 1229 the theorem already guarantees the nonexceptional square ratio coverage, even though the corresponding single-selector odd-index targets were inaccessible. In the other examples existence was verified by actual subgroup enumeration, not inferred from (*).

## 4. Prime-power lifting

For a nonexceptional b, a pair of unit coordinates from C_b cannot have both ordinates on J zero modp because the two quartics have disjoint roots. At least one x-coordinate is therefore etale as a function on its reduction disk. If s_p=v_p(psi_(r_p)(P))=1, hold the other odd index fixed and vary this index by L=lcm(2,r_p) times j. The formal logarithm identifies j in Z_p with the entire depth-one formal subgroup; L/r_p is a p-unit. The equation x(iP)-b*x(jP)=0 has a unique solution per lifted digit in the moving index, since b and the fixed coordinate are units and the moving ordinate is nonzero. Thus any regular accessible pair with at least one ordinate nonzero lifts to every p^e. At exceptional depth s_p>1 the initial equality modp^s_p is an additional condition; the same argument lifts thereafter. The two gap congruences must still be compatible across primes to obtain one simultaneous global selector.

Executed memoized signed EDS recurrence modulo p², with independent evaluation at the lifted index, for four of the formerly inaccessible cases. The numerator was varied and the denominator fixed:
 p,n,i,j,r_p,w_r modp²,initial digit,next digit,slope,lift digit,new numerator i'
307,3,237,165,163,40831,4,263,259,128,41965
12281,5,233,109,1534,137780539,749,2028,1279,7489,11488359
1229,329,257,27,616,398196,514,256,971,707,435769
11369,263,283,15,1422,114917852,5430,5613,183,4257,6053737
All w_r values have valuation exactly1; all slopes nonzero; all final congruences directly checked modulo p². These tests lift the ratio beyond depth one, regardless of whether p² divides the particular F_n. They are not computations of new prime factors of F.

## 5. Uniform two-gap norm budget

This is an extension of the previous one-gap height argument. Work in the fixed field L=Q(alpha,eta) of degree48. Let Q be the image on J of the point (2alpha²,4alpha eta) on J', with x(Q)=1-theta. For fixed k,l and either sign epsilon=+-1 put
 f_(k,l,epsilon)=x(epsilon Q+kP)-B(-theta)*x(epsilon Q+lP).
All x values exist and are nonzero: if epsilon Q+mP were O or T, Q would be rational, whereas x(Q) is irrational. The two x values are squares in L by the dual isogeny formula, and B(-theta) is nonsquare in L by the archived character independence. Thus every f is nonzero, even k=l. Write num(f) for the integral numerator ideal, i.e. product of prime ideals with exponent max(0,v_q(f)). Let R_(k,l) be the product of the absolute norms of these two numerator ideals. This is a positive nonzero integer depending only on the gaps.

For an actual odd n, any p^e dividing the selected divisor of N_n where BOTH shifted x-coordinates are p-adic units and their quotient equals B(-t_n) modp^e gives valuation>=e of one of these f at the degree-one prime q in the selected I_n. Indeed the ideal gives alpha=c/d,eta=Z/d² modq^e, so Q reduces to nP or -nP modq^e (the y-coordinates are units at discriminant primes; their squares agree). The elliptic group law on the good smooth proper model respects reduction modq^e even at intermediate infinity; the final x-coordinate is regular at both target integral points, so the congruences hold. Hence the selected prime-power divisor divides R_(k,l). The absolute logarithmic height of x(epsilon Q+mP) is O(1+m²) by the canonical height quadratic form, and log Norm num(f) <= [L:Q] h(f). Thus
 log R_(k,l) << 1+k²+l².
For one adaptively chosen pair with |k|,|l|<=H the captured log norm is O(1+H²), and collecting all such pairs the lcm of the captured divisors has logarithm O((1+H)^4), uniformly in n. If log N_equal>=c n² on a subsequence, a single pair of sublinear gaps cannot capture it, and all pairs with H=o(sqrt(n)) cannot capture it. This last implication is conditional on the stated lower bound, not a theorem on actual N_equal. This bound is proved via ideal heights, not a newly executed resultant scan.

## 6. Remaining obstacle and checks

Two moving coordinates give genuine local recovery and a rigorous large-order coverage criterion, in contrast to the direct single-coordinate obstruction. Still open: coverage for small-order exceptional subgroups, at the two exceptional ratios, and a globally compatible choice of two indices over the entire selected divisor (or a family of selectors whose construction requires no prior factorization). Independent local solutions cannot simply be pasted by CRT when their reduction-order moduli share factors. The local constructions also do not provide the mixed Artin parity or its distribution without support information. Actual computation: Python/SymPy resultants, finite-field subgroup additions, independent group counts and modular EDS lift replay, all passed after correcting a local script syntax error. No full CI, independent review, new large prime factorizations, explicit conic or global quartic reciprocity evaluation.