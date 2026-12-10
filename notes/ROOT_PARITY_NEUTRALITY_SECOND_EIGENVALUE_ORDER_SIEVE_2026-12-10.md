# Second Frobenius eigenvalue: small-order semiprime elimination and discriminant restriction

AI-derived; independent review pending. Continues 3c196a7 and a20a120. New unconditional counts on the GRH-reduced prime/semiprime residual, using growing multiplicative order of the second Frobenius eigenvalue; a separate GRH Frobenius field discriminant restriction. No proof of general cyclic negative or positive tail, regular part convergence, or exact-neutral infinitude/finitude. Main and PR83 unchanged. No new arithmetic reduction-prime scan, no numerical Hecke zero computation. Actual local exact Python execution: 305 root-count checks, 30 CRT checks, 231 synthetic trace congruences and fixed-slack exponent tests, all PASS.

Notation: X<p<=2X, N=N_p=p+1-a_p, d=ord(P mod p), I=N/d. On the prior negative residual I=s r, 2|s, 2<=s<R=(loglog X)(logloglog X)^(1+eps), w_m<=s. The rough r is prime or semiprime with multiplicities, every prime factor l>V=X^(1/4)/(log X)^delta, r<=Y=X^(2/3)(loglog X)^kappa, kappa>1/3, using previous GRH reductions for ANY fixed delta>0. Sum Delta_-/N over eligible pairs, with bounded multiplicity. We omit finitely many bad primes. Let K=floor((log X)^eta), eta>0. For l|r, l!=p for large X, and put e_l(p)=ord_(F_l^*)(p mod l).

## 1. Discriminant: automatic splitting, not an independent condition

Exact identity Delta_p=a_p^2-4p=(a_p-2)^2-4N. If l|I and l does not divide p-1, then Delta_p=(p-1)^2 mod l is a nonzero square. Hence l splits in the Frobenius field Q(sqrt Delta_p); it cannot divide the discriminant or the index of the Frobenius order. In that case the mod-l eigenvalues are distinct 1,p mod l, and e_l(p) is the order of the second eigenvalue. This splitting condition is automatic, not a second independent density factor. Indeed in the full affine rank-one local model, among distinct-eigenvalue matrices diag(1,b) up to conjugation, b in F_l^* minus 1 is uniform: every such conjugacy class has size l(l+1) and the probability the Kummer vector u is in im(A-I) is 1/l for each. No further restriction on b from these conditions alone.

## 2. Roots of small multiplicative order

Let B_l(K)={b in F_l^*: ord b<=K}. Since the multiplicative group is cyclic,
 |B_l(K)|=sum_(k<=K,k|(l-1)) phi(k)<=K(K+1)/2.
For an integer trace t=a_p-1, l|N implies p=t mod l. For t!=1,-1 (t=0 harmless), any l>V with e_l(p)<=K divides some nonzero t^k-1, 1<=k<=K. Hasse bounds |t|<<sqrt X. For each k the logarithm of |t^k-1| is O(k log X), whereas log V>>log X; thus O(k) such distinct prime divisors. Summing k shows at most O(K^2) possible l for each t. In particular at most O(K^4) distinct unordered pairs l1,l2 for each t if both second eigenvalue orders <=K. The excluded t=+/-1 correspond to a_p=2,0, already negligible by fixed trace upper bounds (Zywina Theorem 1.2 under GRH). This is the reason for treating large r by trace-first counting rather than applying the short Hasse interval bound on all r.

## 3. Remove all small-order-marked semiprimes

Call a factor l marked in the new sense if l|d OR e_l(p)<=K. This contains the previous marks l|d or l|p-1. Choose fixed delta,eta>0 with 2delta+4eta<1 (e.g. both 1/10); set A>4eta fixed (e.g. A=2), W=sqrt(X)(log X)^A.

Repeated r=l^2, l marked: l|d implies l^3|N; otherwise l^2|N and p mod l in B_l(K), at most O(K^2) residue classes. For l~L0, V<L0<=sqrt Y up to constants, count O(X/l^3) possible group orders in the first case (if any) or O(X/l^2) in second. Each order confines p to Hasse interval length O(sqrt X). Short interval Brun–Titchmarsh, modulo 1 or modulo l respectively (l<=X^(1/3+o(1))), bounds prime count by O(sqrt X/log X) or O(K^2 sqrt X/(l log X)). Count levels O(L0/log X). This gives O(K^2 X^(3/2)/(L0^2 log^2 X)), and geometric sum over bands yields weighted discrepancy O(R K^2/(log X)^(2-2delta)), summable because 2delta+2eta<1. No GRH for this count itself.

Distinct r=l1*l2 and both marked: assign each a mark. Both l_i|d gives r^2|N, counted exactly as 3c196a7. One l1|d and e_l2(p)<=K gives l1^2*l2|N and p in O(K^2) residue classes mod l2. As l2<=Y/V=X^(5/12+o(1)), short interval BT applies uniformly. Count O(K^2 X^(3/2)/(L1 L2 log^3 X)) per pair of factor bands. Geometric sum yields negative mass O(R K^2/(log X)^(3-2delta)), summable.

