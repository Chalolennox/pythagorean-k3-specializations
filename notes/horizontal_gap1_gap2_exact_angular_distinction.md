# Gap one versus gap two: exact common-cylinder angular partition

Scope: continuation of horizontal_uniform_fixed_gap_recurrence.md (raw-unit fixed-gap formula). This distinguishes the horizontal *characters* unconditionally on one arithmetic progression. It does not establish that a specified gap has both actual compatibility statuses without an additional root-number input. No eventual-negativity hypothesis.

## Common progression and separate real factors

Use notation t_n=u_n/v_n, v_n=B_n², F_n, J_ij from the uniform recurrence note, and normalized real coordinate q=nα mod1, oriented y>0 after O. For t(q)=1−x(q) put D(t)=t^6−30t^4−24t²−1. Let α=q(P), β=q(x=1+r,y>0), where r>0 is the unique positive root of D. Then t(q)>0 precisely on (α,1−α), and D(t(q))>0 precisely on the arc (−β,β) mod1 (except the pole of t). Indeed x(q) decreases from infinity to zero on (0,1/2) and is symmetric under q→1−q.

Anchor n=2: t₂=3/4, t₃=−40/9, t₄=−561/400. The edges (2,3),(2,4) have raw gcd 1 and J=+1 by exact Jacobi evaluation. The uniform recurrence proof supplies a common modulus M (increase to M>4) such that n≡2 mod M preserves both raw-unit conditions, all finite signed division-polynomial residue factors at the anchor moduli, and the 2-adic residues. Crucially the real coordinate can range freely on this progression: only for return of an entire character pattern would it be restricted to a small real interval.

For k=1,2 let s_k=t(q+kα), δ_k=[t(q)s_k(s_k−t(q))<0], d_k=sgn(s_k−t(q)), and A_k=sgn(D(t(q))D(s_k)). Applying the full fixed-gap formula with signed F_n≡(−1)^n mod8 gives
J_(n,n+1) = K₁ G₁(q), G₁=d₁(−A₁)^δ₁ (−1)^[floor(q−α)+floor(q+2α)];
J_(n,n+2) = K₂ G₂(q), G₂=A₂^δ₂.
Here K₁,K₂ are constants ±1 on the progression. Explanation: for gap 1 the only nontrivial fixed modulus is |F₂|=97543≡3 mod4, so replacing the positive denominator product B_(n−1)B_(n+2) by the signed ψ-product contributes the indicated real EDS sign; the signed L residue factor has real part d₁ and constant finite part. For gap 2 only |F₃|=2377273841≡1 mod4 is nontrivial, hence the signed EDS sign is invisible, and there is no L symbol. (−1/|F_iF_j|) equals (−1)^k sgn(F_iF_j). This proves the formulas. The ratio |ψ_m|/B_m being a power of 2 is invisible to both moduli. The raw-unit recurrence ensures every relevant symbol is nonzero. At anchor q=2α both G₁,G₂=+1 (certified below), so K₁=K₂=+1.

## Certified real partition

For kα∈(0,1), monotonicity and reflection of t give d_k=+1 on (0,(1−kα)/2) and (1−kα/2,1), and −1 between these endpoints, away from poles. For k=1 the EDS factor is −1 on (0,α) and (1−2α,1), +1 between, because α<1/3. All boundary locations of G₁,G₂ are affine in α,β, including shifts modulo 1 of the t and D sign boundaries.

Rigorous rational enclosure: x=1/z², z=w/(1−w). Define g(w)=2/sqrt((1−2w)²+w⁴), I=integral_0^1 g(w)dw. Then α=integral_0^(1/2) g/(2I), β=integral_0^wβ g/(2I), with wβ=1/(1+sqrt(1+r)). The accompanying exact integer grid bounds use N=20000, scale=10^7. For w∈[j/N,(j+1)/N], bound (1−2w)² and w⁴ separately by elementary minima/maxima; bound 2/sqrt(h) by scaled integer square roots. These are Riemann lower/upper bounds, not numerical quadrature assumptions. D(t(w)) brackets wβ in (5619/20000,5620/20000). The output is
4821562479/16310924966 < α < 477465708401/1614387789944
830992704/8155462483 < β < 41151815891/403596947486
i.e. α∈(0.2956032529,0.2957565162), β∈(0.1018940011,0.1019626540).
All fifteen distinct affine cuts (including 0 and 1) have strictly certified order throughout these bounds, by exact rational arithmetic. Evaluate the sign rules in each cell and merge adjacent equal pairs, yielding:
q in (0,β): (G₁,G₂)=(−,−);
q in (β,1−α+β): (+,+);
q in (1−α+β,1−β): (−,+);
q in (1−β,1): (−,−).
The omitted finitely many cut locations are irrelevant to frequency; the irrational orbit visits each specified point mod1 at most once. The exact common-progression relative frequencies are thus:
(+,+) 1−α; (−,+) α−2β; (−,−) 2β; (+,−) 0.
The gap-one exclusive negative region has length α−2β>0, certified between 0.0916779 and 0.0919686, approximately 0.09181256 using earlier floating integration. On the common progression, which is equidistributed in q, both characters each take both signs with positive natural relative densities and bounded gaps between occurrences. Their negative-character regions have measures α and 2β respectively. This is an unconditional asymmetric classification, not an assumption that either compatibility status equals the character.

## Implications and remaining distinction for actual signs

S_h(n)=W_n W_(n+h) J_(n,n+h). On the exclusive region S₁(n)S₂(n)=−W_(n+1)W_(n+2), whereas on its complement away from boundaries S₁(n)S₂(n)=+W_(n+1)W_(n+2). Thus the adjacent absolute root-number transition is precisely the additional arithmetic needed to decide whether the two compatibility statuses agree or disagree there.

If for a fixed h=1 or 2 one of its actual compatibility signs occurs only finitely often on the common progression, S_h is eventually constant there. On the positive-measure open region where J_h is the opposite constant, W_n W_(n+h)=−1. Every such start forces one positive and one negative original root number. Since M>4, these pairs are disjoint; equidistribution and bounded-gap real returns imply both root-number signs are syndetic (bounded gaps among all indices), with ordinary lower densities at least α/M for h=1 or 2β/M for h=2. If S_h does not become constant, both statuses occur infinitely often. Consequently either BOTH designated gaps have recurrent mixed compatibility, or both absolute root-number signs occur with bounded gaps. In particular, if either absolute sign is not syndetic, both gaps individually recur with both compatibility statuses. Also if W_n is eventually periodic of any period, refining M by that period makes both absolute pair products constant on the progression, giving both actual compatibility signs at each gap, with positive lower densities. This includes period 1 but does not assume it.

Logical limit: character data and the vertical transfer alone cannot select one designated gap for unrestricted W. For a fixed h, the graph of nonzero edges n→n+h is a disjoint union of paths (possibly isolated vertices). For either c=±1 one may choose the initial node sign on each connected component, then recursively assign W_(n+h)=c J_(n,n+h) W_n. This makes S_h=c on every selected edge, regardless of all other character data; other-gap statuses are induced and obey all cycle identities. Defining companion V_n=R_n W_n also satisfies every vertical identity. This construction is a logical countermodel, not a claim about the actual arithmetic root numbers. To force designated actual-gap compatibility without the alternative of root-number oscillation requires an independent arithmetic parity relation.

No factoring of new large sextic values, no new absolute root-number computation. Exact verification of anchor, rational integral enclosures, boundary order, and merged partition performed. Independent review and full CI pending.
