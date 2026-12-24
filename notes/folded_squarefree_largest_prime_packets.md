# Largest-prime packets for the folded squarefree-order tail

2026-12-17. Proof given, AI-derived, independent review pending. Starting PR93 head c6b681871e0991c5867198f19d9bc78f2a6089f9. Continues folded_joint_ordinary_tail.md and folded_rho_dyadic_norms_prime_power_truncation.md. No full ordinary or split-tail closure, no Problem H conclusion. Main and PR83 untouched.

## 1. Order-prime separation and exact packet quotients

For p>=5 let r_p=ord(P mod p), s_p=v_p(w_(r_p)), W_m=|w_m| stripped of 2,3. The good-prime order/valuation law is v_p(W_m)=s_p+v_p(m) when r_p|m, zero otherwise, gcd(r_p,p)=1. J has rational 2-torsion and #J(F_p)<2p (Hasse for p>=7, direct count 8 at p=5). If an odd prime q divides r_p, then 2q divides #J(F_p), hence q<p. The prime 2 is also less than p. Thus P^+(r_p)<p. In the standard primitive extraction M_r=D_r times prod_(r=r_p*p^j,j>=1) p, an imprimitive prime can only be the largest prime divisor of r, since all primes of r_p are smaller than p. This observation applies beyond squarefree orders.

Let q>=5 be prime and P^+(a)<q, including a=1. The quotient W_(2qa)/W_(2a) consists of the new primes with r_p|2qa and r_p not dividing 2a, together with a possible old index digit at q. Every new prime has q|r_p and so p>q. It is coprime to 2qa, and its valuation is exactly s_p. Therefore
  Dpacket(q,a)=W_(2qa)/(W_(2a)*q^1_(r_q|2a))
    =prod_(d|a) D_(2qd) * prod_(d|a,d odd) D_(qd).
Here D_r=prod_(r_p=r,p>=5) p^s_p is the primitive core. All factors on the right are coprime. By the definition of rho, the packet bit Delta_rho(q,a)=sum_(d|a) rho(qd) mod2 satisfies
  (-1)^Delta_rho = lambda(Dpacket)*(-1/Dpacket)*(-1)^e,
where e counts primes in the packet of even positive primitive depth. This follows by checking p=1 or 3 mod4. It is an exact Liouville reformulation, not a parity evaluation. The analogous odd-index quotients, for a odd, are
  W_(qa)/(W_a*q^1_(r_q|a)) = prod_(d|a)D_(qd),
  H_(qa)/(H_a*q^1_(q|H_a)) = prod_(d|a)G_(qd),
with G_d the primitive non-T half-order core of order 2d. Delta_kappa is the parity of the distinct p=1 mod4 primes in the first quotient plus the distinct primes in the second. All new primes are >q, and there are no index-depth corrections within these quotients. For kappa at even a only the odd part of a matters. These identities use the raw folded coefficients. On the two comparison cells one can mask the inactive divisors by setting rho(d)=0 for gcd(d,85)>1 and kappa(d)=0 for gcd(d,510)>1; the masked packets use the corresponding stripped cofactor a, and vanish if q itself is forbidden.

## 2. A finite-N packet inequality

For any coefficient function h:N->F2 let f_h(m)=(-1)^sum_(d|m)h(d). Write m_{<=Y} for its Y-smooth part and P^+(1)=1. If m has no prime square q^2|m for q>Y, insert its primes >Y one at a time in increasing order. Immediately before inserting q, the index is a=m_{<q}, and f_h(aq)/f_h(a)=(-1)^Delta_h(q,a) with Delta_h=sum_(d|a) h(qd) mod2. All remaining primes form a factor b with P^-(b)>q (b=1 allowed). If f_h(m) differs from f_h(m_{<=Y}), at least one packet changes sign. Let R(Z,q)=#{b<=Z:P^-(b)>q}, including 1 when Z>=1. A union bound, using m=aqb, gives for X>=Y>=5
  #{m<=X:f_h(m)!=f_h(m_{<=Y})}/X
   <= sum_(q>Y) 1/q^2
     + (1/X) sum_(Y<q<=X) sum_(a<=X/q,P^+(a)<q) Delta_h(q,a) R(X/(aq),q).
The coefficients on the right are 0/1. This is an actual finite-index bound, not an independence assumption.

Define Z_q=prod_(ell prime<q)(1-1/ell)^(-1) and
  J_h(q)=Z_q^(-1) sum_(P^+(a)<q) Delta_h(q,a)/a.
