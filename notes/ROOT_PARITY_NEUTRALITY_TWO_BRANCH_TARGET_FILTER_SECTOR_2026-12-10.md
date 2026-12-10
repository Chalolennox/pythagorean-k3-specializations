# Two-branch quotient and a sector where target filtering cannot rescue negative convergence

AI-derived, independent review pending. Continues e0ca5ef, 18ffdfd and 93cd25a, and the earlier branch regular-part comparison. New exact identity for both finite-level weights and negative discrepancy after adjoining T. On upper rough-index sector I=2r with T outside <P>, the sum of the two negative tails equals twice the unweighted rank-one eligible incidence (normalization per target), modulo an absolutely summable error. This gives a necessary sector-specific test for the target-conditioned fallback under hypothetical individual divergence. No assertion of divergence on that sector, no closure of either tail, no Problem H conclusion. Main and PR83 unchanged. Actual local 87840 finite quotient checks and 14 eligible x rows at inert primes <=10000, all PASS.

## 1. Exact two-branch quotient

Let G=J(F_p), H=<P>, D=G/H, I=|D|, q=Q mod H for eligible point Q, tau=T mod H, 2tau=0. Write C=<tau>, e=|C| (1 or2), D'=D/C, q'=q mod C. For each level m define w_m^0=|D/mD| 1_{q in mD}, w_m^1=|D/mD| 1_{q-tau in mD}; full w^0,w^1 with q or q-tau zero and weight I. Then identically
 (w^0+w^1)/2 = |D'| 1_{q'=0},
 (w_m^0+w_m^1)/2 = |D'/mD'| 1_{q' in mD'}.
Proof: in quotient D/mD, translation by tau_m has order e_m in {1,2}; if q lies in its subgroup, exactly 2/e_m of the two branches hit. Therefore combined finite weight is 2|D/mD|/e_m; otherwise zero. Same full argument at D. The previous branch note already identified the arithmetic mean of full exposures with <P,T>; here extend to all levels and signed and negative errors.

