# Orbit pencil insertion gap and dominant new-prime constraint (2026-12-06)

AI-authored deduction, independent mathematical review pending. Follows ROOT_PARITY_RING_FREE_JORDAN_BLOCK_2026-12-06.md. The earlier ray construction preserves many invariants but not the actual pencil/orbit. Here we impose the pencil and both elliptic branches. No claim of priority, no existence of a parity-changing insertion, and no solution of Problem H. Uses the standard Siegel division trick with Roth and its p-adic extension (Ridout), not an unverified effective bound for p-adic elliptic logarithms. Reference for p-adic Thue-Siegel-Roth in the binary-form setting: Bugeaud, Evertse, Gyory, S-parts of values of univariate polynomials, binary forms and decomposable forms at integral points, Acta Arith. 184 (2018), 151-185, https://arxiv.org/abs/1708.08290. The argument below is supplied explicitly; no quantitative effectivity claimed.

## 1. Full good-prime mass asymptotic along both branches

Write Q_n=nP+jT, j=0,1, t_n=1-x(Q_n)=u_n/v_n in primitive integers with v_n>0, H_n=max(|u_n|,v_n), beta_n=v_n*theta-u_n, Phi(u,v)=u^6-30*u^4*v^2-24*u^2*v^4-v^6. Let F_n=Phi(u_n,v_n), N_n=|F_n| with all powers of 2,3,23 removed. The degree-one unique ideal support theorem applies outside S={2,3,23}. With standard Neron-Tate normalization, h_n=log H_n=2*n^2*hat h(P)+O(1) on both branches, uniformly since T is torsion and t=1-x is a fixed projective transformation.

We show for every fixed place w of Q, including infinity, that the normalized local loss
    ell_w(n)=-log( |Phi(u_n,v_n)|_w / max(|u_n|_w,|v_n|_w)^6 )
is o(n^2). The finite-place denominator in this expression is one by primitivity. Each ell_w is bounded below independently of n. This follows from homogeneity and the triangle inequality (at finite places from integrality). It remains to bound above.

Fix an arbitrary integer m>=1. Write n=mk+r with 0<=r<m and Q_n=[m](kP)+rP+jT. The morphism f_r:J->P^1 defined by t([m]R+rP+jT) has finite fibers. For each root theta_i of D, its fiber is a finite set of algebraic points A. The multiplication map is etale in characteristic zero; the map t has degree two, so each such point has multiplicity at most two independently of m. In fact the fibers are simple here: ramification of t is at infinity or t=1,+i,-i, none roots of D. All theta_i are irrational. On the compact set J(Q_w), the local loss of the homogeneous form composed with f_r is bounded above away from small neighborhoods of these finitely many points. Only points A in J(Q_w) can be arbitrarily approximated there (the rational local curve is compact and closed). In a local parameter at such A, the loss is at most twice minus log of the distance to A plus a constant depending on m,w,r; this follows by factoring a nonzero local analytic function into a power of the parameter times a unit. Use of a projective coordinate chart avoids poles, since D is homogeneous and its infinity value is nonzero.

The x-map J->P^1 is locally Lipschitz in chordal distances, also at poles and branch points. Thus minus log of the parameter distance to A is bounded above by minus log of the chordal distance from x(kP) to x(A), plus a fixed constant. If x(A) is rational (including infinity), distinct rational points have the elementary height lower bound on distance at a fixed place. If x(A) is irrational algebraic, ordinary Roth at infinity or p-adic Roth at a finite w gives for every fixed epsilon>0
    -log dist_w(x(kP),x(A)) <= (2+epsilon) h(x(kP))+O_{A,w,epsilon}(1).
The p-adic projective version follows from the usual theorem by choosing a finite affine chart; rational approximants in that chart near the target have distance comparable to affine distance. Exact equality cannot occur: then kP=+A or -A, so A is rational, and f_r(A) would be rational, contradicting D's irrational roots. The finitely many cases k=0 may be omitted. For fixed m there are finitely many r and A and both j; all constants may be absorbed in O_{m,w,epsilon}(1). Hence
    ell_w(n) <= 2*(2+epsilon)*(2*k^2*hat h(P)+O(1))+O_{m,w,epsilon}(1).
Divide by n^2, take limsup, then let the freely chosen fixed m tend to infinity. This proves ell_w(n)=o(n^2), with no need for uniform estimates in m. In particular log |F_n|=6*h_n-o(n^2) and sum_{p in S} v_p(F_n)*log p=o(n^2), so
    log N_n = (6+o(1))*h_n = (12*hat h(P)+o(1))*n^2.
