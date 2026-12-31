# Beta tail: exact dyadic reciprocity and mixed Kummer strata

2026-12-17. Proof given (AI-derived), independent review pending. Read current PR93 head 703a0f3d366eec656f42b461ad93d9136d86de8f, ordinary_primitive_isogeny_liouville_reduction.md, isogenous_sextic_cyclotomic_norm_reciprocity.md, zero_twist_index_two_kummer_exclusions.md, split_ordinary_gamma_mod128_carry.md; PR92 head 6e4ad161d3d333ff71b695426bc921a94c93b124 and its KUMMER_AFFINE64_STABILIZATION_INDEX_PROOF_2026-12-01.md, KUMMER_AFFINE32_CHARACTER_INDEPENDENCE_2026-11-29.md, KUMMER_LEVEL16_CERTIFICATES_2026-11-29.md. No Problem H or full-tail closure. Main and PR83 untouched.

## 1. Exact normalized EDS character at every index

Let w_m=psi_m(P), J:y^2=x^3-2x^2+2x, P=(1,1); w_1=1,w_2=2,w_3=3,w_4=-20. Write m=2^k u with u odd. The prior Ward congruence gives w_m=W(m) mod64, W(m)=m for 4 not dividing m and -5m otherwise. We extend it to normalized units at arbitrary depth:
    v_2(w_m)=k,   w_m/2^k = u*3^(1_(k>=2)) mod8.
For k=0,1 this follows from the mod64 congruence. For even m the twice-even Ward recurrence is
    w_(2m)=w_m [w_(m+2)w_(m-1)^2 - w_(m-2)w_(m+1)^2]/2.
The bracket is 12 mod32 for m=2 mod4, and 4 mod32 for m=0 mod4, by substitution of W (all residues modulo32 checked; W periodic modulo32). Thus each doubling raises the depth by exactly one, and multiplies the normalized unit by 3 or 1 mod8 respectively. This proves the identity by induction on k. At 3 the exact valuation is v_3(w_m)=v_3(m), from good reduction, r_3=3 and w_3=3. For W_m=|w_m| stripped of 2,3, the Jacobi character is therefore
    (2/W_m)=(-1)^(1_(4|m)) (2/W_u).
Absolute value does not affect this character; removing 3 has the same effect at m and u.

## 2. Entire weighted p=5 mod8 population resolved

The previous isogeny primitive reduction proves that for p=3 mod8 the order r_p is odd, and for p=5 mod8 it is divisible by4. For completeness: at p=3 mod8 J has unique nonzero rational 2-torsion T, which cannot belong to <P> by x-squareclass descent (2/p)=-1. At p=5 mod8, full rational 2-torsion on J and the two-descent coordinate x(P)-1-i=-i nonsquare show P is not a double and so cannot have odd order. If r=2e with e odd, eP reduces either to T (impossible by x-squareclass descent) or a non-T 2-torsion point (impossible by the odd-index quartic norm, whose primes are 1 mod8). Hence 4|r.

For p=3 mod8 its valuation in w_m equals its valuation in w_u, by the good-prime division law. For p=5 mod8 no such prime divides w_u. Applying the Jacobi quotient above consequently yields the all-index theorem
    sum_(p=5 mod8) v_p(w_m) = 1_(4|m) mod2.
This is a multiplicity parity, not a distinct-prime parity.

Define the primitive weighted bit delta_5(r)=sum_(p=5 mod8,r_p=r) s_p mod2 with s_p=v_p(w_r). Mobius inversion of the last identity and of the exact valuation law gives
    delta_5(r)=1_(r=4)+sum_(p=5 mod8,j>=1:r=r_p*p^j) 1   in F2.
Thus
    sum_r delta_5(r)/r <= 1/4 + sum_(p=5 mod8) 1/[r_p(p-1)] < infinity
by the already proved all-prime index-valuation estimate. The entire weighted primitive spectrum is harmonically summable, not just its divisor-summed periodic sign.

Write beta_5(r)=# {p=5 mod8:r_p=r} mod2 and e_5(r)=# {p=5 mod8:r_p=r,s_p positive even} mod2. Then beta_5=delta_5+e_5 in F2. Hence the only remaining harmonic obstruction in beta_5 is the even primitive depth (elliptic Wieferich) spectrum. If b_5(m) denotes the distinct-prime count in this class modulo2, the pointwise formula is
    b_5(m)=1_(4|m)+sum_(r|m)e_5(r)+sum_(p=5 mod8:r_p|m)v_p(m) mod2.
