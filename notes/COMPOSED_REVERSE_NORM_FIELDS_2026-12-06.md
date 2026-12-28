# Factoring sqrt(-3) and composing the two reverse norm fields (2026-12-06)

AI-authored elementary deductions, independent mathematical review pending. Owner asks whether sqrt(3) can be factored out and whether the two norm constructions can be composed. Builds on REVERSE_DISCRIMINANT_VARIABLE_QUADRATIC_NORM and SECOND_REVERSE_NORM_CONGRUENT_TWIST. No hypothesis about H, no root-number prediction.

Let F=Q(J), t=1-z, J: v²=z(1+t²), D=t^6-30t^4-24t²-1. Set c=-3, h=1+t, a=ch=3(z-2), b=-6t=6(z-1), A=9tv, B=z²(z-2), S=-3zD. The preceding identity is S=A²-aB²=N_(F(sqrt(a))/F)(A+B sqrt(a)).

## 1. Factoring the constant field and the norm tower

In the biquadratic field U=F(sqrt(c),sqrt(h)), choose sqrt(a)=sqrt(c)sqrt(h). Over F(sqrt(h)) the first norm becomes the constant-radicand norm
    S=N_(U/F(sqrt(h)))(A+B sqrt(h)sqrt(-3)).
The two squareclasses c,h are independent: h has simple zeros at z=2, v=±2, while c is a nonsquare constant. The constant field can therefore be factored out in a quadratic base extension. But the norm tower gives
    N_(U/F)(A+B sqrt(a))=S²,
not S. The element is in the quadratic subfield F(sqrt(a)), and the additional norm has degree 2. The same formula holds in any rational specialization where U is biquadratic; otherwise use the norm of the rank-four multiquadratic algebra if needed.

This is a genuine obstruction to retaining S itself, not just a defect of this choice of element. At the degree-12 closed divisor B_D with residue field L=Q(theta,sqrt((1-theta)(1+theta²))), a is square by the first identity and its nonvanishing coefficient B. The preceding no-quadratic-subfield result for L implies c nonsquare, and since a=ch, h has the same nontrivial class as c. Thus U is unramified there, with residue degree 2 at each place above B_D; the valuation of every U/F norm is even. S has valuation one. Neither S nor D (nor an odd power times a function of even order at B_D) can be a U/F norm. This is precisely why norm transitivity cannot recover the original discriminant to odd order.

## 2. Combine accessibility and eligibility fields

Set V=F(sqrt(a),sqrt(b)). The classes a,b are independent because their simple zeros are at the distinct pairs z=2,v=±2 and z=1,v=±1. The three quadratic subfields have radicands a,b,ab, with ab=18t(t+1) square-equivalent to 2t(t+1).
At B_D, a is square and b is nonsquare (the exact 2851 witness in the preceding note); ab is thus nonsquare. V is unramified there with residue degrees 2. It follows that neither S nor D is a full norm from V/F, although S is a norm from the first quadratic subfield. Norm transitivity again yields S² from the same element. Likewise the third quadratic field cannot give a norm of D (or S) because its residue at B_D is nonsquare. This excludes the direct full field norm, not products of separate norms (S already lies in the first norm subgroup) or other identities.

A positive composition identity exists because b-a=3z. For U0=sqrt(b)+sqrt(a) in V,
    N_(V/F(sqrt(b)))(U0)=b-a=3z,
    N_(V/F(sqrt(a)))(U0)=a-b=-3z,
    N_(V/F)(U0)=9z².
On the original orbit z=r², divide U0 by r to get relative norms +3 and -3 and total norm 9. Equivalently b=a+3r² is a norm from the constant-radicand quadratic algebra over Q(sqrt(a)):
    b=N_(Q(sqrt(a),sqrt(-3))/Q(sqrt(a)))(sqrt(a)+r sqrt(-3)).
If sqrt(-3) already lies in the base, use the split quadratic algebra interpretation. This identity couples the two radicands with the constant field. At any prime hit on the orbit a is square, so b is represented by x²+3r² over the residue field. This does not force b square, since a finite-field quadratic norm is surjective on nonzero values. The norm preserves no new split-prime parity.

## 3. Exact rational orbit witnesses

Replayed primality by trial division, t mod p, valuation of homogeneous F_n by integer division, and Euler characters using exact BigInt in connector environment. 
n | p | t mod p | v_p(F_n) | chi(c) | chi(h) | chi(a) | chi(b) | chi(ab)
2 | 4241 | 1061 | 1 | - | - | + | + | +
5 | 2851 | 2083 | 1 | + | + | + | - | -
For n=2 t=3/4 and F_2=-23*4241; F_2 mod 4241²=17888538. For n=5 t=34440/34969 and F_5 mod 2851²=1465414. At each chosen prime z, -3, and primitive denominator are units. Thus the n=2 specialization obstructs the compositum factoring sqrt(-3), while n=5 obstructs the compositum with eligibility. Both primes have odd valuation and residue degree 2 in the corresponding compositum, so the specialized S and D fail to be full norms. The identities themselves are exact symbol manipulations, not new Magma execution or factorization.

The useful distinction is between factoring a radical, composing relative norms (possible), and representing the original sextic by a full norm from a compositum (impossible in the stated cases). New even-degree covers or other non-norm arithmetic mechanisms are not excluded. Main and PR83 unchanged.
