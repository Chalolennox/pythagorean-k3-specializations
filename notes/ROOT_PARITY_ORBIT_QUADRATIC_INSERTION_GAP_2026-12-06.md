# Short elliptic relations give quadratic orbit insertion gap and full-power ideal gcd bound (2026-12-06)

AI-authored proof given, independent mathematical review pending. Follows ROOT_PARITY_ORBIT_PENCIL_INSERTION_GAP_2026-12-06.md and ROOT_PARITY_RING_FREE_JORDAN_BLOCK_2026-12-06.md. Reuses the fixed target independence from PRIMITIVE_GCD_LATTICE_FROBENIUS_TAIL_2026-12-04.md. No new computation, no claim of priority, no sign distribution or Problem H conclusion.

## 1. Statement

Let Q_n,j=[n]P+jT for n>=1 and j=0,1, t_n,j=1-x(Q_n,j)=u_n,j/v_n,j in primitive coordinates, beta_n,j=v_n,j*theta-u_n,j. Let I_n,j be the good (outside 2,3,23) part of the integral principal ideal (beta_n,j) in K=Q(theta), D(theta)=0, and N_n,j=N(I_n,j). The gcd of two integral ideals here has prime exponents equal to the minimum of their two exponents. There is a fixed constant C>0 such that for all 1<=n<m and both choices j,l,
    log N(gcd(I_n,j,I_m,l)) <= C*m.
The same estimate holds with right side C*n for comparisons between distinct branches at the same index. This controls full common prime powers at the SAME K-prime, not the ordinary gcd of rational sextic values where different roots modulo p may be involved. It is uniform in both indices, and does not require primality/factorization of any specialized value. The fixed target independence, canonical height bounds and finite unramified good support are the only elliptic inputs. The quadratic gap below additionally uses the preceding full good-prime mass theorem.

## 2. Local target congruence at every common prime power

Fix A=(1-theta,sqrt(delta)) in J(L), delta=(1-theta)(1+theta^2), L=K(sqrt(delta)). Its coordinates are integral and its y-coordinate is a unit away from S: the norms of 1-theta and 1+theta^2 have support in S. L/K is unramified outside S since delta is an S-unit and 2 is inverted. K/Q is unramified there as well. At any good prime q dividing both pencil ideals to exponent e>=1, the rational denominators v_n,j,v_m,l are p-adic units (p below q), by primitivity. The x-coordinates of both rational points are congruent to 1-theta modulo q^e. The points have integral local coordinates, as x is integral and y^2 is integral; their y-coordinates are units since delta is. Choose a prime Q of L above q at which the reduction of A agrees with Q_n,j. Such a choice exists: the residue square root of delta is the nonzero rational y-coordinate of Q_n,j, so q splits in L/K. In fact the y-coordinate of Q_n,j agrees with that of A modulo Q^e, since their squares agree modulo Q^e and their sum is a unit. Similarly Q_m,l agrees modulo Q^e with s*A for some s in {+1,-1}. These are congruences of sections of the smooth elliptic group over the local ring modulo Q^e, so group operations preserve them. No assumption of exact valuation one is needed.

## 3. Short integer combination

Fix positive integers a,b and write d=b*m-a*n, c=b*l-a*j mod 2. For the two possible signs form the fixed-field algebraic points
    R_s=[d]P+cT-[s*b-a]A, s=+1,-1.
Every common q^e gives a prime Q of L with R_s reducing to the identity modulo Q^e for one of the signs, by the preceding congruence and the group law.

The points P,A are independent modulo torsion: the nontrivial automorphism of L/K sends A to -A and fixes P (delta is negative at the positive real embedding of theta, hence nonsquare). A is nontorsion by the existing completely split good-prime certificate at 2621 and 93491, with J group orders 2680 and 94022, gcd 2, neither residue characteristic dividing the other group order; A is not 2-torsion. Thus if [d]P-[k]A is torsion, then k=0 by subtraction of the conjugate, and then d=0. For n<m and a,b positive, simultaneous d=0 and s*b-a=0 is impossible, since it would imply m=n for s=+1 or a=-b for s=-1. Hence both R_s are nonzero. For n=m and j!=l take a=b=1: R_+=T is nonzero, and R_-=T+[2]A is nonzero.

