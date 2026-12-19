# Triple norm intersection and exact inert-parity invariant

2026-12-18. Continues translated_triple_twist_cancellation.md and triple_eligible_support_and_cubic_norm.md. AI-derived, independent review pending. No absolute-sign infinitude asserted.

## 1. A positive-density triple population with completely disjoint tame supports

Use the translated orbit Q_j=jP+T, t_j=u_j/v_j primitive, v_j>0. Write F_j=v_j^6 D(t_j), U_j=u_j+v_j, H_j=v_j^8 N(t_j), where D and N are the sextic and octic in full_circle_nodal_transfer.md. Put F*=F_n F_(n+1) F_(n+2), T*=product of U_j H_j over these three indices.

The affine biquadratic relation at lag k=1,2 is P_k(t,s)=0, where
```
P_1=s²t²-2st+4s+4t-3
P_2=16s²t²-24s²t+9s²-24st²-2st+40s+9t²+40t.
```
For P_0 use s-t. These follow by eliminating y from addition by P and [2]P=(1/4,-5/8). More explicitly, for z=1-t,w=1-s,r=z([k]P), f(z)=z(z²-2z+2), eliminate using (((w+z+r-2)(z-r)^2-f(z)-f(r))^2-4f(z)f(r))/(z-r)^2; substitute and take primitive numerator. The identity holds projectively by closure, including coinciding coordinates and infinity.

For B=t+1 or N(t), calculate the six integers C_(k,B)=Res_t(D(t),Res_s(B(s),P_k(t,s))). All are nonzero. A p>=5 dividing F_i and B_h(t_j), |i-j|<=2, divides the appropriate C. Indeed F_i cannot vanish at infinity since homogeneous D is monic there; the inner resultant is the homogeneous resultant in s at fixed degrees and also detects a common root at infinity. Thus only the finitely many prime divisors of these integers can occur in gcd(F*,T*) for any defined triple. No factorization of the large integers is required.

Exact values:
```
k B  C
0 U -54
0 H 16495818200862523668617040619300251576576
1 U -2399868
1 H -2739985889200508437971984875706816191108761487180579216075901428800342351004402630720368124648448
2 U 11471456056356
2 H -718029995234714591404596370076013023868342995516200824229673210977763681557699266307383592656096228726779132307181051717627934177968118956152818171904
```
At anchor t=(-7,31/49,161/961) the exact gcd table (rows F_j, columns pairs U_i,H_i) is
```
(6,54) (2,54) (6,54)
(6,54) (2,54) (6,54)
(6,54) (2,54) (6,162)
```
and gcd(F*,T*)=472392=2^3*3^10. Hence no tame prime intersection at the anchor. Let S be the finite set of p>=5 dividing any C, and B0=lcm(L, ord_p(P): p in S), where L=863378784 from the triple-agreement proof. J has good reduction at each p in S. On n=2 mod B0 the three reductions equal the anchor reductions, so no p in S can divide both products. Restrict to 1/1000<z(Q_(n+1))<1/25: by the earlier triple theorem these are certified agreement blocks, and by irrational rotation their exact density among all starts is mu/B0>0 (mu as in that theorem). On this set gcd(F*,T*) has only prime divisors 2,3. B0 is finite but not evaluated; large resultant factorization is unnecessary for the existence claim. This is disjointness of direct support, not statistical independence.

## 2. A parity invariant on ALL certified agreement blocks

Define sigma(Z) as in translated_triple_twist_cancellation.md: (-1)^(number of p>=5, p=3 mod4, with odd v_p(Z)). For all selected triples, the real middle z is in (0.001,0.04), and both neighbor z values from the addition formula lie between 0 and 3; for the upper bound use (1+0.283)^2/(0.96)^2+1<3. Thus |t|<2 throughout and D(t)<0. The congruence cylinder fixes v2(F)=1 and F/2=1 mod4 at all three positions, since D(t)=2 mod8 for odd t and v is odd. At 3, the anchor valuations are (3,3,4) and persist under t perturbations modulo 27: writing D=(t²-1)^3-27t²(1+t²), both cube arguments are 0 mod3 and differ by 27, so the cube difference is divisible by 3^6, as is the second term difference. The primitive denominator is a unit at 3. Therefore
```
sigma(F_n,F_(n+1),F_(n+2)) = (+,+,-)
sigma(F*)=-1=sigma(H_n H_(n+1) H_(n+2)).
sigma(F* H_n H_(n+1) H_(n+2))=+1.
```
The collective inert odd-valuation parities of sextic and octic agree on both real sheets, even though their tame supports are disjoint on the subpopulation in section 1.

The original local factors are f=(-,-,+), so f_j sigma(F_j)=-1 at each of the three positions. Set
```
Delta_j = product_(p>=5 dividing F_j) [(-1)^[gamma(t_j) square mod p] * (-1/p)^v_p(F_j)]
W_j = -Delta_j
```
on these blocks. Eventual negativity requires Delta_j=+1 at each position of every sufficiently late selected block. This is an exact residual parity: a prime contributes -1 iff eligibility and the condition (p=3 mod4 and odd valuation) have different truth values. The collective sigma-invariant is perfectly compatible with eventual odd DISTINCT eligible parity, and does NOT itself prove a contradiction.

## 3. Actual same-prime reciprocity link, and a recurring local counterexample to identifying the two characters

For p>=5 dividing F_j and outside the exceptional nodal prime, the nodal identity makes d a nonzero square mod p. The translated squareclasses give [d]=[-U_j H_j], hence (H_j/p)=(-U_j/p). At such a root, (t²-1)^3=27t²(1+t²), so
```
-(1+t) = 3 * ((1+t²)/(1-t)) * (3t/(t²-1))².
```
Both (1+t²) and (1-t) have translated squareclass 2, and v is an odd square, so
(H_j/p)=(-U_j/p)=(3/p).
This is a genuine character invariant on inherited primes, but it is independent of whether gamma(t_j) is square.

A concrete p=83 witness occurs recurrently in the M=864 middle residue cylinder, even with n=2 mod L enforced. The following middle indices m=3 and m=9 modulo 39*83 (order of P mod83 is 39) give:
```
m     t mod 83   D(t) mod 83²   (gamma/83)   (H/83)   sigma_83(F_m)
3       65           3320          -1          +1          -1
9       18            664          +1          +1          -1
```
Both D values have valuation exactly one, so sigma_83=-1 in both; the eligible parity changes. The orbit modulo 83² has period dividing 39*83 by the good reduction formal kernel. CRT works because gcd(L,39*83)=3 and both m values are 3 mod3. Both progressions have positive-density visits to the selected real interval (and to either sheet). Direct mod83 addition gives the twin triples' (t,U/v,N(t),D(t)) residues:
```
2   76   77  53 37
3   65   66  44  0
4   12   13  50 10
8   38   39  36 67
9   18   19  59  0
10  41   42  11  8
```
Thus 83 is absent from all six twist factors on BOTH subpopulations: it changes eligibility without changing the octic/quadratic character or even intersecting the twist support. Under eventual W_m=-1, on the first progression (ineligible 83) the residual Delta_m away from 83 must be -1, and on the second (eligible 83) it must be +1. This yields a concrete recurring compensation requirement on OTHER discriminant primes, not a proof that their parity cannot compensate.

## 4. Verification

Exact SymPy resultants, rational anchor gcds, valuation checks, and modular orbit additions reproduced the values above. No large-resultant factorization completed or needed. Independent CAS/reviewer and full CI pending. No claim of independence from disjoint supports; the remaining target is to prove nonneutrality of Delta infinitely often (the same-prime invariant alone cannot do this).
