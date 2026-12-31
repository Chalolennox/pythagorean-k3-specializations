# Elliptic quartic reduction: primitive squareclass obstruction and a new period-three reciprocity law

2026-12-17. Proof given, AI-derived; independent review pending. Checked PR93 head 590e410f6fe384c24a4bfce773d0e1d7abd79367, including concurrent split_ordinary_gamma_quartic_reciprocity.md, isogenous_sextic_cyclotomic_norm_reciprocity.md and elliptic_circle_zeta_transform.md sections7.2-7.3. Original odd nP branch. New exact period-three Jacobi relation and function-field obstruction to polynomial square extraction. No Liouville mean or sign-infinitude theorem. Main and PR83 untouched.

## 1. Weighted-degree reduction using the actual elliptic equation

Write X(nR)=2(c/d)^2, with positive odd coprime c,d and R=(2,4) on J':Y²=X³+4X²-4X. The equation of J' gives
    2 Z²=c^4+2c²d²-d^4,
where Z=sqrt(v-u)>0. Put w=cd, H=(c^4+d^4)/2. Here w is NOT the signed EDS w_m, although for odd n it equals |w_n|. Then
    u=w²-Z², v=w², H²=(w²-Z²)²+w^4,
    P=cd(d^8-c^8)/4=w(w²-Z²)H.
The signed F is exactly
    Z^12-6Z^10 w²-15Z^8 w^4+100Z^6 w^6-189Z^4 w^8+162Z² w^10-54w^12.
This is the previously established degree12 half-height polynomial, now combined with the ordinary coordinate factor. F*P has weighted degree17 in (Z,w,H) of weights (1,1,2), rather than the homogeneous degree34 in (c,d). The integer is unchanged, including its positive 6-free part and Liouville sign. Since w=cd and Z scales quadratically in c,d, this rewriting by itself yields no height saving or factorization of F.

## 2. The additional elliptic square root does not split the old discriminant divisor

Use the affine genus-one curve C: y²=h(x)=(x^4+2x²-1)/2, where x=c/d, y=Z/d² (either sign). Let
    G(x)=x^24-126x^20+111x^16-36x^12+111x^8-126x^4+1,
    P(x)=x(1-x^8).
Then F*P in the integer coordinates of section1 equals d^34*G(c/d)*P(c/d)/256. Here the notation P(x) is the affine polynomial, not the orbit point or normalized integer. The affine function f=G(x)P(x) differs from the signed integer product by a rational square on each specialization, before stripping 2,3.

G is irreducible over Q by exact polynomial factorization (replayed). For a root alpha let K=Q(alpha). At p=19, x=7 is a simple root: G(7)=0 mod19, G'(7)=9 mod19, h(7)=14 mod19, with (14/19)=-1. Hensel therefore embeds K into Q19 taking alpha to this lift. The image of h(alpha) is a nonsquare 19-adic unit; hence h(alpha) is not a square in K. Consequently
    Q[x,y]/(G(x), y²-h(x)) = K(sqrt(h(alpha)))
is a field of degree48. The ideal (G) in the affine coordinate ring of C is prime. In particular the extra elliptic equation does NOT factor G into two lower-degree rational zero divisors or make it a square. This argument is exact, not a numerical factorization over a floating number field.

There is a further geometric squareclass obstruction even over an algebraic closure. G, P and h are squarefree, gcd(G,P)=gcd(G,h)=gcd(P,h)=1, verified by exact gcd arithmetic. For h this also follows immediately from h' and h. In the smooth projective model of C the function x has two simple poles at infinity. The 33 distinct finite x-roots of G*P lift to 66 distinct unramified points, at each of which f has a simple zero. At each infinity f has pole order33. Thus the odd-valuation support of f has exactly68 geometric points. Any rational function g with f/g a square times a nonzero constant has the same odd-valuation support, so its degree as a map to P^1 is at least34 (each zero and pole divisor has degree deg g). In particular any polynomial representative g in the affine coordinate ring must vanish at all66 finite points, and have total pole degree at least66. Since pole orders of x,y at either infinity are1,2, respectively, no polynomial of weighted degree <33 in x,y can be such a representative. This is a lower bound for algebraic squareclass representatives, not a lower bound on the computational complexity of evaluating lambda at rational points. Rational denominators, different models, non-square identities and arithmetic relations on the sequence are not ruled out.

## 3. The quotient curve and why the w factor survives

Set r=y/x and s=(x²+x^-2)/2. Then
    r²=1+(x²-x^-2)/2,
    s²=(r²-1)²+1,
    x²=s+r²-1.
The fixed field of the involution (x,y)->(-x,-y) is Q(r,s): adjoining x recovers y=rx and gives the degree2 extension. This is the quotient carrying the half-height coordinates r=Z/w, s=H/w². One has exactly
    G(x)=64 x^12 D(1-r²),
    P(x)=4 x^5(1-r²)s,
    f=256 x^17 D(1-r²)(1-r²)s.
Hence in Q(C)^*/Q(C)^*² the product is represented by
    x D(1-r²)(1-r²)s.