For a nonzero R_s let B_s be the integral ideal of L whose local exponent is max(0,-v_Q(x(R_s))/2) (the denominator root ideal; if x=0 use exponent zero). At a good prime where R_s reduces to the identity modulo Q^e its formal parameter has valuation >=e, and the x-coordinate has valuation -2 times that valuation. Consequently Q^e divides B_s. For distinct q the assigned primes Q are distinct, and ideal norm N_{L/Q}(Q)>=N_{K/Q}(q). Multiplication of all these divisibilities proves
    log N(gcd(I_n,j,I_m,l)) <= log N(B_+)+log N(B_-).
The canonical height on the fixed curve over L is a quadratic form; the height comparison h(x(R))=2*hat h(R)+O(1) is uniform. The absolute logarithmic height bounds the denominator root norm by [L:Q]*h(x(R))/2 (for x=0 denominator norm one). Thus each log N(B_s) << d^2+(s*b-a)^2+1, with fixed constants, and
    log N(gcd(I_n,j,I_m,l)) << d^2+a^2+b^2+1.
This is a full-valuation bound, not just a radical bound. For same-index cross-branch comparisons the above a=b=1 actually gives O(1), stronger than the stated O(n).

If m>=n^2 choose a=b=1 only if d is small; instead use the trivial bound log N(I_n,j)<=6 log H_n+log 56=O(n^2)<=O(m), from canonical heights. Otherwise n<m<n^2. Put B=floor(n/sqrt(m))>=1. Dirichlet approximation of m/n gives 1<=b<=B and integer a with |b*m/n-a|<=1/B (choose a nearest integer, positive since b*m/n>1). Since B>=n/(2 sqrt(m)),
    |d|<=n/B<=2 sqrt(m),
    a<= B*m/n+1<=sqrt(m)+1,
    b<=n/sqrt(m)<=sqrt(m).
Substitution yields the claimed uniform O(m). The proof uses elementary simultaneous approximation in the two integer indices, not a large sieve or an estimate for elliptic logarithms at varying primes.

## 4. Quadratic gap and near-total new-prime mass

If I_n,j divides I_m,l then the gcd is I_n,j. The previous orbit mass theorem gives log N_n,j=(12*hat h(P)+o(1))*n^2, uniformly over the two branches. Therefore for any such inclusion as n tends to infinity, m>=c*n^2 for a fixed c>0. For equal indices on different branches inclusion is impossible for all sufficiently large n by the O(1) bound. In particular the indices in [N,c' N^2] with sufficiently small fixed c'>0 are an antichain for distinct full-good-ideal inclusion, even across branches.

If exactly one new good degree-one eligible prime q of valuation one is inserted without changing old valuations, N_m,l=p*N_n,j, p=N(q). The same mass theorem and m>=c*n^2 give
    log N_n,j/log N_m,l = O(n^2/m^2)=O(1/n^2),
    log p/log N_m,l = 1-O(1/n^2).
Also log N_n,j=O(m)=O(sqrt(log N_m,l)), so N_m,l/p <= exp(C' sqrt(log N_m,l)) for a fixed C'. These estimates strengthen the previous exponent 4/5-o(1) to a near-total logarithmic mass constraint. With any fixed number k of inserted primes their product has the same near-total mass; no assertion that any individual one dominates beyond the 1/k lower bound. A chain of exact insertions would have at least quadratic growth at each sufficiently large step. These are necessary conditions, not existence assertions. Even a new prime of almost total mass is not prohibited by known results on sextic values in this thin sequence.

## 5. Scope and remaining question

The proof constrains shared prime powers at the same root in the pencil; it does not control pairs of prime factors at distinct roots, and it does not apply to mere support containment without a lower bound for inherited radical mass. It is not a proof of independence of parity signs. It supplies a genuinely orbit-specific obstruction to the exact abstract free-block insertion: near-index insertions are impossible, and remote insertions require a cofactor of subpower size relative to the new sextic. It does not rule out the hypothetical mechanism of ever-varying new prime factors; even proving no such insertions occur would not force sign variation because unrelated orbit members need not be linked by inclusions. No new Magma run or numerical estimate of C. The mass asymptotic is ineffective, the new gcd bound uses standard height comparison and elementary group congruences. Independent mathematical review pending. Main, canonical paper and PR83 unchanged.
