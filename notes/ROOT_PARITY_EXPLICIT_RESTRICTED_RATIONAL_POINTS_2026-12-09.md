# Explicit rational points on restricted degree-four multiplier fibres

AI-authored; independent review pending. Continues a9a8b20. First explicit admissible rational point found in this restricted P5 family, at the already known weak-success index 3. Also ordinary rational point at unsuccessful index 2. Does not settle global rational solubility for all fibres or establish new weak-success original indices.

## Direct constructive search

D=T^6-30T^4-24T^2-1, d=6T(T²-1), L=rem(d*r²,D). Use r=A+(B-29E)T+(C-29F)T²+ET³+FT⁴. Exact SymPy gives [T^5]L/6=2AC+B²+29C²+106CF+53E²+54F². For C>0, compute A=-(B²+29C²+106CF+53E²+54F²)/(2C), so first quadric solved. Actual compiled C++ search with C from1 to40, E,F from -3C to3C, precomputed roots B² mod2C, then B=b0-30C,b0-28C,... <=30C for each residue b0 giving integral A. No gcd filter or uniqueness claim. Evaluate v^4 L(u/v) by exact signed 128-bit arithmetic with precomputed 15 quadratic coefficients in A,B,C,E,F, require positive and square residues mod64,63,65, then integer square verification. Stop at first hit separately for each t. The two found points were independently replayed by SymPy exact remainders and Fraction arithmetic.

At n3,t=-40/9: after 1,098,869 candidates (8,476 positive), (A,B,C,E,F)=(-355,11,14,-7,1), sqrt(v^4 L(t))=133344. Hence
r=T^4-7T³-15T²+214T-355,
L=-53136T^4+124578T³+1566216T²-768366T+27216,
w=14816/9.
L(t)=w² exactly. Disc(L)=401693657027847751433131215681583872 nonzero.
r(t)=-3921395/6561, modulo 307 and 7743563 gives 177 and 853897 respectively. Both good factors from archived complete factorization of F at n3, nonzero residues. Thus genuinely admissible. By smoothness and CT/Sansuc/Swinnerton-Dyer WA theorem in a9a8b20, this fibre satisfies WA unconditionally.

At n2,t=3/4: after 8,306,314 candidates (2,545,507 positive), (A,B,C,E,F)=(-1101,213,27,-24,-29), sqrt(v^4 L(t))=76338.
r=-29T^4-24T³+868T²+909T-1101,
L=-4702500T^4+25472670T³+31575744T²-6779814T+828756,
w=38169/8.
Disc(L)=-152912763248138139066882795387037268748000000 nonzero. r(t)=12723/256, vanishes modulo forbidden p4241; d(t) nonsquare there. Ordinary rational point but NOT admissible, as expected. WA also follows at this ordinary fibre. No claims of rational points at n6 or n9.

## Explicit full-circle family with no first-inert exceptional primes

For the n3 witness above, exact Res(D,r)=333053507868966=2*3^9*727*11637463. Both last factors prime (actual trial division through isqrt) and 1 mod3, so split in Q(sqrt(-3)). For ANY rational t with L(t) a rational square, a good p|F has t integral and d(t) unit. If p does not divide resultant, r(t) unit and L(t)=d(t)r(t)² mod p forces d(t) square. If p divides resultant it is first-split. Thus every rational point on this quartic law satisfies the weak support criterion over full circle (uses d=6t(t²-1), not 2t off J). No need to remove exceptional p by congruence restrictions. The point t3 belongs to it.

Positive rank certificate: shift x=T+40/9, write quartic as a*x^4+b*x³+c*x²+d0*x+q² with q=14816/9, (a,b,c,d0)=(-53136,1069218,-6392424,102165026/9). Use the birational cubic
Y²=X³+c X²+(b*d0-4*q²*a)X+q²*b²+a*d0²-4*q²*a*c,
with X=(2*q*(w+q)+d0*x)/x² and Y=((X²-4*q²*a)*x-X*d0-2*q²*b)/(2*q). This follows by squaring and completing the square in x. The point (x,w)=(0,q) maps to infinity, while (0,-q) maps to P0=(d0²/(4*q²)-c,-(X*d0+2*q²*b)/(2*q)). Exact rational arithmetic yields cubic
Y²=X³-6392424 X²+12713413776996 X-7430990438070157888,
P0=(4012648775822113/219513856,-210700815985580586824241/3252317290496).
Substitution verified exactly. At p17 cubic polynomial discriminant=4 mod17 (good reduction); P0=(14,1) mod17 has exact order23 by affine modular addition. A rational torsion point cannot reduce to order23 by Mazur, so P0 infinite order. (Alternatively reductions at 5,7 have orders8,6; prime-to-p torsion injectivity also contradicts torsion.) Therefore the quartic yields infinitely many distinct rational t, all weakly successful, with no exceptional first-inert restriction. Its intersection with original J remains finite by Faltings (distinct branch sets); no claim of infinitely many original indices.

At p727 gcd(D,r)=T-68 mod727 and d(68) square; at p11637463 gcd(D,r)=T+5599500 and d(6037963) nonsquare. Computed exactly. Not tested accessibility of this latter residue by rational points on the auxiliary curve; do not assert both forced allocations along this family.

## Scope

This directly resolves existence and WA for two specific fibres, including one admissible seed. The general P5 Hasse principle remains open here; current literature search found the general conditional Morgan-Skorobogatov result and unconditional P7 result, but no applicable unconditional P5 theorem without additional hypotheses. No new original weak success; weak criterion does not alone settle root-number parity. Main and PR83 unchanged.