The result holds on both entire branches, not just a real arc or a density-one subset. More generally any fixed additional finite prime set contributes o(n^2) with multiplicities. This is a mass assertion, NOT an assertion on radical mass or odd-valuation mass; square powers at varying primes can account for arbitrary mass. No effective threshold or stronger O(log n) estimate is claimed.

## 2. Exact determinant obstruction to inclusion of pencil ideals

Let n,m positive (possibly different branches). Use distinct rational t values. They are distinct for distinct positive orbit members: equality of x would identify their points up to sign, and infinite order of P and order two of T exclude distinct positive indices or branches. Suppose the good part of (beta_n) divides the good part of (beta_m). This is necessary for any insertion beta_m=beta_n*pi with pi integral as in the earlier ray theorem; it is stronger than inclusion of the sets of rational support primes.

For every good q|beta_n above p, residue degree one and unramifiedness hold, and p cannot divide v_n by primitivity. Also p cannot divide v_m because q divides beta_m. For e=v_q(beta_n), the relation
    v_m*beta_n-v_n*beta_m = v_n*u_m-v_m*u_n
implies q^e divides the rational integer on the right. Since q is unramified of degree one, p^e divides that integer. Unique degree-one support gives
    N_n | (v_n*u_m-v_m*u_n).
The determinant is nonzero by distinctness, and its absolute value is at most 2*H_n*H_m. Hence the exact inequality H_m>=N_n/(2*H_n), which also holds for any arbitrary different primitive rational pencil value t_m with the same ideal divisibility, without elliptic height input for m.

For orbit values section 1 implies
    h_m >= (5-o(1))*h_n,
    m >= (sqrt(5)-o(1))*n
along every sequence of such inclusions with n->infinity. Constants are uniform across the two branches. Thus for every fixed epsilon>0, sufficiently large n have no such distinct inclusion to an index m<(sqrt(5)-epsilon)*n. In particular all sufficiently large-index members from an interval [N,cN] with 1<c<sqrt(5), on either/both branches, form an antichain for divisibility of their good principal ideals. This does not apply to mere support containment, nor to changing old valuations downward, nor to a relation only between squareclasses. Any chain of exact prime insertions with unbounded starting indices must have eventually at least any fixed index growth factor c<sqrt(5).

## 3. One new prime must dominate the new mass

For a single-block insertion on the orbit as in the earlier theorem, the new good principal ideal is precisely the old one times a new degree-one good prime q of valuation one, split in M. Write p=N(q). Thus N_m=p*N_n exactly. With section 2 and the two asymptotics in section 1, uniformly along any sequence of such insertions with n->infinity,
    log N_m >= (5-o(1))*log N_n,
    log p >= (4-o(1))*log N_n,
    log p / log N_m >= 4/5-o(1).
Equivalently p>=N_n^(4-o(1)) and p>=N_m^(4/5-o(1)). If there are k new good primes of valuation one and no old valuation changes, their product obeys the same bound and the largest new one carries at least (4/5-o(1))/k of log N_m. These are necessary constraints only; they do not establish such insertions occur. In particular, a new eligible prime of this size is consistent with all known constraints and does not prove SEM (which asks for small eligible mass).

## 4. Fixed multiplier rigidity of the rational pencil

Let V=Q+Q*theta inside K. For any fixed pi in K* not in Q*, dim_Q(V intersect pi^(-1)V)<=1. Otherwise pi V=V and hence pi=a+b theta from pi*1 in V, while pi*theta=a theta+b theta^2 in V forces b=0 by the degree-six minimal polynomial. Contradiction. Thus a fixed nonrational multiplier pi can map at most one projective pencil member to another projective pencil member. The primitive normalization makes each input and output unique if it exists; multiplication by the actual element need not preserve normalization. A generator of a degree-one prime ideal of norm p is nonrational, since a rational integral prime element would have norm a sixth power. This rules out a fixed nonrational multiplier acting as a pencil transformation for an infinite collection of orbit members. It does not bound the number of generators of the same ideal differing by units, or exclude multipliers varying with the index.

## 5. Limits and follow-up

The ray deformation can be performed in arbitrary principal ideals, but an actual exact orbit insertion would now have to be a large-index jump producing a dominant new split prime factor. The height theorem also shows that fixed exceptional or other finite prime sets cannot carry a positive fraction of the logarithmic sextic mass even with multiplicity. These conclusions do not force a change of parity, exclude eventual W=-1, control the number of prime factors, or prove that such insertions exist. The remaining target is a genuinely orbit-specific mechanism for the large-prime cofactor, not more free abstract Jordan blocks. No new numerical run or Magma certificate needed; all proof statements above are mathematical deductions subject to independent review. No changes to main, canonical paper or PR83.
