# Affine-dilation separation of sextic prime support

2026-12-21. Exact algebraic/computational certificate, independent review pending. Original nP branch, J:y²=z³-2z²+2z, P=(1,1), t=1-z, D(t)=t^6-30t^4-24t²-1. F_n the primitive homogeneous value, A_n eligible distinct primes p>=5, I_n inert odd-depth primes, K_n=A_n triangle I_n, C_n=(-1)^|K_n|.

## 1. Non-torsion and canonical height orthogonality of the sextic boundary

The prior certificate horizontal_symmetric_difference_private_window_obstruction.md shows D irreducible and Res(D,(1-t)(1+t²))=-3456 nonsquare, so its 12 lifted zeros are one Galois orbit Z. Each Q in Z has -Q as a conjugate; P is rational. The conjugate invariance and bilinearity of the absolute Neron-Tate pairing therefore give <Q,P>=<-Q,P>=-<Q,P>, hence <Q,P>=0. All Q in Z have the same canonical height h_Z.

Non-torsion certificate: modulo 7 choose t=3, Q=(5,1); D'(t)=6 mod7, y nonzero, so this point lifts by Hensel to a sextic boundary point over Q_7. The reduction has exact order 12 (2Q=(1,1), 4Q=(2,2), 6Q=(0,0), 12Q=O). Modulo 23 choose t=18, Q=(6,8); D'(t)=9 mod23, y nonzero, reduction order 5 (2Q=(2,2), 3Q=(2,21), 4Q=(6,15), 5Q=O). Good reduction at both primes. Any torsion order N of a common Galois orbit of points would be divisible by 12 from the first reduction, while its prime-to-23 part would have to divide 5 from the second, by injectivity of prime-to-residue-characteristic torsion under good reduction. Contradiction. Hence h_Z>0.

For integers a,c>0 and b,d integers define affine pullback divisors Z_(a,b)={R:[a]R+bP in Z}. If R belongs to both Z_(a,b), Z_(c,d), write Q1=[a]R+bP and Q2=[c]R+dP. Then
    c Q1-a Q2=(bc-ad)P.
Pair with P: (bc-ad)h(P)=0, so bc=ad. Then c Q1=a Q2 implies c² h_Z=a² h_Z, so c=a, b=d. Thus all distinct affine pullback sextic divisors are disjoint, not just different unit-slope translates. The maps are finite on the elliptic curve and the divisors have disjoint geometric support. After excluding finitely many rational primes (spread out the two disjoint closed supports over a common localization of Z, or calculate resultants), their reductions are also disjoint. For any two distinct pairs (a,b),(c,d) with a,c>0, outside that finite set no prime can divide both F_(an+b) and F_(cn+d), at any positive regular indices. The same applies to the K support sets.

## 2. Exact intersection of K_n and K_(2n)

Doubling x formula on J:
    z(2Q)=(z²-2)²/[4z(z²-2z+2)].
Put z=1-t, q=4z(z²-2z+2), a=q-(z²-2)².
The homogeneous numerator of D(t(2Q)) is
    G=a^6-30a^4q²-24a²q^4-q^6.
Resultant Res_t(D,G)=62797644024401756790605084920608973921437531450884055105536, factorization
    2^36 * 19 * 229 * 797 * 7351 * 12113 * 363773 * 609613 * 9624457993 * 1386618529213.
If p>=5 divides F_n, primitive denominator v is nonzero mod p, and q is nonzero mod p (z=0 gives t=1 and D=-54; z²-2z+2=0 gives t²=-1 and D=-8). Thus the resultant bounds common prime support, including all eligible and raw correction primes.

For each odd prime p of resultant the gcd(D,G) over F_p is t-r. Table: p, r, Legendre(y²), Legendre(gamma(t)), Legendre(gamma(t(2Q))), gamma(t)=2t(1-t²):
    19             2             -1  +1  +1
    229            177           +1  +1  +1
    797            579           -1  -1  -1
    7351           3057          -1  -1  -1
    12113          7804          +1  -1  +1
    363773         601           +1  -1  -1
    609613         100992        +1  +1  +1
    9624457993     2327185928    +1  +1  -1
    1386618529213  70179983667   +1  +1  +1
The three negative lifts are not on J(F_p). All surviving p are 1 mod4, so I_n and I_(2n) are empty at them; common K requires both eligibility symbols +1. Candidates 229,609613,1386618529213. Last prime is excluded by the 2-isogeny descent homomorphism z mod squares on J: P has z=1 square, and r=70179983667 gives Legendre(1-r,p)=-1. Thus nP cannot reduce to such a point. (The same exclusion applies to 12113 though unnecessary for K.)

For p=229, ord(P)=36; z(nP) for n=1..18 =
    1,172,209,169,36,103,56,159,129,184,192,203,16,134,228,97,121,108.
The remaining nonidentity x values follow by negation. 1-r=53 is absent. For p=609613, ord(P)=304516=4*76129. Exact scalar checks:
    [304516]P=O; [152258]P=(140491,0); [4]P=(309381,606339).
The two lifts of r=100992 are (508622,±6351) modulo p, and [42950]P=(508622,603262). Their negative/positive form gives n=±42950 mod304516. Both eligibility symbols +1 and p=1 mod4, so p belongs to both K regardless of valuation depth. Hence exact:
    K_n intersect K_(2n) = {609613} if n=±42950 mod304516, empty otherwise.
No factorization of growing F_n is involved. The explicit residue classes have density 2/304516.

Reproduce resultant and table with SymPy:
    t=symbols('t'); D=t**6-30*t**4-24*t**2-1; z=1-t
    q=4*z*(z*z-2*z+2); a=q-(z*z-2)**2
    G=expand(a**6-30*a**4*q*q-24*a*a*q**4-q**6)
    print(factorint(resultant(D,G,t)))
    for p in (19,229,797,7351,12113,363773,609613,9624457993,1386618529213):
        g=gcd(Poly(D,t,modulus=p),Poly(G,t,modulus=p))
        r=int(-g.all_coeffs()[1])%p
        x=1-r; x2=(x*x-2)**2*pow(4*x*(x*x-2*x+2),-1,p)%p
        print(p,r,legendre_symbol((1-r)*(1+r*r),p),legendre_symbol(2*r*(1-r*r),p),legendre_symbol(2*(1-x2)*(1-(1-x2)**2),p))
Elliptic scalar checks use standard group law, with y-slope at doubling (3z²-4z+2)/(2v).

## 3. Consequence and limitation

The identity C_n C_(2n)=(-1)^|K_n union K_(2n)| * (-1)^[n=±42950 mod304516] records the only shared-prime contribution. If W is eventually constant, C_n C_(2n)=(-1)^n f(n omega)f(2n omega) by the original adjusted real carrier. Thus on the complement of two congruence classes the required parity comes entirely from disjoint correction primes. Any finite collection of distinct affine indices has pairwise disjoint support outside a computable finite set; this is a new structural generalization beyond fixed-lag support. Nevertheless disjoint supports can have correlated parities, and neither disjointness nor this exact periodic exception establishes spectral independence. No contradiction of eventual negativity is claimed. This reduction removes the common-prime mechanism for affine-scale comparisons, leaving the parity of the genuinely private prime packets as the next issue.
