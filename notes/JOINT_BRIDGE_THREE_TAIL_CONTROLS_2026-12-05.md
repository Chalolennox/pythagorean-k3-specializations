# Joint bridge: three independent tail-character controls on the actual orbit (2026-12-05)

AI-authored proof given, independent human review pending. Follows JOINT_BRIDGE_RAY_CLASS_NORM_OBSTRUCTION_2026-12-05.md, JOINT_BRIDGE_CUBIC_NORM_2026-12-05.md, JOINT_BRIDGE_SECOND_CHARACTER_2026-12-05.md and PRESCRIBED_VALUATIONS_RESIDUAL_PARITY_2026-12-05.md. Original nP branch only. No proof of Problem H or H^-. The new point is simultaneous control of all three tail character signs, with a conditional density statement for the missing bridge factor. The real equidistribution and individual formal-group/CRT tools are prior inputs, not claimed new.

## 1. Definitions

J:y²=x³−2x²+2x, P=(1,1), t_n=1−x(nP)=u/v, F=v^6 D(t_n), N=|F|, D=t^6−30t^4−24t²−1. At good p|F put chi_p=(2t_n(1−t_n²)/p), d_p=(69/p), b_p=(B(t_n)/p) with B(t)=t(-t³+30t+2). For cutoff Y>=23 define the three tail signs E_Y,C_Y,S_Y as the products of chi_p,d_p,b_p respectively over p>Y dividing F, each raised to v_p(F). Products over p<=Y other than 23 are denoted E_0,C_0,S_0. These letters refer to multiplicity-weighted characters, not distinct eligible counts or the previous coverage notation.

Known identities: eps_n=product chi_p^v_p(F) is period six; e=v_23(F), F0=F/23^e, R=(F/3)(F0/23), C=(-1)^e R; S R=sgn(F) kappa(n), with kappa=-1 in n=2 mod10. C,S exclude p=23. At this residue disk t=-5 mod23, chi_23=(240/23)=-1 (240=10 mod23, Euler criterion 10^11=-1). Thus
    E_Y = eps_n E_0 (-1)^e,
    C_Y = C_0 (-1)^e R,
    S_Y = -S_0 sgn(F) R.
All signs on the right except e, normalized unit in R, real sign F will be frozen.

## 2. Freeze all other small prime data

Fix arbitrary finite Y>=23. For p<=Y, p>=5, p!=23 let r_p be the order of P mod p. Let A=max(1,max v_23(r_p)). Let L' be the prime-to-23 part of lcm(6,10,{r_p}). The earlier formal-group calculation at 23 proves unique compatible roots h_e mod 10*23^(e-1) in the disk n=2 mod10 and bijective normalized unit digits mod23 on the next 23 classes. In particular there is a compatible 23-adic index component alpha with all first A digits fixed. Choose positive seed m with m=2 mod L', m=alpha mod23^A and exact 23 valuation at least A+1 (possible by lifting and CRT). For each p!=23 up to Y put f_p=v_p(F_m), finite since D has no rational roots. Freeze these valuations and the residue characters by requiring n=m mod r_p*p^f_p. If f_p=0 it suffices to freeze the reduction, including O; if f_p>0, congruence modulo p^(f_p+1) follows from good reduction and the formal group, as in the 599 note. This fixes the exact valuation and t residue. Primes 2 and 3 have valuation zero by the existing orbit lemma.

Let M=lcm(6,10, all r_p*p^f_p for the selected p). Then v_23(M)<=A. The congruence n=m mod M is compatible with all deeper root classes and all exact-valuation digits at 23, for every e>=A+1. Indeed the h_e classes and their next digits have the fixed prime-to-23 component 2 mod10 and the first A primary digits of alpha. Hence eps_n and (F/3) are fixed (n mod6 fixed), E_0,C_0,S_0 are fixed, and kappa=-1.

At any specified e>=A+1 the 22 nonzero normalized-unit digits are realized by 22 residue classes of equal modulus lcm(M,10*23^e). Exactly 11 digits give R=+1 and 11 give R=-1. This uses v=b^2 a unit at the hit, so v^6 is a square and does not change the normalized Legendre symbol. In particular R is exactly balanced in natural density conditional on the frozen progression and exact valuation e, not an independence assumption.

## 3. Real sign is independent of these finite congruences

J(R) is connected (the cubic has one real root), a compact circle group. P has infinite order, so for every positive modulus T the sequence (a+jT)P equidistributes with respect to Haar measure. This follows from the irrational rotation criterion. The cubic g(s)=s³−30s²−24s−1 has two negative roots and a unique positive root s_+ (signs at -1,-1/2,0,31). The real coordinate x>=0, t=1−x<=1. As s_+>1, F>0 iff x>1+sqrt(s_+), with the point O omitted; F<0 on the complementary open interval of x values. Both sign sets have positive Haar measure, boundary finite. The positive fraction is
    mu = [integral_(x0)^infinity dx/sqrt(x³−2x²+2x)]/[integral_0^infinity dx/sqrt(x³−2x²+2x)], x0=1+sqrt(s_+).
