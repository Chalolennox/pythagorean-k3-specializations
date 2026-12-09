# Pairing the neutrality spectrum with Riemann zeta zeros

AI-authored; independent review pending. Continues 24db156 and 639a828. Original coefficients a_n=sum eligible p^-2, strong neutrality. Pure analytic construction, no new numerical experiment, no new neutral index, no implication RH from neutrality or conversely. Main and PR83 unchanged. Standard facts about Hardy's theorem and zero counting: NIST DLMF §25.10 https://dlmf.nist.gov/25.10 ; Riemann-von Mangoldt formula https://mathworld.wolfram.com/Riemann-vonMangoldtFormula.html .

## 1. Index pairing and density mismatch

Original companions Psi_± have one positive-height zero per integer cell, so each has count T+O(1). Nontrivial zeta zeros ordered with multiplicity by positive ordinate gamma_n have N_zeta(T)=T/(2pi) log(T/(2pi))-T/(2pi)+O(log T), and gamma_n~2pi*n/log n. Thus one may pair rho_n with both companion roots of index n, but no constant rescaling of heights can match asymptotic zero counts. Off-line zeta zeros can share ordinates; this is a pairing of indexed occurrences with arbitrary tie handling, not an analytic map or an implication of RH.

## 2. Actual entire-function coupling at zeta zeros

Let lambda_1<lambda_2<... be the distinct positive ordinates of zeros of zeta on Re s=1/2. Hardy ensures infinitude unconditionally. Assign a_n to lambda_n (one index per distinct critical-line ordinate, not per multiplicity). Since N_zeta(T)=O(T log T), sum lambda_n^-2 converges. Put z=-i(s-1/2), X(z)=xi(1/2+iz), xi(s)=s(s-1)pi^(-s/2)Gamma(s/2)zeta(s)/2. X is real entire and even. Define
 H_lambda(z)=sum_{n>=1} a_n (1/(lambda_n-z)+1/(-lambda_n-z))
             =sum 2z a_n/(lambda_n^2-z^2).
Bounded coefficients and sum lambda_n^-2 give normal convergence away from the nodes. Every nonzero a_n gives a simple pole at both +/-lambda_n with residue -a_n. At neutral nodes poles absent. Each summand is the positive weighted Cauchy kernel pair, so Im H_lambda(z)>0 for Im z>0 (some coefficients positive); reflection holds and H_lambda is odd.

Define B_±(z)=X(z)(H_lambda(z)±1). These are entire by cancellation of simple poles, B_+-B_-=2X, B_+(-z)=-B_-(z). If z is nonreal, H_lambda(z) is neither ±1; hence all nonreal zeros of B_± are precisely those of X, with original multiplicities. In s coordinates this says both coupled companions satisfy RH iff Riemann xi does. This is an exact identity transferring existing off-line zeros, not progress proving RH.

At a node lambda_n where X has multiplicity m_n>=1: if a_n>0, both B have multiplicity m_n-1, since simple pole residue nonzero. If a_n=0, both have multiplicity at least m_n, and their minimum multiplicity equals m_n, since factors H+1 and H-1 cannot both vanish. Consequently min(ord B_+,ord B_-)-(m_n-1)=1_{a_n=0}. For simple zeta zeros the common-zero criterion is exactly neutrality. No simplicity assumption required for multiplicity-corrected criterion. All other common zeros must be zeros of X by difference identity. At simple node, X H_lambda evaluated there equals -a_n X'(lambda_n), exact weighted mass recovery. Note this evaluation encodes the a_n supplied to construct H_lambda; not an independent determination of a_n from zeta.

## 3. Remove RH and simplicity from common-zero formulation

Use instead E_lambda(z)=product_{n>=1}(1-z^2/lambda_n^2), locally uniformly convergent entire by sum lambda_n^-2, all zeros simple and real. Define C_±=E_lambda(H_lambda±1). Both entire, all zeros real by Herglotz property, and common zeros exactly +/-lambda_n with a_n=0. Their difference 2E_lambda. After rotation, exact common zeros form a subset of actual Riemann critical-line zeros unconditionally. Real-rootedness of these artificial companions says nothing about zeros of xi off the line. Entire functions no longer necessarily sine-type, and previous uniform one-root-per-integer-cell estimates do not carry over because zeta nodes need not be uniformly separated. The original orbit coefficients are unchanged. Pairing by distinct critical-line zeros is a choice of indexing; zeta distribution alone supplies no control on arithmetic eligibility. A meaningful next question would need new identity linking these residues with intrinsic zeta data, not merely this relocation.
