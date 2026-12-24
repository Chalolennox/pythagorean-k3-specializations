# Variable-gap reflected square-root selector: curve and subgroup obstructions, regular lifting, and uniform height envelope

2026-12-17. AI-derived proof, independent review pending. Continues mixed_ab_rotation_principal_selector.md (initial PR93 head 0a4fb00), joint_quartic_character_norm_ideal.md and nodal_companion_combined_variable_gap_transfer.md. Original odd nP branch. New obstruction for the specific direct half-height selector, constructive local lifting when accessible, and uniform all-gap size bound. Not a proof against every variable-index construction or a mixed-parity evaluation. Main and PR83 unchanged.

## 1. Direct selector and an additional elliptic character

On J: y²=x(x²-2x+2), every nonzero multiple of P has square x-coordinate, say x(mP)=r_m², by the 2-isogeny descent. To select a prime power p^e|N_n=|F_n| where B(-t_n) is a square unit, try an integer k with n+k nonzero and
    x((n+k)P)=B(-t_n) mod p^e.
The rational root r_(n+k) is then a p-adic unit and supplies the selector. The original 69*B(t) selector differs from this by a known square factor at every p^e|N: beta B(-theta) g'(theta²)^2=69*3^8 theta^4, so 69 beta/B(-theta)=(beta*g'(theta²)/(3^4 theta²))². Evaluate the identity modulo N via theta=t_n; all denominators are units. Thus a square root for the reflected numerator v^4 B(-t) suffices.

However a square target b=B(-t) must also satisfy chi_p(b²-2b+2)=+1 to be an x-coordinate on J(F_p), except when the latter is zero. Reduction modulo D gives
    b²-2b+2 = 4t^5+26t^4-120t³-775t²+4t-28 mod D.
The exact resultant with D is 3443630039081, nonzero. Thus outside this fixed finite set and 2,3,23 the necessary character is +1, and the target y-coordinate is nonzero. Even this character is not sufficient: one of the two points with target x must lie in <P modp>, with an index of the desired parity if the gap is even.

Executed exact rational points and Euler characters on all six selected primes in the four archived complete odd-index factorizations (reuse prior primality certificates):
    n,p,t modp,b modp,chi(b²-2b+2)
    3,307,132,150,-1
    5,12281,7151,8178,-1
    5,2694341003516553346451,731507148828566944186,8064055106956374169,-1
    7,2479847,1677467,2203277,-1
    7,346414885467478394713,111569591344257739125,110522531349313627365,+1
    9,505725298418800171,117138848152569358,397480855104834206,-1
Every row has chi(b)=+1. Thus at five of these six actual primes, arbitrary gaps (not just fixed gaps) cannot produce a root via the direct half-height selector. In particular the mixed prime at n=5 with 22 digits cannot be reached. The large remaining +1 example was not tested for subgroup membership. This finite evidence is not an asymptotic coverage estimate.

## 2. Subgroup and parity tests and a positive local lifting result

Use r_p=ord(P modp) and let h be an index modulo r_p with x(hP)=b modp. The possible target points are negatives of each other, hence the hit indices are h and -h, unless target is 2-torsion (excluded above). Exact accessibility for even gaps at level p is the existence of one such h with k=h-n modr_p compatible with k=0 mod2. If r_p odd either residue admits an even representative; if r_p even the target index must be odd. Direct finite-field orbit enumeration at earlier actual character witnesses (all odd n):
    p,n,t,b,chi(b²-2b+2),r_p,hit indices
    2089,377,254,1,+1,527,1/526
    2477,25,1895,494,+1,1192,218/974
    1229,329,176,711,-1,616,none
    1229,137,39,845,+1,616,230/386
    12113,2125,485,8507,+1,3069,1339/1730
    11369,263,9667,6685,+1,1422,none
The p2477 and p1229 n137 rows reach the target only with odd gaps; p11369 has an elliptic point with target x but it is outside the reduction subgroup. At p2089 and p12113 even gaps exist. These witnesses are not new F factorizations; p and n are from the prior joint character audit.

