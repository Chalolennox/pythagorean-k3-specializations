# Primitive ordinary clock arithmetic: isogeny splitting, residue restrictions, and exact Liouville reduction

2026-12-17. Proof given, AI-derived; human review pending. Continues relative_selmer_division_clock_zeta.md, split_cubic_growing_order_compensation.md and split_ordinary_primitive_harmonic_obstruction.md. Initial head d08279b58eaca2b9ee15f51080912166e818b9a6; refreshed head eb1edf83c2d1fd1aa8398e8011920f83c9a9a199. Original nP branch, good primes p>=5. No harmonic summability or full-tail theorem. Main and PR83 untouched.

## 1. Exact primitive core extraction without factoring the division values

Let w_m=psi_m(P) for J:y²=x³-2x²+2x, w_1=1,w_2=2,w_3=3,w_4=-20. Write W_m for |w_m| stripped of 2,3. Put
    D_r=prod_(p>=5:r_p=r) p^s_p,  s_p=v_p(w_r).
The good-prime valuation law is v_p(W_m)=s_p+v_p(m) if r_p|m, zero otherwise, with p coprime to r_p. Hence
    M_r=prod_(d|r) W_d^mu(r/d)
        =D_r * prod_(p>=5,j>=1:r=r_p*p^j) p.
Proof: v_p(W_m)=s_p*1_(r_p|m)+sum_(j>=1)1_(r_p*p^j|m), so Möbius inversion gives precisely the asserted exponents. The product M_r is an integer, and D_r is obtained by stripping the primes dividing the small index r from M_r (e.g. repeatedly divide by gcd with r). This does not factor any enormous division value. It extracts the primitive integer, NOT its Liouville sign.

## 2. The isogenous curve splits the primitive cores at odd and twice-odd orders

On J': Y²=X³+4X²-4X take R=(2,4). The dual isogeny J'->J sends R to P and has x-coordinate (X+4-4/X)/4. The 2-isogeny descent map x modulo squares (at (0,0), value -4) shows that for odd m, X(mR)=2(c_m/d_m)² with c_m,d_m positive coprime integers. Since t_m is 2-adically in 8Z_2, both are odd: otherwise t=1/X-X/4 has negative dyadic valuation. Consequently the following are the reduced original coordinates:
    u=(d^4-c^4)/2, v=c²d²,
    H_m=sqrt(u²+v²)=(c^4+d^4)/2,
    Z_m=sqrt(v-u).
The last square root is integral since x(mP) is a rational square. At m=1 all four positive quantities c,d,H,Z equal1.

For p>=5, if p|c then mR reduces to the nonzero kernel T'=(0,0), and if p|d then mR reduces to O. Thus these are exactly the two disjoint possibilities for mP to reduce to O. At the level of valuations v_p(c*d)=v_p(w_m). In the first possibility r_p(P) is odd, and the order of R mod p equals 2r_p(P); in the second the order equals r_p(P), since m is odd. The choice is fixed for all odd multiples of r_p(P). The formal depth in either coordinate is s_p+v_p(m). These claims also follow from the denominator v=c²d² and the coprimality of c,d.

Similarly p|H_m iff r_p(P)=2e for e|m and [e]P is a non-T nonzero 2-torsion point; p|Z_m iff r_p(P)=2e for e|m and [e]P=T. These are disjoint because v-u and u²+v² cannot both vanish modulo an odd p. At such a prime, mP is integral, w_m is a p-unit and v_p(w_2m)=v_p(y(mP)) by division-polynomial duplication. The identity y(mP)²=x(mP)(1+t_m²) then gives v_p(H_m) or v_p(Z_m) equal to s_p+v_p(m). This is valid at arbitrary positive depth, including exceptional s_p.

For odd e define four primitive integers C_e,B_e,G_e,T_e by taking the Möbius product over odd divisors of e of the 6-free absolute parts of c_m,d_m,H_m,Z_m respectively, then stripping primes dividing e. The same calculation as section1 shows exactly
    D_e=C_e B_e,     gcd(C_e,B_e)=1,
    D_2e=G_e T_e,    gcd(G_e,T_e)=1.
G_e contains precisely the primitive non-T half-order primes and T_e precisely the primitive T half-order primes, each with its actual s_p exponent. This is not a generic squarefree approximation or a finite-prime observation.

## 3. Prime classes and a relation between beta and gamma

At p|c, reduction of mR to T' gives (2/p)=(-1/p): the descent value at T' is -4, and x(mR) has rational squareclass2. At p|d, reduction to O gives (2/p)=+1 (the x-coordinate of a formal point has square unit). At p|H_m, (c/d)^4=-1 mod p, so p=1 mod8. At p|Z_m, mP reduces to T and the descent value x(T)=2 is a square in Qp since P has x-squareclass1. Thus the possible residue classes are
    C_e: p=1,3 mod8; B_e: p=1,7 mod8;
    G_e: p=1 mod8;   T_e: p=1,7 mod8.
In particular p=5 mod8 cannot divide either D_e or D_2e for odd e: 4|r_p. Also p=3 mod8 has r_p odd, since J has only T rational among its nonzero 2-torsion at such p and T has nonsquare descent value2, whereas all multiples of P have square descent value. This last conclusion holds at every good p in that class, not only odd e.

Write omega for distinct prime count, and define tau(e)=# {p|T_e:p=1 mod8} mod2. Then
    gamma(2e)=omega(G_e) mod2,
    beta(2e)=gamma(2e)+tau(e) mod2  (e odd).
