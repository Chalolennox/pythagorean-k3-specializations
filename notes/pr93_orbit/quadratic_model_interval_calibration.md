# Quadratic fitted correction: exact opposite-interval calibration

PR93, AI-assisted with ChatGPT (GPT-6.2). **Proof given, independent human review pending** for the model calculation; not an identification of the full arithmetic correction. This is the polynomial threshold hierarchy from [nine_flow.md](nine_flow.md) and [boundary_reciprocity.md](boundary_reciprocity.md), distinct from [prime-size truncation](first_nonlinear_interval_margin.md) and the additive dyadic coordinate digits.

## Formulas and conventions

On odd n, put G=-sgn(F), W=GC, L=(-1)^[3|n]. The linear factor L is exact and periodic. The earlier minimal quadratic fitted model is
    r=(x(nP)-1)/(x(nP)+1),
    Q=sgn(9r²-1),
    C_hat=(-1)^n Q=-Q   (on odd n),
    W_hat=G C_hat.
The actual correction C is not known to equal C_hat. The model already approximates the whole C, so if L is extracted as the first layer, the next modeled residual is H_hat=L C_hat, not C_hat itself. Then L H_hat=C_hat. This prevents double-counting L. The exact reversed Jacobi formula for C_hat and the realization W_hat=W(B^(-FUV)) are in boundary_reciprocity.md. B is the conductor-121 curve there. It is a genuine auxiliary elliptic model, distinct from E.

## Canonical interval calculation

Use the phase z={n omega}, negative G arc I_-=(-ell/2,ell/2) mod1, with ell=0.2038673129... . As in opposite_interval_cutoff.md take I_+=I_-+8omega. Let delta=8omega-2=0.3654389882..., b=q(2)=1/2-omega, a=q(1/2). The threshold formula gives C_hat=+1 exactly on (b,a) union (1-a,1-b), and -1 elsewhere. On I_- its sign is -1. From the angular bounds in verify_odd_negative_returns.py, sharp_angle() in verify_vertical_observer.py and check_arcs() in verify_period_six_match.py, we have strict order
    ell/2 < b < delta-ell/2 < a < delta+ell/2 < 1/2.
In particular the positive G interval crosses exactly one quadratic threshold.

Define rho=(delta+ell/2-a)/ell=1/2+(delta-a)/ell=0.50076666547... . Then the conditional negative frequencies for the full fitted correction are exactly
    q_-(C_hat)=1, q_+(C_hat)=rho.
Their sum is 1+rho, strictly >1. The original two-sided test therefore applies to this model (the discrepancy above one is just as sufficient as a discrepancy below one), not to C itself. The literal <1 orientation holds for the sign-reversed control Q=-C_hat, with sum 1-rho. This simply interchanges the two resulting model signs.

On extracting L, using irrational rotation within every congruence class makes L independent of the real phase. Thus on any real interval I, if Pr(C_hat=-1|I)=q, then Pr(H_hat=-1|I)=(1+q)/3. In particular
    q_-(H_hat)=2/3, q_+(H_hat)=(1+rho)/3,
    q_-(H_hat)+q_+(H_hat)=1+rho/3.
The sign-reversed residual LQ=-H_hat has sum 1-rho/3, approximately 0.8330777782. This is the explicit quadratic-model version of the strict inequality. It is important which sign orientation and which controlled factor are used.

Rational verification: using the previously certified .09600436854 < 2a+8omega-3 < .09600436856 and the sharper omega bounds from sharp_angle(), plus the outward quadrature enclosure .2036915276... < ell < .2039661971... from verify_odd_negative_returns.py, gives .50076<rho<.50078; the strict order above and these bounds were checked with Fraction arithmetic. In particular 1.50076<qsum(C_hat)<1.50078 and the sign-reversed residual qsum is strictly less than .83308. Decimal approximations with more digits are illustrative.

## Global model sign and remaining arithmetic target

The positive region of W_hat is the disjoint union of I_- and the two C_hat-positive intervals. Its exact odd-branch density is
    d(W_hat=+1)=ell+2(a-b)=0.5257924403... .
It is not a numerical inference about W. Since both model signs are attained on open arcs, one can also use equal sufficiently small real intervals contained in opposite W_hat signs as the new reference. With K=C*C_hat, W=W_hat*K. The sufficient unresolved bound for each such pair J_+,J_- is
    liminf_N [Pr_N(K=-1|J_+)+Pr_N(K=-1|J_-)]<1
(or a common-prefix discrepancy above one), with the usual option to absorb a finite controlled factor whose two conditional frequencies agree. An alternative sufficient condition is upper density of K=-1 on the odd branch <min(d(W_hat=+1),d(W_hat=-1))=1-ell-2(a-b) (about .4742075597) to prove both signs infinitely often.

The fitted model is not itself a periodic correction or a finite product of local arithmetic signs. Indeed every finite local sign product B (or any density-limit of periodic products) has phase-independent frequency. If d_B is its negative density then disagreement with C_hat has density d_B*2(a-b)+(1-d_B)*(1-2(a-b)), bounded below by min(2(a-b),1-2(a-b))=2(a-b)>0. This is a calibration of the model approximation, not an obstruction to C itself agreeing with the model on a subsequence.

No all-prime estimate for the model residual K, full CI, or independent review. The explicit hierarchy used here is the earlier fitted threshold, not a newly proved exact second arithmetic layer.
