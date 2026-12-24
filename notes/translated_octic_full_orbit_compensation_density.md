# Octic-only compensation density over the translated middle orbit

2026-12-18. AI-derived, independent review pending. Corollary of translated_octic_boundary_large_prime_parity.md and translated_middle_norm_slip_density.md. Same progression m=864k+3, Q_m=mP+T; no claims about other progression classes or absolute root sign infinitude.

The octic N(t) has its two real zeros alpha<beta and is positive outside (alpha,beta). Write r=u(1-beta), h=u(1-alpha), l=u(2), where u is the normalized elliptic integral in the preceding notes. Since t=1-z and z>=0 on the real orbit, H>0 on 0<=z<1-beta and z>1-alpha. The previous exact local identity sigma(H)=-sign(H) (inert p>=5, p=3 mod4, odd valuation) yields
    density(sigma(H)=-1)=r+1-h=0.475267990352288...
    density(sigma(H)=+1)=h-r=0.524732009647712...
    mean(sigma(H))=2(h-r)-1=0.049464019295424...
The two real sheets are included in u. Decimals are numerical quadrature, not certified intervals. These are exact limiting frequencies in terms of the integrals, not a random-prime heuristic. Negative is a sign reversal by the octic factor alone, not identical to reversal by the complete transfer R=-sigma(H) sign(U).

For comparison, uniform angular measure on the entire original parameter circle (not the elliptic orbit sampling) gives real H>0 frequency 1-(atan(beta)-atan(alpha))/pi=0.500183763813174...; the identity sigma(H)=-sign(H) was established only on the progression, so this latter percentage concerns real H sign only.

For each fixed rational-prime cutoff X, let S_X be the finite inert octic parity product and L_X=sigma(H) S_X the remaining odd-inert sign; let b_X=mean(S_X). By the finite-prime valuation-depth periodic approximation proved in translated_octic_boundary_large_prime_parity.md, S_X is independent of the real orbit position in limiting density. Thus
    mean(L_X)=b_X [2(h-r)-1],
    density(L_X=-1)=(1-b_X [2(h-r)-1])/2.
Since |b_X|<=1, uniformly for EVERY finite X,
    r+1-h <= density(L_X=-1) <= h-r.
So between 47.526799...% and 52.473201...% of all progression samples have odd inert octic parity beyond any fixed cutoff. The same bounds hold conditional on any fixed additional finite local-clock event of positive density, independent of the real coordinate, by replacing b_X by the conditional mean. In particular the exact full octic frequency is unchanged under such conditioning. No independence from the infinite inherited sextic parity is established. For each fixed sample L_X tends to +1 as X grows, but the above uniform lower bound prevents convergence in orbit density. Under eventual negativity of W, V=sigma(H) sign(U), so the extra U factor matters: the actual positive V frequency then is 1-(r+h-l), not h-r.

Within the region U>0 (z<2), density(sigma(H)=-1 | U>0)=r/l=0.121315781508463..., positive density=(l-r)/l. Within U<0, density(sigma(H)=-1 | U<0)=(1-h)/(1-l)=0.987486469024480... . These are real-region conditional frequencies, not a claim that the two real regions are identically distributed.
