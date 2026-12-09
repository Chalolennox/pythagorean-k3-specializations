# All finite division levels have exposure exponent one half

AI-authored; independent review pending. Continues 03ea89f, 6bff1a8, c173600, b0ddd20 and 652d9ab. Strong neutrality on nP branch. The algebraic finite-level problem is resolved; actual orbit exposure and exact-neutral infinitude/finitude are still open. Main and PR83 unchanged. Actual local Python/SymPy computations: denominator norms for [2^j]Q explored; final proof needs only four direct modular certificates and small mod-ell image witnesses. Standalone script code/verify/neutrality_all_odd_saturation.py commit 75c3683659a72e6ea54aa125f7821516ef38e711 ran ALL UNIFORM ODD-PRIME CERTIFICATES PASS. No GRH/RH/Koblitz assumptions. Uses published theorem of Pedro Lemos, Serre's Uniformity Conjecture for Elliptic Curves with Rational Cyclic Isogenies, arXiv:1702.01985, Theorem 1.1 (abstract and publisher references checked). LMFDB 128.a2 = Cremona 128a1, https://www.lmfdb.org/EllipticCurve/Q/128/a/2, independently agrees with all odd images maximal, but no reliance on a database computation for proof.

## 1. Uniform height comparison on J

J: y²=x³-2x²+2x. Duplication homogeneous polynomials N=(X²-2Z²)², D2=4XZ(X²-2XZ+2Z²), degree4. Denote H(V)=2*canonical height (normalization limit h(x([2^j]V))/4^j). For all nontorsion V over any number field,
 h(x(V))-(10/3)log2 <= H(V) <= h(x(V))+(1/3)log20.
Proof: normalized archimedean max(|N|,|D2|)/max(|X|,|Z|)^4 <=20. Lower >=1/64: set Z=1, r=|x|. For r<=1 numerator modulus>=1. For r>1, if |x²-2|>=r²/8, numerator suffices. Otherwise r²<16/7, hence r<8/5, |x²-2|<2/7, and |x²-2x+2|>=4-2r-|x²-2|> 1/2. Denominator >2r >r^4/64. At infinity point ratio1. For nonarchimedean normalized pair, upper<=1; odd primes have no common zeros of the two homogeneous forms modulo p (if x²=2 and x²-2x+2=0, then x=2 and p=2), hence lower1. At 2, if v(x)<0 or v(x)=0 numerator normalized is unit; if v(x)>0 and v(x)!=1/2, v(N)=min(4v(x),2)<=2. For v(x)=1/2, if v(x²-2)<=3/2 then v(N)<=3; otherwise v(x²-2x+2)=v((x²-2)+4-2x)=3/2, giving v(D2)=4. Thus nonarch lower at 2 is 2^-4, independent of extension. Local height summation yields 4h(x(V))-log(2^10) <= h(x(2V)) <= 4h(x(V))+log20. Telescoping proves comparison. Every conjugate of t root of D(t)=t^6-30t^4-24t²-1 has |t|<6 by triangle inequality, t integral, so x(Q)=1-t has h<=log7. If [ell]V=Q with ell>=11, H(V)=H(Q)/ell², whence h(x(4V)) <= (10/3)log2 +16/121*(log7+log20/3) <4log2 (numerically 2.699844330603451). Exact inequality equivalent 7^48*20^16<2^242, checked by integer arithmetic.

## 2. Four denominator witnesses rule out all ell>=11

K=Q(t), degree6, L=K(sqrt Y,sqrt gamma), degree24, Y=(1-t)(1+t²), gamma=2t(1-t²). At each row below t0 is a simple root mod p; Y,gamma are units. Hensel supplies a degree-one place of K with completion Q_p. Every extension to L is unramified of residue degree f=1 if both units square mod p, otherwise f=2 (unique unramified quadratic extension). These denominator places need not themselves give eligible degree-one points of L. At each place x(4Q) has negative valuation by direct numerator/denominator test for double duplication: at r=1-t0, N=(r²-2)², d=4r(r²-2r+2); N4=(N²-2d²)² nonzero mod p, D4=4N(N²-2Nd+2d²)d zero mod p. Thus 4Q reduces O, x(4Q) valuation at most -2 since unramified integral valuation and equation forces even negative x-valuation.
p,t0,f,#J(F_p),#J(F_(p^f)), factorization:
7,4,2,12,48,2^4*3
103,66,2,108,10800,2^4*3^3*5²
257,146,1,240,240,2^4*3*5
96001,39864,2,96496,9216139968,2^6*3²*7*37*163*379.
Exact direct point counts; quadratic extension group order (p+1)^2-a_p². If [ell]V=Q and ell!=p, ell coprime residue group order, then 4V also reduces O, since [ell](4V)=4Q. On the formal group multiplication by an ell prime to p is an automorphism and preserves valuation of local parameter -x/y (series ell*T+O(T²), integral coefficients), so x(4V) has negative valuation at most -2. In fact only the reduction-to-O assertion is needed, not equality of valuations. Sum finite local height contributions across ALL places of L above the selected degree-one K place: local weights sum [L:K]/[L:Q]=1/6, thus p contributes >= log(p)/3 to h(x(4V)). All other terms in Weil height nonnegative.

