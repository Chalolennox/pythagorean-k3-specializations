# Exact point annihilator, two-generator norm barrier, and eligible counterexamples to automatic principality

AI-derived, independent review pending. Continues b12abef and 6babb92. The requested second short principal relation cannot be obtained from point annihilation alone: the actual annihilator is nonprincipal on the retained asymptotic population, and two independent annihilating endomorphisms cannot generate a complementary relation below the discriminant threshold. New executed scan through 60000 and two exact eligible counterexamples, including actual maximal endomorphism orders and computed ideal-class orders. No full generic tail estimate, regular-part convergence, or exact-neutral infinitude/finitude. Main and PR83 unchanged. No numerical Hecke-zero computation.

## 1. Exact annihilator in the Frobenius and actual endomorphism orders

At ordinary good p write O0=Z[pi], O=End_Fp(J_p), b=[O:O0], D=disc O, N=#J(F_p), d=ord(P). Since pi(P)=P, for x,y in Z, (x+y*pi)(P)=[x+y]P. Hence exactly
 A0=Ann_O0(P)=(d,pi-1).
The Z-basis (d,pi-1) shows index (ideal norm) d and primitiveness, even in a nonmaximal Frobenius order. The annihilator of every polynomial f(pi) is governed by the same condition d|f(1); there is no independent annihilator relation from another polynomial in pi.

For A=Ann_O(P), evaluation gives O/A isomorphic as additive group to O P. Since O0 P=<P>, the map O/O0 -> O P/<P> is surjective. Thus
 [O:A]=d*c, c|b.
The quotient O P/<P> is killed by d, so c=1 if gcd(b,d)=1. This proves the exact norm without assuming A invertible. If gcd(d,b)=1, A=(d,pi-1)O, since both contain dO and O/dO=O0/dO0 under that condition. If additionally gcd(d,[O_K:O])=1 then A is invertible. Do not infer invertibility solely from gcd(d,b)=1.

## 2. Nonprincipality theorem on the retained negative population

Use the previous GRH reductions: p~X, I=N/d=s*r with s<R, rough factors >X^(1/4)/(log X)^delta, |D|>=X/(log X)^zeta, and b<=(log X)^a for any chosen fixed 0<a<1/2, after summable negative errors (Cojocaru-Fitzpatrick bound in b12abef). Then d<<X^(3/4)(log X)^delta, and b*d=o(|D|). Also d>>sqrt(log X) unconditionally by canonical height: p divides the denominator of x([d]P), with logarithmic denominator O(d^2); thus d>b for sufficiently large X.

Suppose A=(alpha) principal. If alpha nonreal then N(alpha)>=|D|/4 by the integral basis norm identity, contradicting N(A)<=b*d=o(|D|). If alpha real, alpha is an integer, and A intersect Z=d Z forces |alpha|=d (since (alpha) intersect Z=alpha Z in O). Thus N(A)=d^2>b*d, again a contradiction. Therefore A is nonprincipal throughout the retained population, whether or not invertible. This is a conditional (on previous GRH disc/index removal) property of the residual, not a contradiction to the existence of residual primes. In the Frobenius order the argument is simpler: A0 primitive and d<|disc O0|/4, so it is nonprincipal. The mistake would be assuming that a gcd of principal ideals in a quadratic order is principal. Here A=(d,pi-1) when gcd(b,d)=1 is precisely such a gcd.

## 3. Exact complementary relation and the irreducibility of primitive Frobenius element

In O0 put h=pi-1; h^2=(a_p-2)h-N. Since d|N, set I=N/d. The product of lattices (d,h)*(I,h) has generators N,d*h,I*h,h^2. Thus exactly as Z-lattices
 (d,h)*(I,h)=Z N + Z gcd(d,I,a_p-2) h.
When gcd(d,I,a_p-2)=1, this is (h), because (h) has basis (N,h) as a Z-module. In particular it holds when gcd(d,I)=1. If the factors are invertible it gives the class relation [(d,h)] [(I,h)]=1. This relation has norm budget N, and does not force either class to be trivial. When the gcd is not 1, do not assert this factorization in O0; instead the prime-to-conductor Hall factorization in b12abef is available for selected rough factors.

In actual O let g be the largest positive integer such that pi-1 belongs to g O. In an integral basis (1,omega) we have pi-1=x+b*omega for an integer x (up to choice of sign of omega), so g=gcd(x,b)<=b. The element beta=(pi-1)/g is primitive. Its norm is N/g^2<=N. For retained |D|>=X/(log X)^zeta, N<(|D|/4)^2 for sufficiently large X. If beta factored as alpha*gamma with both nonunits in O, neither could be a rational integer: an integer nonunit would divide the primitive element. Both nonreal factors have norm >=|D|/4, contradicting N(beta)<(|D|/4)^2. Thus beta is irreducible (it is a nonunit eventually since N/g²>>1). In the maximal order (or when the ideal factorization is coprime to the conductor), the ideal prime factorization of (beta) is a minimal zero-sum sequence of ideal classes, counting multiplicities: no proper nonempty subproduct can be principal, since it and its complement would factor beta into nonunits. This strengthens the prior small-norm obstruction for oriented factors of beta, not for arbitrary mixed signs. It does not bound the prime density; nonunique element factorization and nonprincipal ideal factors are normal.

## 4. A general two-generator norm barrier

For ANY integral ideal A in an imaginary quadratic order O, the embedded complex lattice has covolume N(A)*sqrt(|D|)/2. For independent alpha,gamma in A, the oriented area |Im(alpha*bar(gamma))| is a positive integer multiple of this covolume. Consequently
 N(alpha) N(gamma) >= N(A)^2 |D|/4.