The extra factor x is essential for descent of this squareclass over Q: if f were a fixed rational function times a rational constant and a square, applying the involution and dividing would make -1 a square in Q(C), since f changes sign. This is impossible because the function field is formally real (the curve has smooth real points). Thus the Liouville factor corresponding to cd cannot be removed merely by descending a rational squareclass to the half-height quotient. This is not a proof that no Liouville identity exists on the positive rational orbit; sign changes and non-square arithmetic relations can behave differently from equality of rational squareclasses.

## 4. New exact EDS congruence and period-three reciprocity

Let w_m=psi_m(P) be the signed integral EDS on J, with initial 0,1,2,3,-20. Then for ALL m>=0
    w_m=m mod12.
Proof by strong induction using
    w_(2k+1)=w_(k+2)w_k³-w_(k-1)w_(k+1)³,
    2w_(2k)=w_k(w_(k+2)w_(k-1)²-w_(k-2)w_(k+1)²).
The initial values satisfy the congruence. The odd polynomial evaluated on the indices is 2k+1. For the even recurrence the numerator on the indices is 4k. If k is even, the bracket is even, and w_k is even, so replacing all entries by their indices mod12 changes the numerator by a multiple of24. If k is odd, the squared entries w_(k+-1) are even; changing them by multiples of12 leaves their squares unchanged mod24, and changing the other entries by multiples of12 likewise leaves their products unchanged mod24. The even bracket is congruent to4 mod24, so multiplying by w_k rather than k leaves the numerator unchanged mod24. Divide by2 to finish the induction. The recurrence is used only beyond the initial values, where all referenced positive indices are smaller.

For odd n, the duplication formula gives
    w_(2n)/(2w_n)=(w_(n+2)w_(n-1)²-w_(n-2)w_(n+1)²)/4.
For n=1 use the initial values. The two even squared entries are unchanged modulo48 when replaced by their indices modulo12: (a+12j)^2-a² is a multiple of48 for even a. The other entries can also be replaced modulo12 because the squares are multiples of4. The numerator is therefore congruent to (n+2)(n-1)²-(n-2)(n+1)²=4 modulo48. Thus
    w_(2n)/(2w_n)=1 mod12  (n odd).
The quotient is the signed y(nP)w_n³. For odd n, |w_n|=cd: the t recurrence fraction has no common prime at good places by the strong divisibility law, and w_n is odd at the only bad prime of J. Then the curve equation y(nP)²=x(nP)(1+t_n²) gives
    |w_(2n)/(2w_n)|=Z H.
In particular ZH is coprime to6 and its character (3/ZH)=+1. The latter character is even, so the sign of the signed EDS ratio is immaterial.

As H=(c^4+d^4)/2, H=1 mod4, and H=1 mod3 when 3 does not divide cd and H=-1 mod3 otherwise. The preceding congruence or the formal order law at3 says 3|cd iff 3|n. Therefore
    (3/Z)=(3/H)=(-1)^1_(3|n).
At p|Z, p>=5, u=v modp so F=-54v^6 modp and (F/p)=(-6/p). Also (2/p)=1: the quartic equation at Z=0 gives (c²/d²+1)^2=2 modp. Thus for any odd positive divisor Z' of Z, the signed reciprocity law F=-1 mod4 on the odd branch gives (Z'/|F|)=(3/Z'). In particular the NEW exact period-three law is
    (Z_n/|F_n|)=(-1)^1_(3|n).
It holds at arbitrary valuation, without factoring the sextic; n=1 is harmless here (F=-1, Z=1), though the original P Liouville expression is undefined at n=1. This character measures the square-root numerator, unlike the earlier (U/N),(V/N),(H/N) relations. It is an extra weighted quadratic-character constraint, NOT a new evaluation of either split-cubic multiplicity sign or the joint Liouville product.

## 5. Accessibility check at both split populations

For p>=5 dividing F on the actual odd orbit, the reduced x=c/d is nonzero, G(x)=0 and h(x) must be square (indeed nonzero, since Z=0 would imply F=-54v^6). Thus the degree48 field supplies an exact additional root-level accessibility filter. At 19 all four G-roots fail it. At p=467 (two roots of D, P2), two of four G-roots pass; at p=83 (six roots of D, P3), four of eight pass. These are examples, not estimates of the proportions of primes in either full population. The selected root for an actual prime divisor always passes, so the new quadratic character at that selected root is automatically +1 and cannot be taken as an independent split-population parity measurement. Reduction in the number of possible targets is not control of the high-order accessible tail.

## 6. Replay and remaining target

Executed Python Fraction/SymPy arithmetic: exact irreducibility and gcds, resultant Res(G,h)=54^4=8503056, p19 simple nonsquare witness, root-level tests at19,83,467, exact rational points for 11 odd indices <=21 and all weighted integer and quotient identities. Independently checked the EDS congruence through100 and odd duplication ratios through49, and the new Jacobi relation at odd n<=21. All passed. The proofs of the congruence, prime ideal and squareclass bounds do not depend on the finite tests. No new large F factorization, no prime scan beyond the three explicit residue examples, no full CI or independent human review. The Liouville term lambda(|F| P0) (and even-valuation correction) remains open. Algebraic square extraction alone is obstructed; a useful next direction is to use the new exact period-three character together with the actual primitive EDS residues and the existing P2/P3 norm decompositions, without confusing a quadratic-character constraint with a Liouville evaluation.