Both e_l_i(p)<=K: if r<=W, there are O(K^4) possible classes mod r by CRT. For fixed l1,l2, there are O(X/r) possible N (since r<=Y=o(X)), and for each, O(K^4(sqrt X/r+1)) integers p in the Hasse interval; no BT required. Counting prime levels in dyadic bands contributes O(L1 L2/log^2 X), so count per pair of bands O(K^4 X/(log X)^2*(sqrt X/(L1 L2)+1)). Because l_i>V and r<=W, each l_i<=W/V=X^(1/4)(log X)^(A+delta); at most O((1+loglog X)^2) band pairs and sqrt X/r<=(log X)^(2delta). Thus weighted discrepancy O(R K^4 (1+loglog X)^2/(log X)^(2-2delta)), summable when 2delta+4eta<1.

If r>W, switch order of counting: for each t=a_p-1 not +/-1 there are O(K^4) candidate pairs by section2. The congruence p=t mod r is forced. If gcd(t,r)>1 there are no such rational primes p>r (alternatively the low-order condition already enforces coprimality). Ordinary Brun–Titchmarsh over p~X gives O(X/(r log X)) primes for each trace/pair, since r<=Y=X^(2/3+o(1)). With O(sqrt X) possible traces and r>W, count O(K^4 X^(3/2)/(W log X)) and weighted mass O(R K^4/(log X)^(1+A)), summable for A>4eta. Fixed traces 0,2 have weighted mass power-saving by GRH as above.

It follows that, after discarding absolutely summable errors, every repeated rough index s*l^2 has l not dividing d AND e_l(p)>K. Every distinct semiprime index s*l1*l2 has at least one factor l with l not dividing d AND e_l(p)>K. For example K=(log X)^(1/10), delta=1/10 are valid. This expands the previous marked-semiprime result, including e=2 and growing small orders in the semisimple population, but it does not remove semiprimes with a high-order unmarked factor.

## 4. Large single-prime residual with small second-eigenvalue order

The same trace-first count with a single l>sqrt X (log X)^A and e_l(p)<=K gives O(K^2 sqrt X) candidate trace/level pairs (exclude t=+/-1), and BT gives at most O(X/(l log X)) primes per pair. Thus negative mass O(R K^2/(log X)^(1+A)), summable for A>2eta. This controls the low-order single-prime population above a logarithmically raised square-root boundary, including l not dividing p-1 or d. It does not control single-prime low-order levels below that boundary in general. Earlier estimates already handle e=1 near the square-root boundary and l|d. No claim that the full single-prime interval has been controlled.

## 5. Uniform small Frobenius field discriminants are summable under GRH

Literature actually inspected: David Zywina, Bounds for the Lang-Trotter conjectures, https://davidzywina.github.io/papers/LTMurty.pdf, p.2 (page image), Theorems 1.2 and 1.3(i). For fixed non-CM J and varying imaginary quadratic field k with class number h_k, the GRH bound is uniform in k:
 # {p<=2X: Q(pi_p)=k} <<_J X^(4/5)/(h_k^(3/5)(log X)^(3/5)) + sqrt X log^3 X.
Under GRH for quadratic Dirichlet L-functions, h_k >> sqrt(|D_k|)/log(2|D_k|) by the class number formula and standard lower bound at 1 (the weaker logarithm suffices; Zywina uses this in proof of Corollary 1.4). Sum over negative fundamental discriminants |D_k|<=H<=X, using sum_(n<=H) n^-3/10 << H^(7/10), to get
 # {p~X: |disc Q(pi_p)|<=H} << X^(4/5) H^(7/10) + sqrt X H log^3 X.
Hence H=X^(2/7-zeta) for fixed 0<zeta<2/7 gives power saving, and negative mass is summable after multiplication by R/X. In particular on the residual we can require |disc Q(pi_p)|>X^(2/7-zeta), independently of the second-eigenvalue order. Equivalently if Delta_p=D_k f_p^2, then f_p<<X^(5/14+zeta/2). This is an application of a published uniform theorem, not a new Lang-Trotter estimate. It gives no restriction tying the high-order generic l to a small D_k, so does not complete the generic tail.

## 6. Verification and limitation

Executed local Python script tests: 305 exact small-order root counts for 13 odd prime moduli, 30 CRT root-count products, 231 synthetic Hasse-compatible trace and level congruences, all PASS; fixed-slack inequalities at delta=eta=1/10,A=2 also PASS. Synthetic trace pairs are NOT claimed to be actual reductions of J. No actual reduction-prime scan or numerical L-function work. GRH already used for reduction and for fixed traces / Frobenius field bound; elementary counts use only Hasse, elementary factorization, CRT and BT. Full cyclic tail requires additional control of the high-order generic factors; fixed-level Haar conditional distribution shows why the automatic splitting condition or the second eigenvalue alone cannot force a contradiction. Positive tail and exact-neutral infinitude remain open.