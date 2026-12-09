# Degree-four multipliers: all good sextic-prime local obstructions removed

AI-authored, independent review pending. Continues abb8203. Actual container SymPy exact calculation and recursive Lucas certificates. This is a uniform local theorem, not a global rational solubility theorem or new weak-success index.

## Theorem

For any rational t and any good p outside {2,3,23} with p|F=v^6 D(u/v), there exists a primitive integral p-adic multiplier r of degree <=4 with deg L_r<=4 and L_r(t)=w² in Q_p. Here L_r=rem(d r²,D), d=6T(T²-1), D=T^6-30T^4-24T²-1. If d(t) is a square mod p, r can be chosen with r(t) a unit. If nonsquare, an ordinary local point exists with r(t)=0 and w=0, with independent gradients in the parameter fibre, so it can also be perturbed to w nonzero. No valuation-one restriction. Consequently all good sextic-prime local conditions (unit at first-inert hits, ordinary at first-split hits) for the degree<=4 multiplier family are soluble exactly when the underlying weak avoidance condition holds. No claim about non-hit primes or bad places.

## Proof and exact matrices

At a hit t is p-integral, D(t) nonzero over Q, d(t) unit mod p. Let r=(T-t)(x+yT+zT²+kT³). Set Q=[T^5]L_r/6, R=L_r(t)/(6D(t)). Both are quadratic in x,y,z,k, polynomial in t. Actual SymPy remainders yield symmetric matrices (Q=X^t A X, R=X^t B X):
A=[[1,-2t,t²+29,-58t],[-2t,t²+29,-58t,29t²+894],[t²+29,-58t,29t²+894,-1788t],[-58t,29t²+894,-1788t,894t²+27517]]
B=[[0,-1,t,-29],[-1,t,-29,29t],[t,-29,29t,-894],[-29,29t,-894,894t]].
Let f=det(A-lambda B), Delta=disc_lambda(f) as polynomial over Z[t], equivalently the discriminant of the homogeneous binary quartic determinant. Exact result:
|Res_t(D,Delta)|=2^40*3^102*593²*1861²*9724294859911363²*548265166648099408247².
det B=-53(t^4-29t²-53).
Delta mod D =7061279255135961382933539120*t^4 -212085071077397328308176189776*t² -162106695865574300621539013040.
Outside the four good factors the homogeneous pencil has distinct geometric roots (including possible root at infinity). Over algebraic closure simultaneous diagonalization with a nonsingular pencil member proves common zero locus smooth, since any gradient dependence would force a point on one eigenline, not isotropic for the nonsingular form. Smooth complete intersection of two quadrics in P3 is geometrically integral of genus one (connectedness and adjunction). Hasse bound supplies an F_p-point, automatically smooth. Hensel lifts primitive q to Q=R=0 over Z_p. Then r primitive (T-t monic), w=0. Since derivatives of Q and L_r(t)=6D(t)R independent already along q-space over Q_p, the full parameter fibre is smooth there and p-adic implicit function gives nearby w nonzero if desired.

## All exceptional factors handled

At p593, gcd(D,Delta)=T²-192 irreducible; at p1861 gcd=T²+200 irreducible. In fact direct enumeration found no D roots at either, nor at 53.
At p=9724294859911363 the gcd is t²-2635020720077437, t=±2006743596564156. For positive residue t, pencil roots lambda=3491677793525109 (double), -799578920572916 and -2303659755658421 (simple). det B mod p=454163996591437, principal minor deleting row/col0 at double root=9404423405203452, determinant zero. At negative t roots negated, same rank properties. At p=548265166648099408247 gcd=t²+210203207937511615013, t=±260647566996156581639. For positive t roots lambda=-54431586439678739170 (double), 190580795633662811007 and 125064943522011652671 (simple). det B=475380843711061633566, principal minor at double root=84359474287475633676, determinant zero mod p. Negative t roots negated; same rank properties. All checked exactly using modular polynomial gcd, factorization, integer determinants. Only these residues can be exceptional, even if other roots of D occur at these primes.

For each exceptional rank-three pencil member use the self-adjoint operator B^{-1}A. Its eigenspace decomposition over F_p has a 2-dimensional generalized block for double eigenvalue lambda0 (one eigenvector, since A-lambda0 B rank3) and two 1-dimensional simple eigenspaces lambda1,lambda2. Distinct generalized eigenspaces are B-orthogonal. On block choose eigenvector e0 and generalized e1; B(e0,e0)=0 and B(e0,e1) nonzero, by self-adjointness and nondegeneracy. Thus in coordinates u,v,s,z, B=2b uv+c v²+d s²+e z², b,d,e nonzero, and A-lambda0 B= a v²+(lambda1-lambda0)d s²+(lambda2-lambda0)e z² with a nonzero (nilpotent rank1). The latter is a nonsingular ternary conic, has p+1 projective F_p points, at most 2 with v=0, so choose v nonzero and solve B=0 linearly for u. Gradients independent (B has nonzero u derivative and conic gradient nonzero with zero u derivative). Hensel as before. This handles both large primes without enumerating their points.

## Unit witnesses when d square

For general r=a+bT+cT²+eT³+fT⁴, Q0=[T^5]L_r/6 has matrix determinant -2862=-2*3³*53, verified exactly. p53 has no sextic root. Thus Q0 nondegenerate rank5 at every good hit. On affine hyperplane r(t)=1, restricted quadratic part rank>=3. Diagonalize the restriction and complete squares in its nondegenerate coordinates; if remaining linear term nonzero solve it, otherwise a nondegenerate ternary form represents any target over finite field (for target zero take a nonzero isotropic vector). Therefore Q0=0 has a point with r(t)=1. At this point L_r(t) mod p=d(t), so choose nonzero w square root when d square. Gradients Q0 and L_r(t)-w² independent (w derivative nonzero, Q0 nonzero gradient at nonzero r). Hensel lifts retaining unit. Necessity of d square for unit at first-inert hit is immediate by reducing equation. This completes theorem.

## Recursive primality certificates

For each row (p,a,factors of p-1), checked full product p-1, pow(a,p-1,p)=1, gcd(pow(a,(p-1)//q,p)-1,p)=1 for every distinct q in row; factors certified recursively starting at 2. Actual Python math.gcd and modular pow, no reliance on probable-prime classification. Rows (p:a:factorization):
3:2:2
37:2:2²*3²
593:3:2^4*37
5:2:2²
31:3:2*3*5
1861:2:2²*3*5*31
13:2:2²*3
79:3:2*3*13
7:3:2*3
197:2:2²*7²
73:5:2³*3²
182209:14:2^6*3*13*73
3279763:2:2*3²*182209
137750047:3:2*3*7*3279763
2279487777757:2:2²*3*7*197*137750047
9724294859911363:2:2*3³*79*2279487777757
11:2:2*5
23:5:2*11
53:2:2²*13
127:3:2*3²*7
47:5:2*23
1223:5:2*13*47
1242569:3:2³*127*1223
14910829:23:2²*3*1242569
211:2:2*3*5*7
19:2:2*3²
419:2:2*11*19
1777:5:2^4*3*37
17869513:15:2³*3*419*1777
15081868973:2:2²*211*17869513
548265166648099408247:5:2*23*53*14910829*15081868973.

## Remaining problem
All good hit primes are covered, even nonsquarefree F, with unit conditions exactly as original criterion. Need study ordinary local solubility at non-hit primes and at 2,3,23, infinity for restricted P5 family, and global HP/WA (Salberger P6 theorem does not automatically cover P5). No new original success, no proof of infinitude. Main and PR83 unchanged.