At a regular prime s_p=v_p(w_(r_p))=1, fix n, b=B(-t_n) in Z_p and any compatible even gap k0 with the target congruence modp. Let l=lcm(2,r_p), so v_p([l]P's formal parameter)=1 (p>=5). By the integral formal group logarithm, [j l]P as j varies in Z_p parametrizes the full formal subgroup at depth1. Translation of the finite point (n+k0)P identifies this with its reduction disk. Since y is nonzero modulo p, x is an etale coordinate on the disk, and x((n+k0+j l)P) ranges bijectively over the p-adic disk b+pZ_p. Consequently there is exactly one j modulo p^(e-1) giving a solution modp^e at every e>=1. This proves all-depth lifting of each compatible branch; no root search over the huge F value required once the prime and branch are known. At exceptional formal depth s>1 the analogous disk has depth s, so an additional congruence modp^s is required; if it holds the same argument lifts beyond s. These are local statements and do not imply simultaneous solvability at different primes: the resulting gap congruences modulo l*p^(e-1) must satisfy the generalized CRT compatibility conditions. Those moduli can have common factors. Independent local branches must be chosen compatibly; none is guaranteed.

Executed modular EDS recurrence modulo p² at two regular witnesses, with l=2r_p:
    p,n,r,k0,w_r modp², digit at k0,digit at k0+2r,slope,j modp, lifted gap
    2089,377,527,678,601632,894,1573,679,614,647834
    12113,2125,3069,2674,123637391,8923,7190,10380,4143,25432408
Here digit=(x((n+k)P)-B(-t_n))/p modp. Nonzero slope and w_r modp² confirm regularity. Lifted gaps are calculated from the proved affine first-lift law; no huge exact rational point calculation was used. These are positive constructions for accessible individual primes, not full selectors of N_equal.

## 3. Uniform height envelope even when the gap depends on n

Write x(kP)=a_k/b_k in lowest terms (k!=0), and use the archived integral addition biquadratic
 Q_k(x,w)=(b_k x-a_k)^2 w² -2[(b_k x+a_k)(a_k x+2b_k)-4a_k b_k x]w+(a_k x-2b_k)^2.
Define the integer
    R(k)=Res_t(D(t), Q_k(1-t,B(-t))).
The polynomial is evaluated before or after reduction modulo monic D; the resultant is the same.

R(k) is nonzero for every nonzero k. Indeed at any root theta of D choose the degree48 lift with alpha,eta. There is a point on J' with coordinates X=2alpha²,Y=4alpha eta, since eta²=h(alpha); its dual-isogeny image Q on J has x(Q)=1-theta. The two roots of the addition biquadratic are x(Q+kP),x(Q-kP), with finite coordinates because 1-theta is irrational and x(kP) rational (so the leading coefficient is nonzero). Both translated points are in the image of the dual isogeny over L, hence have square x-coordinate in L. This follows directly from the square formula x=Y²/(4X²) on J'. Neither equals B(-theta), whose squareclass is 69 beta and is nonsquare in L by the archived character witnesses. Thus no common root. The reasoning applies to every embedding of L, and hence every root of D.

For n+k nonzero put x((n+k)P)=A/B in lowest terms and let
    G(n,k)=gcd(N_n, A*v_n^4 - B*v_n^4 B(-t_n)).
The last v_n^4 B(-t_n) is an integer. If p divides this gcd, v_n is a unit and B must be a unit by coprimality with A. Therefore for every p^e dividing G the two arguments of Q_k reduce modp^e to 1-t_n and B(-t_n). The integral addition identity gives Q_k(1-t_n,B(-t_n))=0 modp^e, while D(t_n)=0 modp^e. The integral resultant Bezout identity gives p^e|R(k). Hence EXACTLY G(n,k)|R(k), not only a bound on the distinct support. Since the translated x is a rational square, every prime power in G is part of the reflected square-root support. This holds without factoring N_n.

The canonical height bound log max(|a_k|,b_k)=O(1+k²) and the fixed degrees in the resultant give log|R(k)|<=C(1+k²) for an absolute curve-dependent constant C. Consequently for ANY adaptively selected nonzero gap with |k|<=H,
    log G(n,k) <= C(1+H²).
For using all gaps 1<=|k|<=H, the lcm of their selected divisors divides the product of the nonzero R(k), so log lcm <= O(1+H³). (The negative gaps have the same resultant.) Including gap0 changes this by a fixed bounded factor, since D and 1-t-B(-t) are coprime by the same nonsquare argument. These are uniform size bounds, not counts of actual accessible primes. In particular a single sublinear gap cannot capture a selected divisor whose logarithm is >=c n², and even collecting every gap H=o(n^(2/3)) cannot capture such a divisor. This last consequence is CONDITIONAL on the stated lower bound for log N_equal, which is not established on any infinite subsequence. The exact selector at n=5 already fails regardless of size by section1.

Executed SymPy exact resultants for k=1..12: bit lengths 50,78,109,162,236,311,409,525,651,791,948,1126. Executed 60 integer gcd divisibility tests for odd n=3,5,7,9,11 and k=1..12, all PASS, using exact rational point addition and no F factorization. Proof of the bound is algebraic; the finite tests do not supply its uniformity.

## 4. Scope and next target

The variable-gap approach is thus both constructive and limited. For an accessible prime with regular formal depth, its full p-power selector is a single lifted congruence on the gap for each chosen branch. For inaccessible primes, no moving direct coordinate can work. A common gap for several accessible primes requires CRT compatibility, and short gaps have a rigorous logarithmic norm budget. These are stronger statements than the fixed rational formula obstruction, but restricted to x((n+k)P)=B(-t_n); they do not rule out combinations of multiple moving coordinate functions, prime-specific modular root computations, or other identities. The next target could use two moving square-root coordinates (e.g. a ratio), for which the single-target elliptic obstruction changes; simultaneous subgroup coverage and an actual global sign law would still need proof. No mixed parity distribution or full selector is proved. No new large-prime scan, no explicit dihedral conic solution, no full CI. Local Python/SymPy and exact modular recurrence checks described above actually executed; independent review pending.