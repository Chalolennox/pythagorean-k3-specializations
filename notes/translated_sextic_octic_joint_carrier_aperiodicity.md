# Joint horizontal aperiodicity of sextic and octic root carriers

2026-12-18. AI-derived; independent review pending. Uses translated_octic_horizontal_root_transfer.md, translated_octic_horizontal_aperiodicity.md, translated_middle_norm_slip_density.md and translated_sextic_octic_mutual_norm_bridge.md. Distinguish the new auxiliary sextic congruent-number root carrier from the inherited eligible-prime sign of the original curve.

## 1. A second exact root carrier

On m=864k+3, t=u/v=31/49 mod128, v odd. In addition to H=v^8 N(t)=10 mod16, the sextic F=v^6 D(t) with D(t)=t^6-30t^4-24t²-1 is 10 mod16: t=15 mod16 gives D(t)=10 mod16 and v^6=1 or 9 mod16, both preserving residue 10. Thus G(F):y²=x³-F²x has global root sign sign(F), by precisely the congruent-number table used for G(H) in the earlier note. For any two samples F_i,F_j, W(G(F_i F_j))=sign(F_i F_j); this follows since F_iF_j/4=1 mod8, and its signed squarefree class is 1 mod8. The same applies to any finite product of F and H sampled factors: each factor is 10 mod16, so signed squarefree class is 1 mod8 for even number of factors and 2 mod8 for odd; global root sign equals product of signs.

## 2. Joint real encoding

Let a=r/2,b=h/2 as in the octic note and x the normalized real phase with T at 0. Octic g_H=-1 on (a,b) union (1-b,1-a) and +1 elsewhere. The polynomial s³-30s²-24s-1 has exactly one positive root s0 in (30,32), by Descartes' rule and endpoint signs. Thus for t=1-z<=1, D(t)>0 iff z>z0=1+sqrt(s0). Set c=u(z0)/2. Then g_F=+1 on (c,1-c), -1 elsewhere. Since z0>1-alpha, 0<a<b<c<1/2. In particular g_F, g_H and their product are all nonconstant circle step functions; the last has six distinct boundaries.

For any fixed positive lag l put S_l(x)=g_F(x)g_F(x+l delta), O_l(x)=g_H(x)g_H(x+l delta). Their product is the horizontal rule of g_F g_H. For any nonconstant binary step function h on the circle, h(x)h(x+l delta) cannot be a.e. constant: +1 would give invariance under irrational rotation l delta, -1 invariance under 2l delta. Each of S_l,O_l,S_l O_l therefore takes both signs on positive measure and, by irrational equidistribution on every arithmetic subprogression, none is eventually periodic on any such progression. This excludes not just a common period of the pair, but both permanent synchronization and antisynchronization of these two exact carriers. Every nontrivial binary character of the joint horizontal vector is aperiodic.

## 3. All four joint states at lag 864

Use the earlier certified bounds .035<a<.038, .2956<b<.2998, .4674016<delta<.4674196, 4<M_integral<4.04. Also .38<c<.41: z0 in (1+sqrt(30),1+sqrt(32)) implies 0.38<1/sqrt(z0)<0.4; tail integral from 0 to 1/sqrt(z0) of 2/sqrt(1-2s²+2s⁴) is between .76 and .94 (integrand between 2 and 2.35 over this interval). Thus c=1/2-tail/(2 M_integral) is in (.38,.41). These bounds certify the endpoint order of both horizontal rules. For example, the intervals (.01,.02), (.07,.08), (.17,.18), (.26,.27) lie respectively in the (-,+),(-,-),(+,-),(+,+) states (first coordinate sextic). Each state has positive density on every arithmetic subprogression.

By summing the intervals in their order, exact circle lengths are
    (-,+): 4a
    (-,-): 2-4(a+c)
    (+,-): 4(c-b)
    (+,+): 4b-1.
They sum to 1 and give the known octic negative proportion 2-4(a+b). In particular mismatch density 4(a+c-b) is strictly positive (indeed >.4608 from coarse bounds). With a~.03587063493305,b~.29823663975691,c~.39806634354026, numerical quadrature gives respectively .1434825397322, .2642520861068, .3993188151334, .1929465590276. Total mismatch ~.5428013548656. These decimals are numerical, not certified decimal enclosures. All densities conditional on the chosen progression; every fixed subprogression has the same densities. The formulas are independent of starting phase and reverse orientation.

## 4. Exact limitation for the original

G(F) is the congruent-number auxiliary carrier of the raw sextic squareclass, not the original E_t. At inherited multiplicative primes the actual original root factor is -chi(-6uv/p) independent of positive valuation; even valuation and unweighted sign corrections remain. Consequently W(E_m) is not identified with g_F. Define residual E_k=W(E_m)g_F(x_k), and C_k normalized nodal companion as in earlier notes. The exact formula is W_k=E_k g_F, C_k=-E_k g_F g_H; its horizontal form is W_k W_(k+l)=E_k E_(k+l) S_l, C_k C_(k+l)=E_k E_(k+l) S_l O_l. Under eventual constant original W, the residual must exactly synchronize with the raw sextic carrier horizontally, E_k E_(k+l)=S_l(k) eventually for every lag. Joint aperiodicity of the two proved carriers thus does not by itself resolve original positivity. We have excluded period and synchronization of raw sextic/octic carrier rules, not of the residual eligible-parity correction. No independent absolute root-number computations or review.

Numerical quadrature check: sqrt(s0)=5.548041385981277, z0=6.548041385981277, c=.3980663435402621; composite Simpson using transformed tail integrals and exact interval-length formulas. The aperiodicity and four-state positivity proofs require no numerical factorization.
