# Second coupling: symbolic reduction
Proof given, human review pending. No claim on Problem H or exact total index.

Targets from Addendum 22: product of three partner-half x classes equals zeta_8 modulo squares and [1+i]; independence of x(D), where 2D=U_3-U_1-U_2, and the P class x(S)-1-i where 4S=P. The P marginal is already nonzero; joint independence is open.

For each pair w=t², d²=1-w, d=ab/(1+w), where a²=(1-t)(1+w), b²=(1+t)(1+w). The difference has x-coordinate u=((a+b)/(2t))²=(2-d²)/(2(1-d)). Set C=(d²-2d+2)/(2(1-d)). Direct expansion gives C²=u²-2u+2 and u-C=d. For A²=u(u-1-i), choose B=-uC/A; then B²=u(u-1+i). The halving x-coordinate is X=u+A+B+AB/u=d+A+B. Since (A+B)²=2u(u-1-C)=-(1+w), X=d+i e with e²=1+w. This corrects the earlier conversational error u+C=2-d and the resulting erroneous expression 2-d+sqrt(1+w).

The choices of signs give legitimate halves up to sign and 2-torsion, by the usual halving formula. Also (d+ie)(d-ie)=d²+e²=2 (not -2w); hence their square classes agree over L0. Flipping d likewise changes the class by a square. Both d and e belong to L0: d=ab/(1+w); e=a/sqrt(1-t), with 1-t square in L0 by Addendum 19. The cubic m(w)=w³-30w²-24w-1 gives product w=1, product (1+w)=8, product (1-w)=-54. Thus product d=±3 sqrt(-6), product e=±2 sqrt(2).

Remaining exact target: product_j(d_j+i e_j)/[zeta_8 (1+i)^epsilon] square in L0 for epsilon=0 or 1. No proof of this final identity yet. A positive test in a subfield of L0 suffices; negative test there is inconclusive.

## Computational attempts (owner Magma V2.30-1)
- Seed 1779171303, 300.3 s: cyclotomic base degree 4, cubic splitting field degree 24, reflection parameters degrees 48,96,96; partner-product radicals degrees 192,384,768. Timeout constructing first chord slope.
- Seed 1779040703, 299.4 s: product-radical method without individual reflection parameters or chord slopes. Pair 1: d degree48, A degree96, B already present, duplication PASS. Pair 2: d degree192, A degree384, B already present, duplication PASS. Pair 3: d degree768, A already present, timeout testing B. No final square test reached.

## Exact computational optimization
B can be recovered as ±uC/A, eliminating three expensive square tests. Better still use X=d+i e directly. Recursive quadratic descent: for v=a+b sqrt(delta), b=0 reduces to square tests of a and a/delta; otherwise first find n²=a²-delta b², then test r²=(a±n)/2 and recover s=b/(2r). Verify (r+s sqrt(delta))²=v. This is exact and confines general square testing to the bottom field. Proposed, not executed.

The second coupling, x(D) class, P joint independence and exact index 65536 remain open.
