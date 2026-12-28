# Pairing component counts: candidate-field balance and finite scan (2026-12-08)

AI-authored, independent review pending. Follows ROOT_PARITY_ACTUAL_NORM_MAGNITUDES and ROOT_PARITY_NORM_SPHERE_CENTRE. Define c_i=omega(N_i) for canonical eligible classes (1,2),(3,2),(3,6). On nP, c_i=c_j and c_k even is sufficient for W=+1, not necessary. On nP+T it gives W=f_n, so positive root number also requires f_n=+1. Nonempty pairing means c_i=c_j>0.

## 1. Exact scan

Executed C++17 finite-field orbit scan for all good primes <=50000, n=2..1000000, both branches. For each p, enumerate sextic roots t and retain those with gamma(t)=2t(1-t²) square nonzero. Classify via chi69 and chi_beta for beta=t(-t³+30t+2). Walk P to O to get the period and hit classes. On translated branch use x(nP+T)=2/x(nP); O and T cannot produce a good-prime sextic hit (t=1 at T, D(1)=-54; at O homogeneous leading coefficient is 1). Count each rational prime at most once per index. Observed on replay of [the committed scan](../code/verify/component_pair_scan.cpp) on 28 December 2026. All ten rows below match the [complete output](data/pr92_component_pair_scan.csv), with branch 0 for nP and 1 for nP+T. No full-factor claims for these indices. Counts and cutoff measures:

B | branch | pair23 nonempty | pair13 nonempty | pair12 nonempty | centre
1000 | nP | 6316 | 4209 | 2191 | 780453
1000 | nP+T | 2109 | 1095 | 619 | 860753
5000 | nP | 8281 | 10823 | 4772 | 721946
5000 | nP+T | 4832 | 7195 | 4837 | 776784
10000 | nP | 8912 | 13810 | 6195 | 700076
10000 | nP+T | 5164 | 8680 | 5657 | 759382
20000 | nP | 11621 | 16256 | 8233 | 669569
20000 | nP+T | 6573 | 10204 | 7625 | 731755
50000 | nP | 12864 | 19405 | 12680 | 640298
50000 | nP+T | 7649 | 12835 | 10045 | 699089

Each denominator 999999. At 50000 mean counts (0.153432153432,0.102666102666,0.185490185490) and (0.139277139277,0.0945870945871,0.121218121218). Corresponding exact periodic harmonic masses (rounded) (.153442869362,.102670051138,.185488368616), (.139277726065,.0945885848136,.121222050051). Truncated pairing 13 most frequent at final cutoff. This is neither a lower bound nor an upper bound on full nonempty pairings, since larger primes can create or destroy equality. The centre count, in contrast, is an upper bound on true centres. The 5000 centre rows independently reproduce the earlier centre note's reported totals.

## 2. Exact field-level symmetry of components 2 and 3

Let E=Q(theta,y), y²=(1-theta)(1+theta²), D(theta)=0, the field of a signed candidate point U on J. Use the archived degree-12 transitivity of candidate points. The three squareclasses gamma=2theta(1-theta²), 69, beta=theta(-theta³+30theta+2) are independent in E*/E*². Explicit witnesses: at good p, t a simple sextic root and (1-t)(1+t²) a nonzero square give a degree-one p-adic place of E (Hensel first lift theta, then y). The following exact modular residues of (y²,gamma,69,beta) and binary Legendre bits (gamma,69,beta), with 1 denoting nonsquare, were computed by Python modular exponentiation:
p,t | residues | bits
7,3 | 1,1,6,6 | 011
47,38 | 21,30,22,34 | 110
83,18 | 36,75,69,64 | 000
83,65 | 33,8,69,75 | 100
113,88 | 4,12,69,71 | 101
149,20 | 129,132,69,146 | 001
173,113 | 124,72,69,50 | 111
197,34 | 37,63,69,188 | 010
In particular rows 100,001,010 give rank three. All quantities units; a square relation would give zero dot product against each row, impossible. Thus [E(sqrt gamma,sqrt69,sqrt beta):E]=8. This is independent of whether U is accessible modulo those p. The witnesses do not claim all eight patterns appear on the rational orbit at those primes.

For uniform Frobenius in a common normal closure, fix a geometric candidate U. Its stabilizer maps onto C2³ by these characters, each vector appearing in exactly 1/8 of the stabilizer. Summing over the 12 candidates and using orbit-stabilizer, the mean number of fixed candidates in each vector class is 1/8 (each candidate fixed with probability 1/12). Eligibility gamma square selects four vectors. Canonical class 1 comprises two vectors, classes 2 and 3 one each. Consequently their fixed-point weights have exact means (1/4,1/8,1/8). By fixed-field Chebotarev and partial summation, for rational candidates (not necessarily accessible), with both ordinate signs counted, sums over p<=B of number of candidates in class i divided by p are a_i loglog B + O(1), a=(1/4,1/8,1/8). Replacing p by #J(F_p) changes sum by bounded amount by Hasse and bounded candidate count. This is a proven fixed-level balance at m=1, not a new full-orbit asymptotic.

Extension under the archived joint affine adelic openness input: take a fixed normal field containing all candidates and radicals. The Kummer image for P,U over full torsion contains D times the translation module for some fixed D, by the earlier rank-two proof (pending review). Enlarge D to include 2 and take gcd(m,D)=1. Then the fibre [m]V=U-aP is transitive even over the field with all radicals, since translations of U and P can be chosen independently modulo m. Thus each of the eight character vectors has the same mean 1/8 for fixed pairs (U,V), by the identical stabilizer argument, for every a mod m. The same for U-T-aP (m odd, translate the fibre by T). Averaging over a and dividing by m gives the archived finite quotient weight B_m(U)=|Q_p/mQ_p|1_{[U] in mQ_p} (translate U by T for the second branch). The weighted harmonic coefficients remain (1/4,1/8,1/8) at these fixed coprime levels. Does not claim all levels have this property, and coprime levels are not cofinal. No uniform passage to true weights I_p 1_accessible. In particular equal leading coefficients of components 2 and 3 are not established for actual full counts. Independence of the three radicals in E alone does not imply independence after all division extensions.

## 3. Implication and limitation

The structurally symmetric pair is c2,c3, even though the finite sample favors c1,c3. For independent Poisson counts X2,X3 of equal mean lambda, the equality probability is exp(-2lambda) sum_(j>=0) lambda^(2j)/(j!)², asymptotic to 1/sqrt(4pi lambda). This is only a heuristic model; no independence or CLT for the actual orbit is proved. Exact first moment equality by itself cannot guarantee even one equality of integer counts (e.g. two variables (0,1),(1,0) equally likely). A fixed-field Galois automorphism also cannot literally pair primes from different norm components: it preserves rational prime and residue norm, whereas the N_i have disjoint supports. Therefore seek a distributional or orbit-specific arithmetic identity, not conjugation of individual prime ideals. Main outstanding steps: true accessible weights for 2 and 3, a joint local limit or another method for equality and residual parity, then full large-prime tail. No H proof. No new external literature verification or primality certification, no main or PR83 modification.
