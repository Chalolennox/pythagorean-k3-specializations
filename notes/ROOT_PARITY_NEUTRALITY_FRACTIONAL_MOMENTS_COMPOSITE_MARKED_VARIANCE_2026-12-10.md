# Collective fractional moments and composite marked Kummer incidence

AI-derived; independent review pending. Continues 9e8c8c1, f2845e9, d1b3ebe and 7c73254. New GRH fractional-moment convergence for arbitrarily large fixed auxiliary rank, and unconditional composite/prime-power projective collision/variance estimates, valid even after restricting the prime weights to the distinguished marked population. In particular includes the previously omitted repeated factor ell^2. No proof of distinguished rank-one boundary convergence or Problem H. Main and PR83 unchanged. Executed exact local Python checks of 20897 pair intersections, four prime-power and one CRT variance identities, five exponent choices. No numerical L-values or actual new reduction-prime distribution scan.

## 1. Collective power moments

Use arbitrary fixed rank r available in each feasible inert sector via the paired twists of 9e8c8c1. K=K_p^(r) divides I=N_p/ord P. Write M_X(f)=(log X)/X sum_{p~X,inert} n_L(p) f(p), with bounded weights; fixed bad primes omitted. For every fixed 0<u<1, choose integer r>(4u+6)/(1-u). Then under preceding Dedekind GRH, M_X(K^u) tends to a finite constant.

Proof. Unconditional rank-r height bound gives M_X(1_{K>=Y})<< X^(2/r) Y^(-1-2/r) for 1<=Y<=3X. Dyadically sum K^u on K>Z to get M_X(K^u 1_{K>Z})<< X^(2/r) Z^(u-1-2/r), since u<1. For B<K<=Z, positive rank-one quotient bound of d1b3ebe for general modulus m gives M_X(1_{m|K})<=M_X(1_{m|I})<< g(m)/m² + sigma_1(m) X^-1/2 log^C X, g multiplicative with bounded summatory mean from prior note. Thus M_X(K^u 1_{B<K<=Z})<< sum_{m>B} m^(u-2)g(m) + X^-1/2 log^C X sum_{m<=Z} m^u sigma_1(m) << B^(u-1)+X^-1/2 Z^(u+2) log^C X. Summatory sigma_1(m)<<Z² by divisor sum. Pick theta with 2/[r(1-u)+2]<theta<1/[2(u+2)], Z=X^theta. Both errors vanish by power saving. For fixed B, use positive Jordan-type divisor expansion K^u=sum_{m|K} J_u(m), J_u(m)=m^u prod_{q|m}(1-q^-u). Finite truncation at B has limit by fixed-level Chebotarev (all joint divisibility conditions over fixed sector fields), difference bounded by K^u 1_{K>B}. Let X then B go to infinity. Constants may depend on r and u; cannot let r grow with X. No u=1 conclusion. This also works for bounded eligibility weights and each sector separately.

Consequently sum_{p inert} n_L(p) w(p) K^u/(p log p)<infinity for any fixed beta>=0, w=(loglog(3p))^beta. Moreover for any delta>0 choose u<1 with u(beta+1+delta)>beta+1 and then r large enough. By Markov and the bounded moment, discard K>(loglog X)^(beta+1+delta) with summable weighted harmonic mass O(1/[log X (loglog X)^(u(beta+1+delta)-beta)]). This does not give a bound on I. It allows the collective group to recover all rough cyclic quotients (including repeated powers) of I outside the discarded population.

## 2. Composite cyclic quotient and full primitive directions

For good degree-one primes in a fixed feasible sector, let m|I with each ell|m cyclic ell-primary part of J(F_p), p not dividing m (equivalently for ell|N_p, A!=I with eigenvalue1). Then J(F_p)/m J(F_p) is cyclic of order m and P is zero in this quotient. Choose an isomorphism to Z/m and record w=(v0,...,v_{r-1}) from the r characteristic-zero points; v0=0. If gcd(K,m)=1, the helper vector is primitive mod m (at least one coordinate unit mod each ell|m), since the collective index has no ell factor. This is a direct finite-group statement, no full affine image at ell^a required. More generally any primitive full vector defines a class modulo (Z/m)^*, with its kernel in Z^r of index m; changing the isomorphism multiplies w by a unit. For m with all factors >X^alpha, alpha>0 fixed, and K <= polyloglog X as in section1, primitivity automatic. In fact earlier rank-seven height theorem already permits discarding all joint ell misses for these factors (choose sufficiently large fixed rank); fractional moments sharpen small-index control.

For any divisor d|m, reduction of the primitive direction defines a kernel lattice Gamma_d of index d. Its image in J(F_p) lies in d J(F_p) of order N_p/d. The shape-free denominator lemma of 9e8c8c1 gives, for fixed class mod d and level m, log-weight mass W_d<<X^(1+2/r)/d (same even without conditioning on m or v0=0). May restrict prime weights to any subset, e.g. marked event, eligibility, prime/semiprime residual. Degree-one places contribute bounded multiplicity. Thus C_d=sum_{classes mod d} W_d² << X^(1+2/r) T_m/d, T_m total mass for level m. For d=1 C_1=T_m².

