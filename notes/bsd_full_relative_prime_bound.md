# Full relative explicit-formula cutoff: hypotenuse cancellation and centered zero criterion

2026-12-20. Continues bsd_fixed_opposition_progression_margin.md. On S={n=2 mod 4, d_n>0} the transfer is identically -1. This is a rigorous lower bound for the FULL finite smoothed prime sum, not an upper bound for the rank or a proof of the outstanding mean. The classical explicit formula (Watkins et al., section 7, https://magma.maths.usyd.edu.au/~watkins/papers/RANK7.pdf) supplies the new equivalent centered noncentral-zero target under GRH; the claimed Dec 19 rank equality is only needed for transfer to arbitrary algebraic rank jumps.

## 1. Full prime-power difference

L=log X. For an elliptic curve C take local coefficients A_C(p^j)=alpha_p^j+beta_p^j, with alpha,beta the good Frobenius eigenvalues; at multiplicative reduction take alpha=a_p in {+1,-1}, beta=0; at additive reduction both zero. Put

    P_X(n)=-2/L^2 sum_{p^j<X} (L-j log p) (A_E(p^j)-A_V(p^j)) log p/p^j.

This differs from the previous T_X by all omitted charts (including the identity point mod p), prime powers, and p=2,3. We bound the mean on S using only modular/p-adic states. For p>=5 with t finite and t^2+1!=0 modulo p, E good, d a defined unit, compute both traces directly and use the recurrence A_0=2, A_1=a_p, A_j=a_p A_{j-1}-p A_{j-2}. At the original nodal primes all encountered d units are squares at X=1000, verified directly (the universal exceptional prime is larger); local factors coincide. At t=infinity the reciprocal chart gives A=-1,B=0 and x_*=144; if d is a unit we count both traces exactly. At t=+/-1 mod p or d=0 mod p with E good, the twist can be good with trace +/-a_p or additive with all A_j zero. Take the minimum over these consistent local possibilities, not independent choices for different j.

At 2 on this even progression the original reciprocal chart has conductor exponent 6 (canonical table in full_circle_nodal_transfer.md). The dyadic twist class is -1 or -5; reflection preserves this conductor exponent and the twist by 5 is unramified. Both curves are additive, hence no prime-power difference. At 3 the original has good reduction at t=0 or infinity; a_3=0 by the odd cubic and p=3 mod4. Unramified twists leave all coefficients unchanged; a ramified twist has additive reduction. For X=1000 the local first-curve sum in the latter case is nonnegative, verified by integer log intervals; thus the p=3 lower bound is zero. These are lower bounds, not a claim that all actual omitted contributions are zero.

## 2. Hypotenuse squareclass and formal-depth suppression

The original nP branch has z=1-t a square. Since v^2=z(1+t^2), the rational hypotenuse 1+t^2 is a square. At a finite hypotenuse residue t0^2=-1 mod p, z is a unit and k=v_p(1+t^2)=2v_p(v) is positive even. Write 1+t^2=p^k u with u a square unit. The identity d=x_*^3+4A(144-8B/A) and B/A congruent t0 give

    p^k d congruent 64(18-t0)/u mod p.

If 18-t0 is nonzero (all encountered states below 1000; global exceptional p can only divide 325), v_p(d)=-k is even, and its squareclass is determined exactly by (18-t0/p). In the square case all local Euler-factor differences vanish even if the hypotenuse depth is exceptional.

If the character is negative the twist is unramified. Both curves are additive when k=2 mod 4 and both good when k=0 mod 4, by the minimal model scaling in full_circle_nodal_transfer.md. In particular the latter is the only contributing state. At a hypotenuse reduction the base point is a nonzero point of order two, since v=0 mod p, so the unique index is r/2 mod r for r=ord(P mod p). Write n=(r/2)m with m odd. Let T' be the unique p-adic two-torsion lift and Q0=[r/2]P. Then Q0-T' is in the formal group and has exact depth h=v_p(v(Q0)); the equality follows because v is a uniformizer on this smooth residue disc. The formal logarithm for p>=5 gives v_p(v(nP))=h+v_p(m) since m odd. For h=1, k divisible by four iff v_p(m) odd. On the chosen progression and the hypotenuse hit class, the p-adic geometric probabilities yield exact frequency 1/(p+1); this remains true after conditioning on d_n>0 by real equidistribution separately on each finite p-power congruence class (tails vanish geometrically).

Below 1000 the progression has 24 hypotenuse primes. The script checks the unique r/2 hit and r=4 mod 8, computes [r/2]P mod p^2 by Jacobian scalar multiplication on the short base model, and verifies h=1 for every nonsquare-character prime. p=29 has exceptional depth >=2 but character +1, hence exact cancellation regardless of depth. Crucially p=5, which accounts for the entire progression's hypotenuse class, has t0=2 and (18-2/5)=+1, so its large crude worst-case contribution is exactly zero. The eight nonsquare primes are 109,149,197,293,461,521,613,757. Bound their possible local score using all integer good traces |a|<=2sqrt(p) and additive zero, taking the range and multiplying by 1/(p+1). This deliberately pessimistic bound is valid.

An all-cutoff structural consequence for the regular depth-one hypotenuse population (and all square-character cases): its absolute natural mean sum is O(1/log X). Indeed each term with p^j<X has absolute weight <= 2 log(p)/log(X) times 4p^(-j/2), and the conditional good density is <=1/(p+1). Sum over j>=1 and p; sum log(p)/(p+1)(sqrt(p)-1) converges. This is an iterated finite-cutoff mean bound, not a diagonal/unrestricted prime-density interchange. Nonsquare-character hypotenuse primes with higher initial formal depth remain outside this general statement.

## 3. Certified finite bound at X=1000

Executed code/verify/pr93_bsd_full_relative_prime_bound.js. Full 166 good-base modular cycles with a separate lifted hypotenuse certificate; exact twist point counts, recurrence for every included prime power, and outward-rounded scaled integer log intervals (scale 10^15, 24-term atanh series as before). Every lower score is a pointwise lower bound in its modular/p-adic class, so real equidistribution applies to that bound. No density approximation of the full rank difference is invoked.

| Chart | certified lower contribution |
|---|---:|
| known good E and unit d (includes reciprocal chart) | -.054603018697978 |
| hypotenuse | -.000186971543213 |
| t=+/-1 mod p | -.014137213394469 |
| d=0 mod p | -.065390915003547 |
| nodal | 0 |
| p=2,3 | 0 |
| total | -.134318118639207 |

Thus liminf mean_S P_1000 >= -.134318118639207 > -.1344, including ALL primes and powers p^j<1000. The weaker bound obtained by ignoring the hypotenuse squareclass and depth was approximately -.897856; hypotenuse alone would cost -.763725. The new local proof dramatically reduces this cost. The previous retained first-prime observable had mean +.05436; there is no assertion the full prime sum has positive mean, and no assumption that the worst-case states occur simultaneously.

## 4. Exact remaining centered zero quantity

Use the triangular test F(x)=(1-|x|)_+, F_L(x)=F(x/L)/L; its Fourier transform is h_L(gamma)=(sin(L gamma/2)/(L gamma/2))^2. Assume GRH for the elliptic L-functions to write all nontrivial zeros as 1+i gamma with real gamma. Let Z_C^*(L)=sum_{gamma!=0} h_L(gamma) over noncentral zeros with multiplicities. The two completed L-functions have identical gamma factors, so the archimedean terms cancel in the classical explicit formula:

    Delta_n + Z_E^*(L)-Z_V^*(L)
      = log(N_E/N_V)/L + P_X(n),

where N_E,N_V have their actual conductors. Define the centered noncentral excess

    B_X(n)= Z_E^*(L)-Z_V^*(L)+log(N_V/N_E)/L.

Then P_X(n)=Delta_n+B_X(n) exactly. If original analytic rank is one eventually on S, Delta_n<=-1 there, hence

    liminf mean_S B_1000 >= 1-.134318118639207 > .8656.

Thus liminf mean_S B_1000 < .8656 suffices for infinitely many original analytic rank jumps; conversion to algebraic rank jumps uses rank equality. This avoids taking X->infinity or invoking a uniform limit of T_X. It does NOT prove the sufficient noncentral-zero bound. Positive h_L bounds each curve's analytic rank individually, but gives no sign for their centered difference, and their varying conductor ratio must not be dropped. Literature on full-family one-level density or generic rank (Nagao) does not automatically apply to the thin fixed orbit. The exact new obstruction is a signed relative low-zero excess after conductor centering, not bad-prime parity or even prime-power truncation. No changes to main or PR83; independent review pending.
