# Direct sextic–octic mutual norm bridge on the translated orbit

2026-12-18. Continues translated_triple_twist_cancellation.md, triple_norm_intersection_invariant.md and translated_octic_boundary_large_prime_parity.md. AI-derived, independent review pending. This is an exact algebraic/norm link between the two disjoint tame prime populations, not a proof of absolute-root-sign infinitude.

## 1. Nodal difference of squares before reduction modulo a prime

Keep A=(1-t²)/(1+t²), B=2t/(1+t²), f(x)=x³+4Ax-8B, x*=144-6B/A, d=f(x*), and let r=3B/A. Direct polynomial subtraction, not only a congruence, gives
    f(x)-(x-r)²(x+2r)=(4A³+27B²)/A² * (x-2B/A).
Since x*+2r=144, this gives
    d=144(144-9B/A)²+(4A³+27B²)/A²*(144-8B/A).
Using 4A³+27B²=-4D(t)/(1+t²)^3 and d=64N(t)/((t²-1)^3(1+t²)), clear denominators:
    N(t)+(9t²+t-9)D(t)=729(t²-1)(1+t²)(8t²+t-8)².
This is an exact degree-eight identity; it explains the previous nodal-square residue mechanism and holds over the rational circle wherever the seed is defined.

## 2. A symmetric quadratic norm relation on translated points

Use primitive t=u/v with v>0, F=v^6 D(t), H=v^8 N(t), U=u+v, C=9u²+uv-9v², B0=8u²+uv-8v². Translated squareclasses give v a square and (1-t),(1+t²) squareclass 2. Thus v-u=2r0² and u²+v²=2s0² for integers r0,s0: these are integers of rational squareclass 2, and divisibility by 2 and rational-square integrality imply the stated equalities. Homogenize the identity above:
    H+C F=729(u²-v²)(u²+v²)B0²=-U K²,
    K=54 r0 s0 B0.
Now set
    a=-U H, b=-U C F, L=U K.
Then exactly
    a+b=L².
The old translated twist squareclass is [d]=[a]. It follows that the two quantities are mutual quadratic norms:
    Norm_(Q(sqrt(a))/Q)(L+sqrt(a))=b,
    Norm_(Q(sqrt(b))/Q)(L+sqrt(b))=a.
When a or b is a rational square, use its split quadratic etale algebra, or the explicit difference-of-squares identity instead; no quadratic degree is implied in that case. No exceptional zero occurs near beta. In particular the Hilbert symbols (a,b)_v=1 at EVERY place, not just a product reciprocity relation. The second field encodes the sextic times the two explicit coordinate factors U,C; the first is the nodal quadratic twist field.

There is also a genuine constant-field norm for the quadratic multiplier C:
    36 C=(18u+v)^2-13(5v)^2.
Thus C is a rational norm from Q(sqrt(13)). This does not imply C is square or Gaussian-neutral. Separately d=f(x*) is always the norm of x* minus the cubic generator in the etale cubic algebra Q[x]/(f(x)); the constant seed f(2) is the square of 4*y_J/(1+t²) on J, as original_fourth_norm_and_constant_x_seed.md establishes.

## 3. Consequences for both prime populations

Exact resultant calculations:
    Res(D,C(t))=1554464924=2²*181*2147051,
    Res(N,C(t))=-172718325=-3^12*5²*13,
    Res(C(t),B0(t))=-1, Res(C(t),t+1)=-1.
Here C(t)=9t²+t-9 and B0(t)=8t²+t-8. The homogeneous resultants also include the infinity case. As before Res(D,N)=2^8*3^42*767397887²; the last prime is excluded on m=864k+3, and gcd(U,H)|54, gcd(U,F)|54. Consequently, on that progression, for every inert p>=5 with p|H (regardless of exponent), p cannot divide F,C,U. Reducing a+b=L² mod p gives b=L² modulo p, a nonzero square. Hence every one of the new odd-valuation inert primes in H splits in the other quadratic algebra Q(sqrt(-U C F)) (when genuinely quadratic; otherwise the algebra already splits). At inherited p>=5 dividing F, a=L² mod p and a is nonzero by coprimality, so it splits in the nodal twist algebra. This is a mutual splitting constraint linking the otherwise disjoint prime populations. It does NOT make their counts agree; in particular the split character of a at p|F is not the eligibility character gamma(t)=2t(1-t²).

On the small region around beta where .95<t<.97 on m=864k+3, U>0, C>0 (9*.95²+.95-9>0; derivative positive), F<0. The cylinder has sigma(U)=+1, sigma(F)=+1, and C=7 mod8 because u/v=7 mod8 and v odd square, v3(C)=0 since t is a 3-unit. Hence sigma(C)=-1 and sigma(b)=-1; b is positive and nonsquare throughout this neighborhood. By contrast sigma(a)=sigma(H)=-sign(H) switches at beta. In particular the two quantities can be mutual norms while having different inert-prime cardinality parities. The forced large-prime result near beta from translated_octic_boundary_large_prime_parity.md now says that arbitrarily large inert primes supplying the relative switch are forced splitting primes of this sextic-based moving real quadratic field. The norm relation restricts their admissible residue behavior, not the parity of the inherited eligible-prime count. This is a sharper structural connection and a target for further reciprocity, not a contradiction of eventual original negativity.

## 4. Exact replay

SymPy polynomial expansion and resultants, plus integer-square and homogeneous norm identities, verified locally. The middle arithmetic anchor t=31/49 gives
    U=80, F=-212434371414, H=-355430363035040694,
    C=-11441, B0=-10001, r0=3, s0=41,
    K=-66426642, L=-5314131360,
    a=28434429042803255520, b=-194436931467805920,
and H+C F=-U K², a+b=L² checked exactly. This anchor is not in the small real beta-region; the sign claims in section3 use the real interval and congruence cylinder rather than the anchor sign. No full moving factorization, no independent human/CAS review or CI.