The two real ordinate branches have identical measure; factors cancel. A local mpmath numerical quadrature (not a certified interval) with 35 decimal digits and substitution x=z² gave s_+≈30.78076322056, x0≈6.54804138598, mu≈.20386731291947445. The proofs need only 0<mu<1. No orbit values factored, no large-prime scan.

Equidistribution applies separately on each of the 22 equal-modulus progressions above. Therefore at fixed e, the four joint pairs (R,sgn F) have conditional natural densities mu/2,mu/2 for positive real sign and (1-mu)/2,(1-mu)/2 for negative sign. In particular normalized-unit sign and real sign are independent in this precise conditional sense.

## 4. New theorem: all eight residual character combinations

In the frozen progression the three signs are given by the formulas in section 1. Choose e>=A+1 of either parity to prescribe E_Y; then choose R to prescribe C_Y; finally choose sgn F to prescribe S_Y. Every choice has infinitely many indices, in fact positive natural density (possibly very small, depending on the frozen progression and e). The same fixed small-prime pattern works for all eight choices, and e can be arbitrarily large of the desired parity. At fixed e, all four allowed pairs (C_Y,S_Y) occur, with the conditional densities above after relabeling.

In vector language, let V_Y be the set of three-bit vectors encoding (chi_p,d_p,b_p) of all p>Y appearing with odd multiplicity for indices in this frozen progression (including any permitted e). Then span_F2 V_Y=F2^3: each of the eight residual vectors is an actual sum of such vectors. Consequently beyond every cutoff there are at least three linearly independent character types realized by odd-multiplicity prime factors on the orbit. This does NOT prove that each of the eight individual prime types occurs beyond every cutoff; sums of types can produce a prescribed residual vector. In particular it supplies no identity-population parity and no independence of individual prime factors. It does demonstrate that the three known global character rows remain independently variable even after freezing arbitrary finite prime data outside 23.

## 5. Exact implication for the missing bridge

Define the residual unknown
    U_Y = product_{p>Y,d_p=+1} (-1)^v_p(F) * (-1)^(number of eligible p>Y of positive even valuation).
Let K_0 be the corresponding factor for p<=Y other than 23; it is fixed. The prime 23 is ineligible, so no contribution to the even-valuation correction; its Liouville factor is already included in R. By the earlier bridge decomposition
    W_n = eps_n R K_0 U_Y.
On the frozen progression conditional on any fixed e>=A+1 and either real sign, eps_n K_0 is fixed and R has balanced signs. If H^- holds, then except for finitely many indices U_Y=-eps_n K_0 R. Thus under H^- the unknown residual factor is exactly balanced in conditional natural density, even at fixed e and fixed real sign, and is perfectly correlated or anticorrelated with R (equivalently C_Y). The unknown tail would have to reproduce this digit-level dependence at arbitrarily large 23-adic depths and arbitrarily large prime cutoffs.

Unconditionally, on the same conditional set the event {W_n=+1 OR U_Y=-1} has lower relative natural density at least 1/2: whenever eps_n K_0 R=+1 (half the indices), W_n=U_Y and the event necessarily holds. The sign U_Y=-1 implies at least one p>Y either has split cubic and odd valuation or is eligible of positive even valuation (the two cases are disjoint). Consequently either H holds or for every Y and arbitrarily deep prescribed e the missing prime populations must occur on at least half the indices of each such real-sign slice, in the sense that their combined parity is odd. This is a quantitative compensation requirement for H^-, not a contradiction; no uniform bound on even valuations or split-cubic prime support is proved. The tail factor is not evaluated.

## 6. Interpretation and next target

This moves from general ideal perturbations to exact statements for the thin elliptic orbit with its shared norm witnesses. Finite congruences, the real rotation, and the formal group give independent controls of known characters but no fourth identity-sensitive bit. The next useful target is a bound or structural restriction on dependence of U_Y on the normalized unit, after freezing all small primes and the real sign. Mere near-zero observed truncated cross-correlation cannot supply it. No unconditional statement on W recurrence or rank-two specializations follows.

Proofs use the preceding period-six, cubic-norm and second-character identities and formal-group lifting, all subject to their documented review status. Numeric integral/Legendre spot check executed locally in Python/mpmath, no standalone CAS number-field calculation. No raw archive needed or rerun. PR83, main and canonical paper unchanged.
