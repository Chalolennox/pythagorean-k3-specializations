# Mixed real/13-phase compensation: exact joint-interaction criterion and sparse-clock obstruction

2026-12-16. Continues 6bb5b63, nodal_companion_direct_13_phase_synchronization.md, and long note sections75,87–90,95,98. Owner asks to exclude permanent negativity of the companion. New direct two-axis conditional criterion and explicit counterexample to a finite-to-infinite inference. No bound on the actual full tail interaction established. Main and PR83 unchanged.

## 1. Joint conditional space

On odd n the archived exact relative identity gives v_n=G_n L_n T_n, where v is the companion root sign, G=sgn d, L is the product of six local signs from the preceding note, and T=w/L is the entire remaining original arithmetic product. Put h=n mod K, K=50250144, h odd; x=n mod169; g=G_n in {+1,-1}. For every fixed CRT cell (h,x), irrational real elliptic rotation gives the same g-distribution Pr(g=-1)=gamma. The archived certified enclosure of gamma in long note section95.1 is [.07685480232828,.07685480233128]. Hence h is uniform among odd residues, x uniform among 169 phases conditional on h, and g independent of (h,x) in limiting density. No such independence is presumed for T.

Let f(h)=Pr_x(L=-1|h) and c(h)=1-2f(h). Independently reran all six finite-field walks and the exact CRT histogram, using private-cofactor distributions rather than the earlier 50-million-element enumeration. Results identical: the counts of negative phases d=169 f are 2:431808; 15:15931776; 28:8759184; 41:2304. All f<1/2. Thus fbar=10108164/88461191 and V=E(1-c²)=851666384/2135705897.

Take any diverging prefix subsequence on which the odd companion positive frequency d_o and all finitely many conditional means m(h,x,g)=E(T|h,x,g) converge. Such extraction is always possible; cell probabilities are positive. Under eventual negativity (or d_o=0) m=-g L in every cell.

## 2. Genuine mixed interaction, rather than phase variation of G T

Let P=(I-E_x)(I-E_g) be the conditional orthogonal projection onto the mixed-interaction subspace, with h held fixed; E_x and E_g commute since the conditional measure is a product. In coordinates Pm=m-E_x m-E_g m+E_x E_g m. Set J=E|Pm|². Since P(g L)=(g-Eg)(L-c(h)), its exact squared norm is
    W=4 gamma(1-gamma) V,
with .1131694160085<W<.1131694160127 using the archived rational enclosure.
Pointwise |T+G L|²=4*1_(v=+1), hence Jensen gives E|m+g L|²<=4d_o. Orthogonal projection contracts L² and the reverse triangle inequality gives
    d_o >= (max(0,sqrt(W)-sqrt(J)))²/4.
Consequently J<W on ANY subsequential limit proves infinitely many positive companion signs (indeed positive upper density). A uniform strict margin gives positive lower density. Permanent negativity requires J=W exactly, and the full mixed profile Pm=-(g-Eg)(L-c(h)), not just comparable energy. This is distinct from the previous criterion using phase variation of Y=G T: even a tail with separate real dependence and separate 13-phase dependence but no genuine interaction cannot compensate both. Neither energy bound is proved for the actual full tail.

## 3. Sharp zero-interaction bound by the four conditional cells

If J=0 then for each h, m is additive in x and g (m(h,x,g)=a(h,x)+b(h,g)). Average over the x phases with each value ell=L(h,x) to get four means m_(g,ell) in [-1,1]. Additivity forces m_(+,+)-m_(+,-)-m_(-,+)+m_(-,-)=0. The conditional error/positive frequencies e_(g,ell)=(1+g ell m_(g,ell))/2 are in [0,1] and have sum2. The four cell masses are gamma f, gamma(1-f), (1-gamma)f, (1-gamma)(1-f). Since gamma,f<1/2, minimizing the weighted positive frequency subject to sum e=2 gives the sum of the two smallest masses, min(gamma,f). This is sharp at the level of the four-cell means: choose T=-L or -g according to which sign has the smaller minority mass. Thus
    d_o >= E_h min(gamma,f(h)) > .07573733828
when J=0 on the subsequential limit. Global positive upper/lower density bound is half the respective odd bound. This allows arbitrary phase-only and real-only additive dependence, not merely full independence. In contrast, the projection inequality alone yields W/4 in this case.

## 4. Stronger bound under finite 13-free approximation and the precise tail obstacle

For ANY fixed finite 13-free periodic sign multiplier S (arbitrary cofactor period), condition on the enlarged 13-free modulus lcm(K,period(S)). Within each resulting h-cell, L and G are independent signs of minority masses f(h) and gamma. Their product has minority mass f(h)+gamma-2 f(h)gamma<1/2. Multiplication by S cannot lower the positive fraction beneath this mass. Therefore
    density_odd(G L S=+1) >= fbar+gamma-2 fbar gamma > .17355757120.
If e(S)=upper density_odd(T!=S), then lower density_odd(v=+1)>=.17355757120-e(S). In particular eventual negativity implies e(S)>=.17355757120 for EVERY such S. This improves the required compensation against a finite 13-free predictor by retaining the real sign explicitly. The hypothesis here is stronger than phase-independence of G T alone. For any fixed finite periodic S with arbitrary 13 dependence, G remains independent of L S, so density_odd(G L S=+1)>=gamma; eventual negativity forces e(S)>=gamma for all such S. Thus ANY approximation in upper density by finite local products with error below gamma would already suffice, even if the 13-primary interaction is not estimated. No actual approximation bound obtained.

It is important to identify why sparse prime clocks alone do not prove this approximation. Abstract construction: given ANY binary sequence b_n for positive integers and any epsilon>0, select, inductively, a fresh prime period r_n>2n, r_n!=13, with 2/r_n<epsilon*2^(-n). If the current product at n disagrees with b_n, insert a sign clock negative precisely on residues +/-n mod r_n; otherwise insert no clock. Later clocks never hit earlier positive indices, since r_j>2j. Thus the pointwise product is finite at every n and equals b_n identically. Every period is 13-free, the clocks are symmetric under n->-n, and the sum of their Haar negative duties is <epsilon, yet the ordinary positive-integer sequence can be arbitrary. This is a rigorous abstract counterexample to deriving uniform integer-density tail control from 13-free periods, finite local support, or summable Haar duties alone. It is NOT a realization by discriminant primes of J and does not contradict any actual arithmetic result. It isolates the leakage from periods larger than the sampled index, precisely the generic high-order tail left open in sections89–90. Even the absence of all omitted 13-interacting primes would not by itself prove companion positivity.

## 5. Executed verification

Executed in local container: all six affine finite-field orbit walks reproduced their exact reduction periods and negative residue lists; exact integer CRT histogram by conditioning on h mod6 and private cofactor mask distributions. The 13-free parts of the periods are 3,2,47,32,222,301; after conditioning modulo6 their remaining parts 1,1,47,16,37,301 are pairwise coprime. The product enumeration sums exactly to K/2; the archived histogram and both rational moments agree. Exact Fraction evaluations at the two certified gamma endpoints from section95.1 give the displayed safe outward bounds, and
    E min(gamma,f) in (.0757373382813,.0757373382843),
    fbar+gamma-2 fbar gamma in (.1735575712041,.1735575712065).
The gamma enclosure is inherited from the archived certificate, not independently recomputed here. Replay code below. No new root-number engine, factorization, high-order incidence estimate, full CI or independent review.

The next arithmetic target is a bound on genuinely joint real/13-phase tail response, or uniform finite-product approximation in integer density. The exact result does not settle which fixed family has positive signs infinitely often; full-circle positive height density remains a separate established result.