For every ell>=11 except ell=103 or257, use primes 7,103,257; group orders only 2,3,5-smooth and distinct from ell. For ell=103 use 7,257,96001; for ell=257 use 7,103,96001. In each case group orders prime to ell and auxiliary primes distinct from ell. Product of the three primes >2^12, so h(x(4V))>4log2. Contradiction section1. This rules out Q in ell J(L) for EVERY ell>=11 without searching large auxiliary ell. For all integers k, R_k=Q-kP is also not ell-divisible: automorphism sigma of L over K(sqrt gamma) negates Q, fixes P. If ell V=R_k, then ell(V-sigma V)=2Q. Since ell odd, Bezout with 2 and ell gives Q in ell J(L), contradiction. No torsion-freeness assumption needed for this deduction.

## 3. Uniform mod-ell linear image contains SL2 over L

J is non-CM (e.g. good ordinary reductions p3 trace -2, Frobenius quadratic field Q(sqrt(-2)), and p5 trace -2, field Q(i); CM would embed in both endomorphism algebras of ordinary reductions). J has rational cyclic two-isogeny with kernel (0,0). By Lemos Theorem 1.1 cited above mod ell image over Q is GL2(F_ell) for every ell>37. For ell in 11,13,17,19,23,29,31,37 direct Dickson subgroup certificate: exhibit split semisimple element with projective order >5 (excludes nonsplit Cartan normalizer and exceptional projective groups A4,S4,A5), and nonsplit semisimple with nonzero trace (excludes Borel and split Cartan normalizer). For split element, projective order is order of eigenvalue ratio; any split non-scalar element in nonsplit Cartan normalizer is outside Cartan hence projective order2. For nonsplit element, off-diagonal elements in split Cartan normalizer have trace0. Thus Dickson classification forces image containing SL2; cyclotomic determinant surjective gives GL2. Exact witnesses ell, split Frobenius p, eigenvalue ratio order, nonsplit Frobenius p:
11,19,10,5
13,5,12,3
17,3,16,7
19,3,18,5
23,11,22,3
29,5,14,3
31,13,30,3
37,5,36,3.
Script verifies traces, distinct eigenvalues, orders, nonsquare discriminants and nonzero traces.

Normal closure L^gal lies in splitting field of D (degree dividing 6!) followed by square roots of all conjugates of Y,gamma, a 2-extension. Hence [L^gal:Q] has prime factors only 2,3,5. For ell>=11 image of G_(L^gal) in GL2(F_ell) is normal with index prime to ell (divides [L^gal:Q]), so it contains a Sylow ell-subgroup and all conjugates. The upper and lower unipotent groups generate SL2(F_ell), so the image of G_L contains SL2(F_ell). In particular acts irreducibly and contains central -I.

## 4. Affine transitivity and all higher levels

For R_k in J(L), let G_R,ell be the image acting on its ell-division torsor, choose origin to embed it in J[ell] semidirect linear image. Kernel of projection to linear image is a translation subgroup of J[ell], invariant under the irreducible SL2 action, so is either 0 or all of J[ell]. If 0, affine lift of central -I commutes with all affine elements (injective projection). Its unique fixed point (ell odd) is then fixed by all G_R,ell, giving a point V in J(L) with ell V=R_k, contradicting section2. Thus full translation subgroup mod ell and transitivity. Apply odd-tower lifting lemma of c173600, using -I in linear image, to give transitivity at all ell^a, every ell>=11 and every integer k. That lemma uses the actual ell-adic affine group and a limit of powers of a lift of -I, not an unproved lifting assumption.

## 5. Complete finite-level result

Combine with c173600 (all powers of 3,5,7), 6bff1a8 and 03ea89f (all dyadic powers), and coprime-degree lemma (division point fields of degrees a² and b² coprime for coprime a,b, hence compositum has degree product). For every m>=1 and every integer k, the division torsor [m]^-1(Q-kP) is Galois-transitive over L. Each eligible-division scheme S_(m,k) thus has a single Galois orbit over Q, with field degree24*m². Hence r_m=m and
 kappa_m=r_m/(2m)=1/2 for ALL m.
 In particular kappa_infty=1/2 exactly; stabilization of this orbit-count invariant already at level1. Does not assert joint adelic Kummer image of (P,Q) is surjective or its stabilization modulus1. All fixed-level exposure sums E_m(X)=1/2 loglog X+O_m(1) and exact Dedekind Euler-log decomposition have leading coefficient1/2. Algebraic Kummer decomposition cannot raise this finite-level coefficient.

The remaining issue is the limit exchange: actual orbit W(p)=I_p |R_p| is pointwise eventual limit along m=j!, but W_m(p) is not monotone, and O_m(1) is not uniform. Need quantitative control of high-order index/accessibility errors, including signed cancellation or an appropriate uniform integrability estimate. Even actual asymptotic half exposure would not itself prove neutrality infinitude (prime dependence and large-prime tail at height exp(O(n²)) remain). No new exact neutral index, no proof of either finitude or infinitude. All finite-level theorem proofs depend on the eligible field and prior verified small-level certificates, which await independent review; no new assumption about RH, GRH, Koblitz, or Serre uniformity conjecture. Lemos theorem is unconditional for this rational-isogeny class.