More exactly N(alpha)N(gamma)-Re(alpha*bar(gamma))^2=N(A)^2 |D| k^2/4 for nonzero integer k (absolute determinant in a lattice basis). When A invertible, define B_alpha=(alpha) A^-1 and B_gamma=(gamma) A^-1, integral complementary ideals. Then [B_alpha]=[B_gamma]=[A]^-1 and
 N(B_alpha)N(B_gamma)>=|D|/4.
Thus a second independent annihilating endomorphism cannot give two complementary norms with product below the previous class-relation threshold. This is a geometric explanation of the obstruction, not a general prohibition on smaller signed relations after cancellation of common or conjugate prime factors. In particular the relation between B_alpha and B_gamma after canceling common factors may be trivial; a hypothetical smaller nontrivial primitive relation would still be excluded by the earlier norm lemma. If alpha,gamma are Q-proportional there is no independent relation. In O0, alpha=m*d+n*(pi-1), gamma=m'*d+n'*(pi-1), and k=m*n'-m'*n exactly. This is the sharp determinant constraint on the proposed second-relation strategy.

A rational 2-isogeny does not add a new odd-primary relation: for a degree-2 isogeny and its dual, composition is [2], invertible on odd-primary torsion, so compatible odd-primary annihilator information is transported unchanged. For a second rational point U at the same prime, its annihilator in O0 is (ord(U),pi-1). The common annihilator is exactly (lcm(d,ord(U)),pi-1) by the same evaluation formula. It can only enlarge the index, not supply a smaller generator. These statements do not exclude a future argument using the global origin of P or additional arithmetic distribution across p.

## 5. Actual executed scan and exact counterexamples with eligibility

Executed Python/NumPy exact quadratic-residue table scan for every prime 5<=p<60000 (integer arithmetic safe at this bound). 6035 ordinary reductions. For each computed N, a, d by EC multiplication and factoring N, fundamental discriminant D0 of Q(pi), bmax=sqrt((a²-4p)/D0). Filter 4d<|D0| and gcd(d,bmax)=1 retained 1281. Further filter I=2*l^k with l>=5, l>p^(1/4), l not dividing d(p-1), 4*l^k<|D0| and v2(N)=1 retained 25. Eligibility search on these retained primes found two hits, both k=1, and both with bmax=1. Thus O=O0=maximal order in each, without computing an endomorphism ring algorithm. For independent replay, used Python sets of quadratic residues (not NumPy) and exact order certificates, eligibility roots, HNF ideal multiplication. All passed.

p=33427: N=33558=2*3*7*17*47, a=-130, D=-116808= -4*(2*3*31*157) fundamental, d=987=3*7*47, I=34=2*17, l=17, ord_l(p)=16. P exact order certificate [987]P=O, [329]P=(13753,33363), [141]P=(1197,25203), [21]P=(8620,17167). Eligible t=10660, Q=(22768,1479), b_eligible=6902. Translated branch U=Q+T=(17797,1030); order U=5593; joint subgroup order=16779, index 2, since N squarefree. [N/2]U=O, [N/17]U=(9846,22272)!=O. Thus D_p=G/<P> has order 34, its 2-primary q-component vanishes but its 17-primary component does not. For any m divisible by 2 but not 17, finite w_m=2 and actual w=0. This is an actual negative discrepancy on translated branch, not synthetic matrix data.

p=56171: N=55898=2*19*1471, a=274, D=-149608=-4*(2*18701) fundamental, d=1471 prime, I=38=2*19, l=19, ord_l(p)=3. [1471]P=O, P!=O. Eligible t=12565, Q=U=(43607,16101), b_eligible=8210, original branch, order U=27949, joint order 27949, index 2. [N/2]U=O, [N/19]U=(32985,23403)!=O. Again w_m=2 for m even not divisible by 19, w=0.

Both examples have |D| comparable to p and b=1, unmarked large factors l>p^(1/4), and actual nonprincipal A=(d,pi-1), B=(I,pi-1), lambda=(l,pi-1) by norm threshold; A*B=(pi-1) verified HNF. These examples establish compatibility of the local structural conditions; not an asymptotic counterexample to any summability theorem, and no assertion that every asymptotic cutoff R(X), V(X), etc. is numerically satisfied at these small X.

Computed class numbers by enumerating primitive reduced positive definite binary quadratic forms of fundamental discriminants. Computed exact orders of the four ideals (n,pi-1) for n=2,l,d,I by iterated HNF multiplication and exact Gauss reduction of the norm form on each ideal lattice; principal iff minimal nonzero element norm equals ideal norm (true for integral ideals). Verified all smaller positive powers not principal and the stated power principal, with order dividing class number:
 p=33427, h=168, orders for n=2,17,987,34 respectively 2,42,42,42.
 p=56171, h=90, orders for n=2,19,1471,38 respectively 2,45,90,90.
 Thus even the true point annihilator ideal has quite nontrivial class order. These are exact finite counterexamples to automatic principality, not evidence that the negative tail is infinite.

## 6. Conclusion

The desired contradiction would follow if an additional independent principle forced the annihilator to be principal or produced a short primitive ideal-class relation. Neither follows from rationality, Frobenius annihilation, multiplication of P, a second finite-field point, or transport by the rational 2-isogeny. The two-generator barrier shows why merely taking another annihilating endomorphism cannot produce the required small complementary product. A genuinely global input about the fixed section P across varying reductions (or an analytic prime distribution estimate) is still necessary. No claim of finitude or infinitude or full exposure transfer.