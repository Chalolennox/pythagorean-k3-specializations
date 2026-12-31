# Direct nodal companion root numbers on both branches, n <= 9

2026-12-18. Exact rational/local arithmetic replay; AI-derived and independent human/CAS review pending. This is a finite calculation, not an infinitude proof. PR93 only. Companion is the nodal twist V=E^(d), not the zero-twisted or untwisted reflected curve. The original root number is not used as input to compute V.

## Method

On J: y²=x³-2x²+2x, P=(1,1), T=(0,0), compute nP and nP+T independently by exact elliptic addition. Set t=u/v=1-x, A=(v²-u²)/(u²+v²), B=2uv/(u²+v²), x*=144-6B/A, d=x*³+4Ax*-8B. The actual short Weierstrass coefficients are (4A d²,-8B d³). The one undefined case is P+T, t=-1, A=0. No companion is assigned there.

Write b=u²+v² and F=u⁶-30u⁴v²-24u²v⁴-v⁶; the original discriminant is 4096 F/b³, and V's discriminant is d⁶ times this. Independently of the transfer theorem, partition odd primes >=5 as follows:

* p|F: use complete archived prime support from data/factorizations.json (verify support/product and assume the archived primalities). Evaluate the local root number directly from the p-minimal short model of V, including potentially multiplicative/additive cases; evaluate E likewise.
* p|b: the program checks that b is a square on nP and twice a square on nP+T throughout this sample. Thus each odd p|b has even k=v_p(b) and p=1 mod4. Since gcd(F,b) has no odd prime and A,B have valuation -k at p, a twist has discriminant valuation -3k+6v_p(d). Minimal discriminant valuation is 0 or 6 (potentially good reduction); its local sign is +1 in either case. This also covers overlap between twist support and b.
* Remaining p>=5: E has good reduction. In the actual twisted short model, even v_p(d) yields good reduction; odd v_p(d) yields I0* with sign (-1/p). This product is exactly the character modulo 4 of |numerator(d)| denominator(d) after stripping 2,3 and every prime of F. The b-primes can remain because all have character +1. No factorization of the much larger twist numerator is needed, and no transfer identity is needed.

At 2,3: choose p-integral short models; exhaust admissible (r,s,t) residue classes whenever a further p-scaling is possible, to obtain p-minimal models. Apply the Tate reduction tests and the applicable local sign cases (restricted to the encountered Kodaira/valuation profiles). Reference for the independent standard tables: https://pari.math.u-bordeaux.fr/lcov-report/basemath/elliptic.c.gcov.html (ellrootno_2, ellrootno_3, ellrootno_p). Unsupported wild cases throw errors; this is not a general purpose engine. The script is a Python standard-library exact-rational implementation, NOT a run of PARI itself; no installed PARI/Sage/Magma engine was available. A second CAS replay is recommended when available. The original signs are checked against the archive only after calculation, and the first-branch relative signs and the universal three-prime transfer are cross-checked afterwards.

## Results

Companion first branch n=1..9: + + - + + - + + + (7/9 positive).

Companion second branch n=2..9: + + - + + + + - (6/8 positive).

Both branches: 13/17 positive, not an asymptotic density estimate. Negative positions in this sample are 3,6 on nP and 4,9 on nP+T. Positive return gaps are 1 or 2 within the observed window only. The second branch exhibits a negative return gap of 5; this is one finite observation, not an infinite return-gap law.

## Reproduction and actual output

Run from the repository root:

    python code/verify/pr93_direct_nodal_companion.py data/factorizations.json

E2,E3 and V2,V3 are local factors at 2,3; EF,VF are products at archived F-primes; Erest,Vrest are the additional tame product. Global root number is minus the product of the four columns for that curve (real factor -1). E*V computed last. Exact archived factor support verified; no new primality certificates. Output:

```text
n branch E2 E3 EF Erest E V2 V3 VF Vrest V E*V
1 nP -1 1 1 1 1 -1 1 1 1 1 1
1 nP+T undefined companion
2 nP -1 1 -1 1 -1 -1 -1 -1 1 1 -1
2 nP+T -1 -1 -1 1 1 -1 -1 -1 1 1 1
3 nP -1 1 -1 1 -1 -1 -1 -1 -1 -1 1
3 nP+T 1 1 1 1 -1 -1 1 1 1 1 -1
4 nP -1 1 -1 1 -1 -1 -1 -1 1 1 -1
4 nP+T -1 1 -1 1 -1 -1 -1 -1 -1 -1 1
5 nP -1 1 -1 1 -1 -1 -1 -1 1 1 -1
5 nP+T 1 1 1 1 -1 -1 -1 1 -1 1 -1
6 nP -1 1 1 1 1 -1 -1 1 1 -1 -1
6 nP+T -1 1 -1 1 -1 -1 1 -1 -1 1 -1
7 nP -1 1 1 1 1 -1 -1 1 -1 1 1
7 nP+T 1 -1 1 1 1 1 -1 1 1 1 1
8 nP -1 1 -1 1 -1 -1 -1 -1 1 1 -1
8 nP+T -1 1 -1 1 -1 -1 1 -1 -1 1 -1
9 nP -1 1 1 1 1 -1 1 1 1 1 1
9 nP+T 1 1 -1 1 1 -1 1 -1 1 -1 -1
PASS: original archived signs reproduced at all 17 defined companions
First-branch predicted V: [1, 1, -1, 1, 1, -1, 1, 1, 1]
First-branch direct V: [1, 1, -1, 1, 1, -1, 1, 1, 1]
PASS: first-branch transfer cross-check
PASS: universal three-prime transfer checked on all 17 defined pairs
nP V [1, 1, -1, 1, 1, -1, 1, 1, 1] positive 7 / 9
nP+T V [1, 1, -1, 1, 1, 1, 1, -1] positive 6 / 8
e3e2923c018f962f419dc1acf0682e9296652331eb98c3d53e85f7cbd2fbca8b  /tmp/direct_nodal.py
```