For odd order e, beta(e) counts only p=1 mod8, with its two populations C_e and B_e. For odd n, the gamma(2e) contribution at n is the same coefficient that occurs as part of beta(2e) at n+-1 (because for even n+-1, 2e|n+-1 iff e|n+-1). Thus one common primitive hypotenuse spectrum occurs in a three-neighbor filter, with the T spectrum and the exceptional-depth bits still present. This restricts the separate populations arithmetically but does not prove their parity is sparse or that the abstract support-only interpolation is impossible for actual EDS bits.

## 4. Exact weighted parity and square-depth correction

Let lambda denote the Liouville function. For D_r let e_+(r),e_-(r) be the parity of the numbers of its primes of even positive s_p in classes p=1,3 mod4 respectively. Direct exponent comparison gives
    (-1)^beta(r)=lambda(D_r)*(-1/D_r)*(-1)^e_+(r),
    (-1)^alpha(r)=lambda(D_r)*(-1/D_r)*(-1)^(e_+(r)+e_-(r)),
where alpha=beta+epsilon and epsilon=e_-. Also
    (-1)^gamma(2e)=lambda(G_e)*(-1)^(#p|G_e with even s_p).
So the three primitive spectra are governed by two integer Liouville spectra (D_r and G_e), ordinary quadratic characters, and exceptional even primitive depths. The latter are genuine square-divisor phenomena at the primitive order, not the already controlled index divisibility correction.

For odd r there is an especially cheap exact character evaluation. All even w_m are even and odd w_m odd, by induction in the division-polynomial recurrence. Ward's identity w_(m+2)w_(m-2)=4w_(m+1)w_(m-1)-3w_m² gives w_(m+2)w_(m-2)=5 mod8 for odd m, so w_m=m mod8 by induction from 1,3. At 3 the reduction order of P is3 and w_3=3; the standard formal valuation law gives v_3(w_m)=v_3(m). Consequently the signed 6-free part of odd w_m is m/3^v3(m) mod8. Let sigma_r be the product of the signs of w_d with mu(r/d) nonzero for d|r, and I_r=M_r/D_r, the small imprimitive prime product of section1. For odd r,
    D_r = sigma_r*c_r*I_r^(-1) mod8,
    c_r=ell if r=ell^j for an odd prime ell!=3, and 1 otherwise.
Indeed the corresponding Möbius product on the signed residues m/3^v3(m) equals c_r, as follows by taking valuations at each prime of r. Thus both (-1/D_r) and (2/D_r) at odd orders are recoverable from the EDS signs and small-index arithmetic. No factorization of D_r needed for those characters. This does NOT evaluate lambda(D_r). Literature: Silverman-Stephens, The sign of an elliptic divisibility sequence, arXiv:math/0402415, treats signs of the signed recurrence, not the Liouville values of primitive terms. The primitive divisor theorem (Everest-McLaren-Ward, arXiv:math/0409540, discussing Silverman's theorem) guarantees existence of a primitive prime for sufficiently large orders, not odd parity in any of our classes.

## 5. One exact Liouville object for the whole coordinate product on odd indices

Let U,V,H be the positive 6-free parts of |u|,sqrt(v),sqrt(b). They are pairwise coprime. On odd n define
    P_n=U V H=|c*d*(d^8-c^8)/4|_(6-free).
(The denominator4 divides the numerator for odd c,d.) The ordinary coordinate product Q_n of the preceding notes satisfies
    Q_n=lambda(P_n)*(-1/(U V))*(-1)^j_n,
where j_n counts positive even valuations at p|U and p|H, and positive even valuations at p|V with p=1 mod4. This is a direct local exponent check: the U factor is -chi4(p)^e, V factor -chi4(p), H factor -1 because p=1 mod8. Comparing with lambda and chi4 yields precisely the stated corrections. Thus a single degree-ten homogeneous polynomial in the isogenous square-root coordinates encodes the remaining ordinary weighted parity; its square-depth factors remain necessary. The algebra does not relate its Liouville value to the split sextic product, nor does it give a mean estimate on the thin orbit.

## 6. Executed replay and boundary

Local Python Fraction/SymPy execution verified the odd EDS congruence and 3-depth at 50 indices n<=99, exact primitive extraction/residue restrictions/odd-core congruence through order14, and all isogeny coordinate and primitive decomposition identities for odd e<=11 (D_2e through22). Coordinate Liouville identity checked at n=3,5,7,9,11. Used exact products and finite factorint for small examples, not new independent large-prime primality certificates. Observed primitive G_e and gamma:
    e   G_e                         gamma(2e)  T_e          beta(2e) tau
    1   1                           0          1            0        0
    3   41                          1          7            1        0
    5   49081                       1          23           1        0
    7   1476087601                  1          39889        1        0
    9   28585854142441              0          3923833      0        0
    11  32383819387240952672281     0          204734091383 1        1
At e=11 the T bit breaks the initial equality beta(2e)=gamma(2e). No extrapolation. See replay code. No new prime-cutoff scan, root-number engine, full CI or independent review.

Remaining task: a bound on the actual Liouville parities of D_r and G_e and on even primitive depths, or a joint estimate with the split tail. Neither congruences, isogeny splitting, nor the primitive divisor theorem bounds the required harmonic sums; in particular the two primitive Liouville spectra have not been proved summable. The earlier compensation inequality is unchanged in status.