Since sum_(P^+(a)<q)1/a=Z_q, J_h(q) is in [0,1]. The elementary upper-bound sieve for rough integers gives R(Z,q)-1 << Z/log q for Z>=1: it vanishes for Z<=q and for larger Z use the standard uniform rough-number upper bound (e.g. Steve Fan, Numerically explicit estimates for the distribution of rough numbers, J. Number Theory, https://www.sciencedirect.com/science/article/pii/S0022314X24000349). Mertens' estimate gives Z_q << log q. Separating b=1 yields
  E_h(X,Y) <= sum_(q>Y)q^(-2) + C sum_(Y<q<=X)J_h(q)/q + T_h(X,Y),
  T_h(X,Y)=X^(-1) sum_(Y<q<=X)sum_(a<=X/q,P^+(a)<q)Delta_h(q,a).
T is the terminal largest-prime sector. It is not proved small. Merely bounding the internal sieve sum does not establish natural-density approximation.

## 3. Logarithmic density removes the terminal term

Use the normalized logarithmic error
  L_h(X,Y)=(1/log X) sum_(m<=X,f_h(m)!=f_h(m_{<=Y}) 1/m.
The large-square contribution is <=(1+1/log X)sum_(q>Y)1/q^2. In the same packet union bound, the contribution of a pair (q,a) is
  Delta_h(q,a)/(aq log X) * sum_(b<=X/(aq),P^-(b)>q)1/b.
Partial summation using R(Z,q)-1 << Z/log q bounds the last sum by 1+C(1+log Z)/log q, for Z>=1. Since q<=X, Z<=X, this is << log X/log q. Thus, uniformly in X>=Y>=5,
  L_h(X,Y) << sum_(q>Y)1/q^2 + sum_(Y<q<=X)J_h(q)/q.
No separate estimate of T is needed. In particular, convergence of sum_q J_h(q)/q is sufficient for approximation in logarithmic density by the smooth-index models. For fixed Y the smooth-index model is itself approximable by finite congruence models: truncate its divisor sum at d<=R, use a union bound, and use convergence of sum_(P^+(d)<=Y)1/d=prod_(ell<=Y)(1-1/ell)^(-1). The logarithmic incidence of d|m is <=(1+1/log X)/d. Thus first Y then R can be chosen fixed to obtain arbitrarily small upper logarithmic error.

This criterion is genuinely weaker in general than sum_d h(d)/d<infinity. Example h(d)=1 for squarefree d>1, zero otherwise: its harmonic sum diverges already on primes, but Delta_h(q,a)=1 iff a=1, by parity of 2^omega(a). Hence J_h(q)=Z_q^(-1) << 1/log q and sum_q J_h(q)/q converges (prime number theorem or Chebyshev upper bound and partial summation). This is an abstract example demonstrating the permitted cancellation; it is NOT an assertion about the actual EDS spectra.

## 4. Application to the existing separation theorem

Use masked rho,kappa from section 1, since on U={n=163 or463 mod510} the omitted orders never contribute. The folded Q at n=2k+1 is I(2k)I(2k+2) f_rho(k) f_rho(k+1) f_kappa(2k+1). The proved index-digit approximation holds in natural and therefore logarithmic upper density. The log errors from the three divisor-sum factors are bounded by constant multiples of their one-index log errors, by comparison of weights 1/(2k+1) with 1/k and 1/(k+1) (ignore finitely many initial indices). Restricting to U only reduces the global error. Thus if
  sum_q (J_rho(q)+J_kappa(q))/q < infinity,
Q on U admits arbitrarily good finite periodic approximation in global logarithmic density. After masking and excluding the inactive p=17 index digit on U, periods can be taken coprime to17.

Let ell_N(E)=(1/log N)sum_(2<=n<=N,n in U,E)1/n. The previously archived finite-model separation gives liminf ell_N(S_Y!=L Q_f)>=c=.00193402093678... for any fixed 17-free finite ordinary model Q_f and periodic multiplier L of period coprime to17, by partial summation of the natural-density lower bound. The fixed prime cutoff Y=999983 here is the archived split-side cutoff, unrelated to the smooth-index cutoff above. The pointwise triangle inequality and arbitrary approximation error imply, conditionally on packet convergence,
  liminf ell_N(S!=L Q) >= c - limsup ell_N(S!=S_Y).
In particular a split-side upper logarithmic error <c would suffice for infinitely many mismatches. This is not yet a conclusion about root-number positivity or Problem H. Neither the required packet sum for actual EDS bits nor the split-side log-error bound is established. The reduction avoids a separate terminal natural-density estimate because infinitude only needs a positive lower logarithmic density.

## 5. Exact squarefree-composite test at d=21

Complete primitive factors of orders 21 and 42 were investigated using the odd isogeny decomposition D_21=B_21*C_21 and D_42=T_21*G_21. The executed script certifies
 B_21=7200239720177333281 (prime, 1 mod8);
 C_21=249859*2927468481739 (both primes, 3 mod8);
 T_21=1863985172090917087*65845478036392151 (both primes, 7 mod8);
 G_21=200929*3349163368411175114009407356449464628213318915249695062994388411809.
The prime 200929 has exact order42. The remaining G cofactor is composite by SymPy isprime=false; ECM at B1=10000,B2=100000,30 curves did not split it. All five B,C,T factors and 200929 have certified primality (recursive Pocklington with complete p-1 factorizations, trial division on small leaves), exact scalar orders and exact product checks. T factors found by ECM at B1=5000,B2=50000,25 curves, seed7, then separately certified. Thus beta(21)=1, epsilon(21)=epsilon(42)=tau(21)=0; the epsilon(42) conclusion needs no full G factorization since all G primes are 1 mod8. Therefore rho(21)=kappa(21)=1+omega(G_21) mod2. The unknown parity of the composite cofactor has NOT been inferred; neither rho(21) nor kappa(21) is assigned a value. This is a concrete example of a squarefree composite-order packet where the two residual spectra share exactly one remaining factorization obstruction.

## 6. Reproduction and scope

Executed standard Python/SymPy replay archived as code/verify/pr93_squarefree_largest_prime_packets.py (commit c86e63f404d2a269fc23944ce43a244ddc2e5d59). It verifies 27 exact packet quotient cases through division index84 and the stated prime certificates/order checks. For a deterministic artificial coefficient sequence at X=5000,Y=11, the packet telescope gave 2350 mismatches versus 2606 nonzero packet changes, verifying the pointwise identity and demonstrating the distinction between counting packet changes and final mismatches. This artificial test is not evidence of convergence for the actual arithmetic coefficients. No full CI or independent human review. Next precise target is a bound on J_rho(q)+J_kappa(q) averaged with prime weight 1/q; e.g. O((log q)^(-delta)) for any fixed delta>0 would suffice. All arguments concern the ordinary folded tail, not the full split-cubic tail.