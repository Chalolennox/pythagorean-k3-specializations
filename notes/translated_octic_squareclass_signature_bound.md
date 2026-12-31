# Quantitative octic squareclass signatures on the translated orbit

2026-12-18. AI-derived, independent review pending. Continues translated_symbolic_solver_finiteness_boundary.md. Conditional application to eventual W=-1, no proof/contradiction of that hypothesis.

For each prime p>=5, use the finite-field progression Q_k=3P+T+k(864P). Put d_p=ord(864P mod p) and chi_p(k)=(H_m/p), defined using primitive coordinates mod p (equal to (N(1-z(Q_k))/p) at finite z, and (46647/p) at infinity). Nonzero chi is invariant under changing H by a rational square when both H values are p-units. Equivalently chi_p(k)=(sf(H_m)/p) whenever chi_p(k) is nonzero. Count A_p,B_p,Z_p for +1,-1,0 among d_p slots.

The exact scan code/verify/pr93_octic_squareclass_signature_scan.py at bound 10000, greedily selecting d in increasing order with gcd(d,product previous d)=1 and both A_p,B_p nonzero, gives 229 primes.
 First rows (d,p,+,-,0):
 (2,373,1,1,0), (3,613,1,2,0), (5,11,2,3,0),
 (7,47,3,4,0), (11,19,5,6,0), (13,67,7,6,0),
 (17,199,11,6,0), (19,313,12,7,0), (23,89,12,9,2),
 (29,179,16,13,0).
 M=product d has 631 decimal digits.
 Count 2^229=862718293348820473429344482784628181556388621521298319395315527974912.
 Product (A_p+B_p)/d_p=0.7732377280765811... .
 Product max(A_p,B_p)/d_p=9.708277441410818e-65... .
 Product (A_p^2+B_p^2)/(A_p+B_p)^2=4.790509602125135e-69... .
 These products are exact rationals before numerical display. The finite-field scan was executed, checks of disjoint periods included; no factoring of huge actual orbit terms or independent reviewer.

CRT gives every binary signature vector nonempty residue slots; its exact density is product of A_p/d_p or B_p/d_p. In each such residue class the real rotation remains irrational. Thus every vector occurs infinitely often in EACH octic parity region, with density rho_eps times the signature mass (rho_+=0.5247320096..., rho_-=0.4752679904... from previous integral formulas). Under eventual W=-1 the same density holds with the full negative-sextic constraint imposed, because finitely many exceptions do not affect density. Any distinct binary vector has distinct rational squareclass, so for each eps, every sufficiently long orbit prefix contains at least 2^229 distinct squareclasses among W=-1 and sigma(H)=eps conditional on eventual negativity. Without that hypothesis the same estimate concerns the octic alone. No effective orbit cutoff claimed; M is huge. Each vector actually contains infinitely many distinct squareclasses by the fixed-class Faltings result, but no quantitative rate of that infinitude is established.

The binary signature map on squareclasses that are units at the probe primes is multiplicative; ratios of classes within either fixed sign region must span dimension at least 229 over F2 modulo squares. This would rule out any proposed bounded-rank restriction of smaller dimension conditional on eventual W=-1. Also on each sign, for d=sf(H), |d|=6n, n positive squarefree coprime to 6 and n congruent 1 or 3 mod4 according to sigma(H); this leaves two residues mod12. Hence there are at most D/36+2 such signed squareclasses with |d|<=D, so the 2^229 bound requires some d with |d|>=36(2^229-2)~3.106e70 per state. This magnitude is not a contradiction, because the heights are unbounded.

Conditioning on all 229 nonzero probe signatures and one octic region, independent uniform large-prefix indices have asymptotic signature-collision probability exactly product (A_p^2+B_p^2)/(A_p+B_p)^2. Equality of squareclasses requires equality of signatures, so their squareclass collision limsup is at most 4.791e-69 on this subpopulation (and, conditional on eventual negativity, for the full W=-1 subpopulation there). This is not a claim of pairwise independence of actual squareclasses or a rate of growth with index.

## Literature comparison

David Krumm, Squarefree parts of polynomial values (JTNB 28, 2016, 699–724, https://www.numdam.org/item/JTNB_2016__28_3_699_0/) studies squarefree parts of rational polynomial values via quadratic twists, including residue classes and local restrictions. Our restrictive elliptic orbit and simultaneous sextic eligible parity are additional conditions.
Harald Helfgott, Root numbers and the parity problem (https://arxiv.org/abs/math/0305435), especially sections 4.3.2–4.3.7, explicitly treats fixed squarefree multipliers via twists and point bounds in the squarefree sieve; the broader root-number argument still requires parity control. This is a direct precedent for decomposing into twists and bounding contributions by rational-point counting, not a theorem about our degree-eight/sextic orbit.
Michael Stoll, Independence of rational points on twists of a given curve (Compositio 142, 2006, 1201–1214, https://doi.org/10.1112/S0010437X06002168), provides twist point bounds of type 2r+c subject to rank less than genus, outside finitely many exceptions.
Dimitrov, Gao, Habegger, Uniformity in Mordell–Lang for curves (Annals 194, 2021, https://doi.org/10.4007/annals.2021.194.1.4) supplies uniform bounds depending on genus, base field degree and Jacobian rank, not a rank-free uniform bound. We have no proof bounding ranks of the selected twists from the eligible sextic sign.
The technique has precedents, but no result found that forces this simultaneous parity-constrained squareclass supply to be finite. The newly computed bounds run in the necessary LOWER-bound direction. Any contradiction needs a justified upper bound on the set/dimension of squareclasses under the full negative-sextic condition; that remains open.
