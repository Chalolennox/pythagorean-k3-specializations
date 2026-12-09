# Explicit formula for finite-level Kummer exposure

AI-authored; independent review pending. Continues 652d9ab and 7003704. Strong neutrality, nP branch. New unconditional finite-level theorem, not an asymptotic theorem for full orbit exposure or proof of neutrality finitude/infinitude. No new exact neutral index. Main and PR83 unchanged. Actual computations: full100000-zero table via same GitHub mirror as 7003704, JS explicit-formula evaluation and independent Eratosthenes prime-power count; local Python/SymPy modular irreducibility certificates and level2 sums on existing 30m root table through100000 (not regenerated), active table through100000.

## 1. Finite-level exact identity

At good p away from m and fixed exceptional primes, let G=J(F_p), H=<P>, H_m=H+mG, I_m=[G:H_m], and C_m=# eligible sextic points in H_m. Eligible means D(t)=0, x=1-t, y²=Y=(1-t)(1+t²), gamma=2t(1-t²) nonzero square. Define W_m(p)=I_m C_m. For any eligible Q, the number of pairs k mod m,V in G with [m]V=Q-[k]P equals m I_m if Q in H_m and zero otherwise: if r is order of P in G/mG, exactly m/r residues k solve the congruence, each has #G[m]=[G:mG] lifts. Thus
 W_m(p)=(1/m)sum_(k=0)^(m-1) # {eligible Q,V:[m]V=Q-[k]P}.
At each fixed p this stabilizes to I_p |R_p| once m is divisible by exponent of G/H. Then W_m(p)/#G=|R_p|/d_p. No pointwise monotonicity claimed for W_m(p): index increases but accessible set shrinks.

Let L=Q(t,y,b) where D(t)=0,y²=Y,b²=gamma. Degree24, transitive by 652d9ab. Over Q the finite scheme S_(m,k) of triples (t,y,b) with [m]V=Q-[k]P is finite etale, size24m², away from finite bad primes. Over Q it corresponds to a product of number fields L_(m,k,j), j=1..r_(m,k), with r the number of Galois orbits. Each eligible Q has two b choices. Hence W_m(p)=(1/(2m)) sum_(k,j) #degree-one primes above p of L_(m,k,j) away from bad primes. Let r_m=sum r_(m,k), k=0..m-1; kappa_m=r_m/(2m).
Exact Euler-log identity for Re s>1:
 sum_p W_m(p)p^-s = (1/(2m))sum_(k,j) log zeta_(L_(m,k,j))(s) - A_m(s).
Here the left sum excludes fixed bad primes for m, and A_m consists of prime ideals of residue degree >=2, powers >=2 of degree-one ideals, and bad Euler factors, absolutely convergent holomorphic on Re s>1/2 (using logarithm defined by Euler series). Thus as real s down to1, singular part kappa_m log(1/(s-1)), equivalently kappa_m log zeta(s), and residual bounded. By fixed-field prime ideal Mertens/Chebotarev,
 E_m(X)=sum W_m(p)/#J(F_p)=kappa_m loglog X+O_m(1).
Replacement of #J(F_p) by p costs O_m(1) by Hasse, W_m bounded at fixed m. Weighted Chebyshev sum Theta_m(X)=sum W_m(p)log p = (1/(2m))sum psi_(L_(m,k,j))(X)+O_m(sqrt X log²X), because prime ideals/powers of norm p^a,a>=2 and bad primes contribute within that error. Apply standard Dedekind explicit formulas to each term. Ordinary zeta component is kappa_m times ordinary psi, with remaining spectral contribution from quotients zeta_L/zeta (or log derivative differences), no Artin holomorphy assumed. Individual fixed-field errors not uniform in m. At least one orbit per k, hence kappa_m>=1/2. If m'=h*m, for k'=k+mj map division point V to [h]V+[j]P, a Galois-equivariant surjection S_(m',k')->S_(m,k). Therefore r_(m',k')>=r_(m,k) and kappa_(m')>=kappa_m. This monotonicity is for coefficients, not local exposure. Interchange of m and X limits is open; no inference kappa_actual>=1/2 or equality.

## 2. Exact certificates kappa_1=kappa_2=kappa_3=1/2

