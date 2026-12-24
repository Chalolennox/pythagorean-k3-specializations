# Shifted-index vertical transfer and recurrent ramified local flag

2026-12-20. AI-derived proof given, independent review pending. Continues full_circle_nodal_transfer.md and vertical_shared_signature_involutions.md. Same original driver J and nodal companion twist d_n. The shifted twist is a DIFFERENT curve from the ordinary V_n. No global original sign infinitude claim.

## 1. Cross-index transfer

Instead of V_n=E_n^(d_n), define V_{n,s}^cross=E_{n+s}^(d_n), R_{n,s}^cross=W(E_{n+s})W(V_{n,s}^cross). Let C_{p,n,s}=w_p(E_{n+s})w_p(V_{n,s}^cross)(-1,d_n)_p; the usual product of local Hilbert symbols is 1. For finite p>=5 outside shifted sextic support the corrected ratio is +1: good reduction gives the usual twist formula, and hypotenuse primes p=1 mod4 are covered by the tame Kodaira argument of full_circle_nodal_transfer.md, which works for arbitrary quadratic twist. At the shifted sextic prime p>=5, E_{n+s} is multiplicative; set gamma=gamma_{n+s}, e=v_p(d_n), u=p^(-e)d_n. Then
    C_{p,n,s} = (u/p) if e is even;
    C_{p,n,s} = -(gamma/p)=w_p(E_{n+s}) if e is odd.
Proof: for even e the unramified twist changes the multiplicative sign by (u/p). For odd e the ramified potentially multiplicative reduction has root sign (-1/p); this cancels the Hilbert factor (-1/p). This holds at arbitrary depth of p in the shifted sextic, including p with even depth. Thus
    R_{n,s}^cross = sign(d_n) C_{2,n,s} C_{3,n,s}
                 * prod_{p>=5,p|F_{n+s},e even}(u/p)
                 * prod_{p>=5,p|F_{n+s},e odd}[-(gamma_{n+s}/p)].
This is an exact shifted local flag; it reduces to the usual vertical transfer at s=0. The even-e cross product is generally new and not assumed known. At indices where shifted sextic and d_n share no support, every shifted contribution is an unramified character rather than the desired ramified flag.

## 2. Explicit recurrent flag at lag 12

Exact elliptic arithmetic gives P order 84 in J(F_149). At n=4, t=-561/400, t mod149=69, F(t)=142 mod149, d_4=18029 mod149^2=149*121 mod149^2, so v_149(d_4)=1. At 16P, t=20 mod149, F(t)=0 mod149, gamma=132 mod149, with Euler criterion 132^74=1 mod149. Therefore the ordinary vertical local factor at 4P is neutral (good reduction, p=1 mod4), whereas its cross-index transfer at 16P has C_149=-1 and flags an eligible shifted prime. At the ordinary vertical comparison at 16P, the nodal twist is a square unit at p=149 and this local factor is again neutral. As J has good reduction at 149, the reduction kernel from level p^2 to p has exponent p; 84*149=12516 is a valid return modulus. For EVERY n=4 mod12516, all displayed divisibility and unit conditions persist at n and n+12, so C_{149,n,12}=-1. This is an infinite congruence progression with a certified shifted eligibility flag, not a finite observation.

For comparison, exact mod-p scans of lag-one unramified flags produced all four combinations (gamma shift character, d_n character):
    p    ord(P)  n mod ord  t_n  t_{n+1}   gamma mod p  d_n mod p  d_{n+1} mod p   pair
    23       10        1     0      18          10          10          16         (-,-)
    83       39       11    35      33          70          19          70         (+,-)
    149      84       15    26      20         132          47           1         (+,+)
    307     163       52   262      39         249          15          86         (-,+)
At all four d_{n+1} is nonzero square modulo the indicated prime. Each witness persists on its progressions. Thus the lag-one unramified cross character is not determined by the shifted eligibility character alone; the ordinary vertical square certificate cannot simply be shifted unchanged.

## 3. Exact single-prime isolation by two crossed twists

On the lag-12 progression let N=|F_{n+12}|, p=149, N'=N/p^v_p(N). Choose positive integer u=1 mod p and u=p^{-1} mod 24N' by CRT, h=p u. This uses division by the single known prime and no factorization of the rest. Then h=1 mod N', and v_p(h d_n)=2 with normalized unit square modulo p (d_n/p=121 mod p). For all shifted sextic primes other than p, the local correction is unchanged by multiplication by h, including ramified ones. At p the new corrected local factor is +1 rather than -1. Define G_{n,s}(d)=W(E_{n+s})W(E_{n+s}^(d))/(sign(d) C2 C3). Consequently
    G_{n,12}(d_n)/G_{n,12}(h d_n)=-1
on the entire progression. This is an exact independent-of-other-sextic-primes signed comparison between two modified twists of the shifted curve. Moreover h=1 mod24 and h>0, so h is a local square at 2,3 and infinity. The wild and real factors in G are therefore identical for d_n and h d_n. Thus the actual global root numbers satisfy W(E_{n+12}^(d_n)) W(E_{n+12}^(h d_n))=-1 on the whole progression, not only their normalized transfer. The rationality of h is unconstrained by any desire to keep the original vertical twist unchanged, so this is an additional comparison, not a previously known scalar R value.

## 4. Scope

The cross transfer could give the entire original shifted sign if all shifted sextic primes were ramified to odd twist depth, or more generally if the unramified cross factors can be controlled and the remaining local original contribution known. The single-prime isolation above does not assert that other shifted eligible ones do not compensate. Under eventual negativity an eligible shifted prime is perfectly consistent with total odd parity. No proof of simultaneous ramification or exact full shifted sign. The genuinely new fact is a recurring nonneutral local contribution at the shifted index of a twist that was neutral at the original index, with an explicit two-twist isolation. No main or PR83 changes.