For individual negative terms Delta_-^i=w_m^i 1_{w^i=0}, if C intersect mD={0} (so e_m=e), exact
 (Delta_-^0+Delta_-^1)/2= |D'/mD'| 1_{q' in mD', q'!=0}.
Indeed if q in C and finite test passes, exactly the actual branch hits also pass the finite test; if q outside C neither actual branch hits. If e_m<e (tau nonzero killed by quotient), and q in C, there can be individual false positives despite q'=0; do not assert equality in that case. Sufficient for e_m=e: m divisible by exponent of D_2 (so mD contains no nonzero 2-primary element). This holds on prior endpoint rough residual I=s r, s|m, gcd(r,m)=1, r odd, since s contains entire 2-part.

## 2. Exact target filter on the rough residual

In residual I=s r with s|m, gcd(r,m)=1, D=D_s x D_r (coprime primary components), |D_s|=s, |D_r|=r, tau in D_s. Then mD=0 x D_r and I_m=s. Writing q=(q_s,q_r), get
 w_m^0+w_m^1=(2s/e) 1_{q_s in C},
 Delta_-^0+Delta_-^1=(2s/e) 1_{q_s in C,q_r!=0},
 (w^0+w^1)-(w_m^0+w_m^1)=(2s/e) 1_{q_s in C}(r 1_{q_r=0}-1).
No assumption cyclic D_r needed for these identities. If s=2 and e=2, q_s always lies in C=D_s, so target conditioning on small part DISAPPEARS in the two-branch sum:
 Delta_-^0+Delta_-^1=2 1_{q_r!=0},
 signed combined error=2r 1_{q_r=0}-2.
This is per eligible point (if sum degree-one places of eligible field L with 1/2 weight for b signs, retain that same factor throughout). Both target signs y and -y obey same identities. Does not imply same individual branch is hit at all primes.

A concrete sufficient congruence e=2 is (2/p)=-1: standard 2-isogeny descent map G -> F_p^*/F_p^{*2}, alpha(O)=1, alpha(T)=2, alpha((x,y))=x mod squares for x!=0, is a group homomorphism. P=(1,1) in kernel, T outside it when 2 nonsquare, so T not in H. For p=3 mod8, moreover p=3 mod4 implies unique nontrivial rational 2-torsion (other roots 1±i absent); T not twice a point since alpha(T) nontrivial. Thus v2(N)=1 and P has odd order (alpha maps to order2), so v2(I)=1 automatically. This does NOT force all of s=2 since odd small factors may occur. On inert p, p=3 mod8 is also the degree-one sector of L(sqrt3,sqrt(-6)): (-3/p)=-1 and both new chars +1 imply (-1/p)=-1,(2/p)=-1, and conversely. No claim that individual divergence over this field forces s=2.

## 3. Rank-two height removes rough-accessible pairs unweighted above sqrt

On residual I=s r, q_r=0 implies K=|D/<q>| divisible by r (the entire D_r remains). P,Q are independent modulo torsion over fixed L by earlier certificate. Rank-two denominator theorem therefore counts such p~X with r>=Y by O((X/Y)^2/log X), uniformly in r,s,m. No union over r needed. For Y=sqrt X (loglog X)^a, and weight w(p)=(loglog(3p))^beta, bounded eligible degree-one multiplicity gives weighted harmonic mass O(1/[log X*(loglog X)^(2a-beta)]), summable on dyadic X when 2a>beta+1. Or use Y=X^(1/2+eps) for power saving. This counts the UNWEIGHTED incidence; cannot apply it to full positive exposure weight I.

Now restrict to s=2,e=2 and r>=Y in the previous endpoint residual. Let A(X) sum over those eligible pairs w(p)/N_p, with common convention for degree-one multiplicities. Let B(X) sum w(p)(Delta_-^0+Delta_-^1)/N_p over same pairs. Then
 0 <= 2 A(X)-B(X) = 2 sum_{sector,q_r=0} w(p)/N_p
 << 1/[log X*(loglog X)^(2a-beta)].
Thus summed over dyadic blocks, combined negative tail finite iff unweighted eligible rank-one harmonic incidence on this sector finite. If the latter diverges even at beta=0, at least one original branch has divergent unweighted negative tail. Universal individual rank-one divergence does NOT imply divergence on this particular sector; may concentrate lower window, odd small cofactor, other congruence classes, or only after extra weights. This is a necessary test for a possible target-conditioned rescue, not a claim it fails.

If rank-one incidence diverges here but total signed two-branch error series on this sector converges, the rare accessible pairs must supply divergent positive mass: signed sum is exactly 2 sum w(p)(r 1_{q_r=0}-1)/N_p. In particular with w=1, the contribution sum_{q_r=0} 1/d_p (d_p=N_p/(2r)) must diverge, in spite of summably small harmonic prime incidence. Thus compensation would have to occur by large exposure weights on sparse accessible targets, not by cancellation between the two branch filters. No proof or disproof of that compensation. Positive and negative tails elsewhere could also compensate in the global signed series.

## 4. Checks and limitations

Actually executed Python exhaustive finite abelian groups Z/a x Z/b with 1<=a<=8,a|b<=24, every tau with 2tau=0, m=1..12 and every q: 87840 cases. Checked exact combined actual and finite weights, and negative identity whenever C intersect mD trivial. Also executed direct finite-field scan p<=10000, p inert mod3, p=3 or5 mod8, p!=23. Counted N by squares, exact orbit of P, confirmed T outside H at every such p; then selected I=2r with r odd>1 (not asserted to meet asymptotic rough thresholds), checked eligible sextic x rows and both branch weights with m=2. 14 eligible x rows: 11 rough-inaccessible, 3 accessible to <P,T>. No eligible row with r>sqrt p in this small sample. Examples p1259,I6,t724 (only translated passes finite test, not actually accessible); p1637,I70,t163 and1474 (same). These are finite tests of identities only, not density data or actual upper-residual distribution. No L-values, no new convergence result. Main and PR83 unchanged.