The last term has convergent actual-integer tail. On odd n exactly one of n-1,n+1 is divisible by4, and no p=5 mod8 divides w_n. Their entire contribution to Q_n is therefore -1 times the e_5 and index-digit factors at n-1,n+1. All statements are exact and hold on both comparison cylinders. Do not drop e_5: p=29, r_29=12,s_29=2 is an explicit counterexample to absence of exceptional primes. For r=4q^j with odd prime q and j>=1 the only possible imprimitive contribution has p=q and r_p=4, since p is coprime to its order. w_4=-20 shows that delta_5(4q^j)=0 unless q=5, in which case it is 1. On the comparison cylinders these 5-divisible orders are inactive. No analogous vanishing of distinct parity is claimed.

## 3. Exact local Kummer classification of two mixed strata

On p=1 mod8 put k=chi(zeta_8)=(-1)^((p-1)/8) and l=chi(sqrt2)=2^((p-1)/4), interpreted as +/-1. These are independent of the choices of primitive eighth root and sqrt2. J':Y^2=X(X+2-2d)(X+2+2d), d=sqrt2, R=(2,4), T'=(0,0). For the three standard full two-descent coordinates, signs at R are (1,k,k). Indeed chi(2+d)=chi(2-d)=k, by 2+d=(zeta16+zeta16^-1)^2 and Frobenius acting on zeta16 by exponent p; the square root changes sign exactly when p=9 mod16. The signs at T' are (1,kl,kl), since chi(1+d)=kl via (1+zeta_8)^2=zeta_8*d*(1+d), and (1+d)(1-d)=-1. For each nonkernel nonzero 2-torsion point the first coordinate sign is kl (the x-coordinate is -2+-2d). Consequently if kl=-1, none of the three nonzero 2-torsion points are doubles. The full rational 2-primary group of J' is then C2 x C2. If (k,l)=(+,-), R is a double and therefore has odd order; so P has odd order and ord(R)=ord(P). If (k,l)=(-,+), the descent signs of R and T' coincide and R-T' is a double; hence the exact 2-primary component of R is T', ord(R)=2ord(P), and P has odd order. These statements are unconditional at every prime in the two mixed classes. In the (-,-) class neither R nor R-T' is a double, so P cannot have odd order (odd order would force the 2-primary component of R to be O or T'). The (+,+) class remains mixed and is where deeper Kummer information is needed.

Via the primitive isogeny notation C_e,B_e,G_e,T_e of ordinary_primitive_isogeny_liouville_reduction.md, the (+,-) class is forced into B_e, and (-,+) into C_e. The latter two classes therefore cannot contribute to gamma or even-order beta at any depth. K=Q(zeta8), K(zeta16) and K(sqrt(sqrt2)) are independent quadratic extensions of K: p=17 has k=+,l=-, so the latter character is nontrivial and distinct from the former, which is nontrivial by cyclotomic theory. Both extensions are Galois over Q, and the two signs are conjugation invariant. Chebotarev gives each of the four (k,l) classes density 1/16 among rational primes, with p=1 mod8 imposed. In particular the two forced odd-order populations together have density 1/8 among all primes. This does NOT assert density after restricting the odd order to be coprime to 5,17 or any other odd prime. Also their raw prime-side reciprocal-order sum diverges, since r_p<=p+1+2sqrt(p) and a positive-density Chebotarev class has divergent prime reciprocal sum. It does not imply divergence of the parity-reduced beta harmonic sum.

## 4. Executed checks and further work

Executed Python/SymPy portions archived together in code/verify/pr93_beta_dyadic_kummer.py, commit 4a3c75c14573ecee79d954f07d4030ed9024f6ca. All 128 Ward residues, normalized units and 2,3 depths through index 200, complete finite factorizations through index18, and exact orders of P,R at all 2384 primes p=1 mod8 below 100000 passed. Exact orders checked using scalar multiplication and each prime divisor of the claimed order. Counts by (k,l) and B,C,T,G,higher (higher means 4|r_p):
    (+,+) 32 32 367 49 107
    (+,-) 601 0 0 0 0
    (-,+) 0 595 0 0 0
    (-,-) 0 0 0 301 300
The zero T count in (-,-) is only a finite observation; no exclusion theorem for that cell is asserted. No new primality certificate for large EDS factors, no full CI or independent review. 

PR92 already supplies the level64 affine Kummer stabilization for P and the level16/32 torsion-cyclotomic information. It does not automatically give the joint distribution of the marked R half-point and the selected prime-ideal characters; that is the parked gamma task. Next beta task: p=1 mod8 distinct parity (including the two forced odd-order strata), and exceptional e_5. The previously established gamma reciprocity and p=3 mod4 epsilon reduction remain valid within their stated scope. The present theorem eliminates a weighted beta population but does not establish full Q approximation, original sign infinitude, or Problem H.
