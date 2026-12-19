# Aperiodicity of the exact octic horizontal transfer

2026-12-18. AI-derived; independent review pending. Uses translated_octic_horizontal_root_transfer.md and translated_middle_norm_slip_density.md.

On m=864k+3 write G(H_m): y^2=x^3-H_m^2 x, g_k=W(G(H_m))=sign(H_m). In the normalized real circle coordinate the samples are x_k=x_0+k delta mod 1, where delta is the angle of 864P (up to orientation). The real curve J is connected (z^2-2z+2 is strictly positive, so its cubic has one real root), and P is nontorsion; hence delta is irrational. Let g(x)=-1 on Pset=[a,b] union [1-b,1-a] and +1 elsewhere, with a=r/2,b=h/2 as in the horizontal transfer note. The set and its complement both have positive measure. Interval endpoints do not affect densities. The exact horizontal law is L_l(k)=g_k g_(k+l)=W(G(H_m H_(m+864l))) for every fixed positive integer l.

## Theorem: aperiodicity on every residue class

For every l>=1, the circle step function L_l(x)=g(x)g(x+l delta) takes each sign on positive measure. Indeed, if it were +1 almost everywhere, then g would be invariant under irrational rotation by l delta. Ergodicity forces g to be constant a.e., a contradiction. If it were -1 almost everywhere, then g would be invariant under rotation by 2l delta, the same contradiction. Thus F_l=measure{L_l=-1} lies strictly between 0 and 1.

For any integer q>=1 and any residue j, x_(qk+j)=x_j+kq delta is equidistributed because q delta is irrational. The two signs of L_l occur on finite unions of intervals and their boundary has measure zero. Consequently
lim_{K->infty} K^(-1) #{0<=k<K: L_l(qk+j)=-1}=F_l
independently of q,j. The complementary density is 1-F_l. In particular L_l is never eventually periodic, nor eventually constant on ANY arithmetic progression. The absolute sequence g_k has the same stronger aperiodicity property. Also for a fixed starting index j the function l -> g_j g_(j+l) is not eventually periodic in the lag.

## Quantitative obstruction to a periodic normalized companion

Write C_k=Vtilde_(864k+3), W_k=W(E_(t_(864k+3))). The horizontal identity in the previous note gives W_k W_(k+l) C_k C_(k+l)=L_l(k). If B_k=C_k C_(k+l) is eventually periodic of some period q, with frequency rho of -1 in a period, the preceding residue-class result gives the exact mismatch density
d=F_l(1-rho)+(1-F_l)rho >= min(F_l,1-F_l)>0.
Every mismatch forces W_k != W_(k+l). Each positive W can account for at most two mismatches (and the same for each negative W), so both signs have lower density >= d/2 among these samples, ignoring O(l) end effects. At l=1 the exact lag density from the previous note is F_1=2(1-h-r)~0.663570901240172. Thus either sign has lower density at least (2(h+r)-1)/2~0.168214549379914 on this progression IF the normalized companion horizontal sequence is eventually periodic (or agrees with such a sequence off a density-zero set). Densities on the full orbit contributed by this progression are divided by 864.

This is unconditional aperiodicity of the octic horizontal rule and a conditional absolute sign theorem. It proves neither periodicity nor absence of synchronization of the normalized companion. Under eventual constant original W, the companion must exactly reproduce the aperiodic octic horizontal word eventually. Aperiodicity of the octic alone does not contradict such reproduction. The distinction between the circle phase (period 1 as a function on R/Z) and orbit index (aperiodic) is essential.
