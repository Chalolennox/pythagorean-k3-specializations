# Primary-aligned short relation lattice and controlled large-target masks (2026-12-07)

AI-authored proof given, independent mathematical review pending. Continues TORUS_PRIMARY_AWARE_TARGET_ORDER_TAIL and TORUS_EXCEPTIONAL_MASK_AND_RARE_ORDER_TAIL. Uses archived 599 local lift and rank-two height bound for P and the fixed sextic targets. No new CAS run, prime scan or root-number conclusion. All primes p>=5 other than 23 unless specified.

## 1. Exact depth-two lattice

At an accessible target A reducing to [u]P at p, write r=ord(P mod p), and Lambda_(r,u)={(a,b) in Z²:a+bu=0 mod r}. Its index is r. For a simultaneous exceptional square hit, [r]P=O mod p² and A=[u]P mod p². Hence every vector in Lambda gives [a]P+[b]A=O mod p². Conversely, testing depth-two reduction for a Z-basis suffices since (r,0),(-u,1) are in the lattice. In particular a basis can be chosen by ordinary two-dimensional lattice reduction. The factor p² in the denominator condition doubles the local log cost; it does not on its own supply a new height exponent. No generic saving asserted.

## 2. Alignment with the actual primary flip

Let ell=599, alpha in Z_ell the certified index of the 599-adic target A_* in the n=9 mod306 disk. Let q=ell^h, h>=1. The previous profinite translation delta_h has ell-component q and all other primary components zero. Its certified flip set S_h (measure c/q with c>0 fixed) and its translate both have n=alpha mod q. Other deterministic masks of order r with v_ell(r)<=h are unchanged. If a mask with ell^(h+1)|r can interfere at an argument in S_h or S_h+delta_h, its negative baseline class u mod r must have u=alpha mod q. Thus the entire relation lattice Lambda_(r,u) is contained in Gamma_q={(a,b):a+b alpha=0 mod q}, a fixed integer lattice of determinant q. Define lambda(q) as its shortest nonzero Euclidean length.

There is an elementary height lower bound lambda(q)^2 >> log q. Indeed, A_* is an algebraic sextic target at a degree-one place over 599. Choose indices n_i=9 mod306 converging to alpha in Z_599 and n_i P -> A_* in J(Q_599). Since [306]P has formal depth one, the formal logarithm satisfies log_J([306]A_*)=alpha log_J([306]P). For a vector (a,b) in Gamma_q, the point [306]([a]P+[b]A_*) therefore has formal depth at least h+1 (unless zero). It is nonzero for every nonzero vector by the previously established independence of P,A_*. The norm of its denominator ideal has logarithm >=(h+1) log599, using the degree-one place; canonical height comparison for fixed P,A_* bounds the same logarithm by O(a²+b²) uniformly. This proves the claimed bound. It does not require an effective p-adic transcendence estimate.

## 3. Counting aligned short relations

For real Z>=1 let M_q(Z)=# nonzero vectors in Gamma_q of squared length <=Z. If Z<lambda(q)^2 this is zero. Otherwise the standard planar lattice estimate is
 M_q(Z) << sqrt(Z)/lambda(q) + Z/q.
For a direct proof choose a shortest lattice vector, primitive in the lattice, complete to a basis, and project onto its perpendicular line: row spacing q/lambda(q), along-row spacing lambda(q). The product of the two row-count bounds gives O(1+sqrt(Z)/lambda(q)+sqrt(Z)*lambda(q)/q+Z/q), which simplifies as claimed when sqrt(Z)>=lambda(q). In particular M_q(Z)<<Z^0.5/(log q)^0.5 + Z/q, also valid for the empty case.

For every accessible aligned prime-hit pair with a nonzero relation of squared length <=Z, p divides the denominator ideal norm of [a]P+[b]A for one vector counted by M_q(Z). At an exceptional square hit the prime divides the denominator to depth at least two. All these points are nonzero by independence, and their log denominator norms are O(Z), uniformly over the fixed finite collection of target fields and conjugates. Sum over vectors and targets to obtain a log p mass bound
 sum_(such prime-hit pairs) log p << Z M_q(Z)
 << Z^(3/2)/sqrt(log q) + Z²/q.
At most twelve hits per prime allow us to pass from prime mass to pair mass with a fixed factor. This bound has no upper ceiling on the magnitude of p and applies regardless of target order m.

## 4. Unconditional compensation bound on the flip set

For a dyadic D=2^k>=1, restrict r to qD<=r<2qD and ell^(h+1)|r. Here r/q is not necessarily the prime-to-ell cofactor d; it includes all remaining ell powers. Hasse gives log p >> log(2qD). Let sigma²_(r,u) denote the squared shortest length in Lambda_(r,u). Among negative baseline classes aligned with alpha mod q and with sigma²<=Z, the total Haar mass of their negative classes (or of their translates) multiplied by q is bounded by
  O((Z^(3/2)/sqrt(log q)+Z²/q)/(D log(2qD))).
For each class the Haar mass is 1/r, and union bounds over prime-hit pairs are valid even if the grouped mask has cancellations.

Choose L(D)=max(1,log(2D)) and
 Z_q(D)=min(D^(2/3)*(log q)^(1/3), sqrt(qD))/L(D).
If Z_q(D)<1 there are no nonzero relation vectors under the threshold. Otherwise the displayed mass bound is O(1/[L(D)^(3/2) log(2qD)] + 1/[L(D)^2 log(2qD)]). Summing all dyadic D gives O(1/log q), since the sums of the inverse 3/2 and 2 powers of L(2^k) converge. Hence the total Haar measure of S_h indices where ANY mask in this depth-dependent aligned short-relation sector can change is O(1/(q log q)). A factor two accounts for both translation endpoints. The same conclusion with o(1/q) follows on replacing L(D) by max(1,log(2D)^eta), for any eta>0, using dominated convergence and log(2qD)>=log(2D).

This sector therefore cannot supply permanent compensation for the 599 flip in the Haar model, even if it contains infinitely many exceptional primes. It includes cases of large target order m comparable to r whenever the relation lattice has sufficiently short vectors. No summability or existence of the full deterministic product is required for this union estimate, and no fixed global sector (independent of h) or actual-index transfer is inferred from the depth-dependent statement. It can be unioned with the already controlled masks and rare corrections. The uncontrolled masks must evade the short-relation threshold or the previous sector criteria if they are to supply compensation on the flip set.

## 5. Scope and remaining generic regime

For well-rounded generic lattices sigma² is comparable to r, while the threshold above is much smaller; hence the generic large-target regime is not closed. There is no proof here of global exceptional finiteness, G/G1/G2, or of a bound for the full product on integer indices. Large-prime large-order rare corrections also remain unresolved. No new numerical claims; all estimates are from canonical height, formal group and elementary planar geometry. Main and PR83 unchanged.