## 3. Projective incidence over prime power rings

For R=Z/q^a, let n>=3 be number of projective coordinates (n=r for full directions, n=r-1 for helper directions on marked population). Primitive vectors modulo R units form projective points. Their number M_a=q^((a-1)(n-1)) (q^n-1)/(q-1). Orthogonal primitive projective directions to a fixed primitive v number k_a=q^((a-1)(n-2)) (q^(n-1)-1)/(q-1), since take v to e1 by GL_n(R). For v,v' primitive let t in {0,...,a} be largest b with same projective reduction mod q^b, b=0 automatic. After v=e1 and a change in last n-1 coordinates, v'=(b0,q^t,0,...,0) when t<a (unit absorbed); t=a same projective point. Orthogonal c must have c1=0 and q^t c2=0, with c2 a nonunit for t<a, hence last n-2 coordinates primitive. Counting and dividing by phi(q^a) gives intersection
 lambda_a(t)=q^t q^((a-1)(n-3)) (q^(n-2)-1)/(q-1), 0<=t<a;
 lambda_a(a)=k_a.
All increments nonnegative. For t=0, lambda_a(0)<=k_a²/M_a since (q^(n-2)-1)(q^n-1)<(q^(n-1)-1)^2. For b>=1, (lambda_a(b)-lambda_a(b-1))/M_a << q^(b-2a) (uniform in q,a for fixed n); lambda_a(0)/M_a<<q^-2a. With arbitrary nonnegative weights W(v), exact centered variance
 sum_c E(c)^2=(lambda_a(0)-k_a²/M_a)T² + sum_{b=1}^a (lambda_a(b)-lambda_a(b-1)) C_(q^b),
 E(c)=sum_v W(v)(1_{c dot v=0}-k_a/M_a).
This captures all near coincidences, not merely exact direction collisions.

## 4. CRT variance bound, including marked helper population

For composite m, CRT gives product of local projective spaces. M_m=prod M_a, k_m=prod k_a. Intersections multiply. Expand the product of local lambda_a(0)+sum_{b>=1} Delta lambda_a(b) 1_{same class mod q^b}. The result is exact
 sum_c E_m(c)^2=(prod lambda_a(0)-k_m²/M_m)T_m² + sum_{1<d|m} A_m(d) C_d,
 A_m(d)=prod_{q^a||m} [lambda_a(0) if v_q(d)=0, else Delta lambda_a(v_q(d))].
The first term nonpositive. A_m(d)/M_m<< C^omega(m) d/m². Using section2 gives
 (1/M_m) sum_c |E_m(c)|² << C^omega(m) tau(m) X^(1+2/r) T_m/m².
This holds for all full primitive directions, or for the helper projective directions of dimension n=r-1 when weights restricted to v0=0. The denominator bound still uses rank r because the full coefficient lattice is Z e0 direct sum the helper kernel, index d. No hypothesis of uniform distribution of helper coordinates given the marked event. It is an actual prime-weighted discrepancy bound within the marked population, averaged over helper directions.

If all prime factors of m exceed X^alpha and Omega(m)<=fixed K0 (e.g. K0=2 includes ell^2), each p~X has O_{alpha,K0}(1) such divisors m|N_p and sum T_m<<X. Hence
 sum_{m>=L} (1/M_m) sum_c |E_m(c)/X|² << X^(2/r)/L².
Includes repeated factors and distinct semiprimes, and any restricted prime weights of bounded multiplicity. This is unconditional for the primitive part; earlier collective tail (under GRH for fractional moment, or appropriate unconditional height cutoff) handles nonprimitive marked rough factors. The average bound does not estimate total marked mass T_m itself. In particular it cannot be divided by the tiny probability of the fixed marked event to infer a rank-one mean. Full original boundary remains open.

## 5. Literature and exact checks

Checked HTML abstracts of Einsiedler–Mozes–Shah–Shapira, Equidistribution of primitive rational points on expanding horospheres, https://arxiv.org/abs/1305.2678 ; effective version https://arxiv.org/abs/2212.07408 ; Akbary–Ghioca–Murty, Reductions of points on elliptic curves, search results. The equidistribution results concern their prescribed rational point families, not actual Frobenius sampling or shrinking marked hyperplanes. No use of those theorems to assert uniform prime distribution. New variance proof is elementary finite-ring incidence plus previous denominator lemma.

Actually executed Python script in local container: prime-power parameters (q,a,n)=(2,2,3),(2,3,3),(3,2,3),(2,2,4), projective sizes 28,112,117,120. All 20897 unordered pair intersections including diagonals verified, four exact weighted variance identities. CRT level6 rank3, 91 directions, exact variance PASS. Five exponent overlap checks at u=1/4,1/2,3/4,9/10,99/100 with ranks 11,17,37,97,1001, respectively, PASS. No actual new prime scan or L-values. Main and PR83 unchanged.