For level m, over L choose fixed Q=(1-t,y). Its translates Q-kP are nontorsion by 7242ac6. Their m-division points have m² distinct x-coordinates: equality x(V)=x(V') forces V'=±V; opposite sign would imply 2(Q-kP)=O, impossible. Each x identifies its unique preimage, hence irreducibility of x division polynomial over L proves transitivity. For modular witnesses choose degree-one places of L by Hensel: simple root t and nonzero square Y,gamma. At p7 t=3,D'=6,Y=1,gamma=1; either y=1 or6. At p47 t=9,D'=33,Y=2,gamma=17=8², choose y=7. All computed exactly.

m=2: x([2]V)=(x²-2)²/(4x(x²-2x+2)). At p7,t3,y1, x(Q)=x(Q-P)=5 (Q=(5,1), Q-P=(5,6)). For both k=0,1, division polynomial reduces to x^4+x^3+x²+2x-3, irreducible mod7 by exact SymPy factorization. Thus each S_(2,k) is transitive, field degree96. r_2=2.

m=3: psi3=3x^4-8x³+12x²-4; V=2x^6-8x^5+20x^4-40x²+32x-16; numerator x psi3²-4x(x²-2x+2)V, denominator psi3². Verified rational map by direct triplication of every finite point over p=7,47,83,101 (including poles). For each k form numerator-x(Q-kP)*denominator. Exact modular factorization degree patterns:
k=0: p7,t3,y1,Q=(5,1): [3,3,3]; p47,t9,y7,Q=(39,7): [1,8].
k=1: p7,t3,y1,Q-P=(5,6): [3,3,3]; p47,Q-P=(33,19): [1,8].
k=2: p7,t3,y6,Q-2P=(6,3): [3,3,3]; p47,Q-2P=(22,29): [1,8].
All squarefree, leading coefficient1. A proper factor over L would have degree3 or6 from first place, degree1 or8 from second, impossible. Distinct embeddings of same L at different primes (or ordinate signs) allowed. Thus each S_(3,k) is transitive, field degree216, r_3=3. kappa_1=kappa_2=kappa_3=1/2. No claim kappa_6=1/2 (separate independence needed). These certificates concern finite schemes, not actual subgroup accessibility at every p.

## 3. Actual numerical explicit-formula test

Using full100000 ordinates from same public GitHub mirror of Odlyzko data (no new full original checksum), strictly positive line zeros, evaluate base X-log(2pi)-.5 log(1-X^-2) minus sum over first K positive ordinates of 2sqrt(X)*(.5cos(g log X)+g sin(g log X))/(.25+g²). Independently sieve primes to100000 and sum log p for each p^a<=X. Table X,exact psi, K1000,K10000,K100000:
100.5,94.0453112293574,94.1695687266096,94.05068606026668,94.04785318437449
1000.5,996.6809122471753,996.6480262901007,996.7229202465833,996.6822082707764
10000.5,10013.39669326311,10018.348867769739,10013.656605617849,10013.408725425705
100000.5,100051.56402565798,100053.50240846352,100053.8492527691,100051.98764967469.
Numeric double precision only, no certified truncation error. Formula for full sum includes all nontrivial zeros, not an assumption RH for unseen zeros. Standard reference https://mathworld.wolfram.com/ExplicitFormula.html .

## 4. Actual finite-level exposure sums

Existing circle_roots_30m.csv.gz through100000, exclude p23, ch!=1 and Y nonsquare, count both ordinate signs. Level2 count W_2 by exact quartic root count via gcd(f,x^p-x) over F_p (SymPy gf_gcd, gf_pow_mod); f for x coordinate Q-kP. Each rational x corresponds to a unique rational preimage because Q-kP non-2-torsion; verified for data by nonzero ordinates (no target 2-torsion in eligible cases here). For k0 both signs same x; k1 translate both signs separately. Compute W2 as half sum of four root counts per t. No new prime scan. Values B, sum C_1/p, sum W_2/p, actual orbit sum |R_p|/d_p, half ordinary prime harmonic sum over p>=5,p!=23, raw ambient count, raw W2 count:
1000,.617899273265287,.2477607744493893,.23841110656452802,.6606342664860945,82,64
10000,.7514953369613483,.35625837765909757,.34821595860830123,.8031241765153311,556,476
100000,.8643933408730926,.47646366171617976,.4700374182793723,.9142302924221828,4736,4788.
First two columns use p rather than group order; finite comparisons are not exact difference of accessibility corrections with same denominator. Small difference between level2 and orbit does not bound absolute correction; possible cancellations. No level3 full-table computation. These results suggest dyadic descent may explain much of finite constant offset but prove no asymptotic tail bound.

## 5. Target

Prove kappa_m=1/2 for all sufficiently divisible m (or determine where it increases), then a uniform quantitative estimate for difference of actual and finite-level exposure. Fixed-level equality, even for all m, would not justify interchange of limits or independence among primes. The new explicit-formula machinery isolates exact field-zeta factors rather than imposing a pairing with ordinary zeta zeros. It does not determine finitude or infinitude.
