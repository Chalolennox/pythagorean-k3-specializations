# Constant-root sextic controls: vertical transfer and support obstruction

2026-12-21. Exact algebraic comparison; independent review pending. The control families are C+ : y^2=x^3+27t^6+16 and C- : y^2=x^3+1323t^6+38416. Their constant roots +1 and -1 follow from Desjardins–Naskrecki, Theorem 2.7/Table 2 and its displayed example (p=7,q=1 in first row for C-), https://doi.org/10.5802/aif.3635.

For primitive t=u/v set G+=27u^6+16v^6 and G-=49(27u^6+784v^6). For p>=5 dividing either G, (-3/p)=+1: at p outside coefficient primes reduce the norm identity, and the sole extra coefficient prime 7 also has (-3/7)=+1. The local Mordell-curve formula with valuation mod 6 then gives w_p(C±)=(-1/p)^v_p(G±) for all p>=5. In particular if I(G) is the set of p>=5 congruent 3 mod 4 with odd valuation in G, the aggregate local sign is (-1)^|I(G)|. Both G have v2=0 for odd u, v2=4 for even u; their odd parts are 3 or 1 mod 4 respectively. Both have v3=3 if 3|v, else 0. Therefore
    (-1)^|I(G+)| = (-1)^|I(G-)| = (-1)^[1_{u odd}+1_{3|v}].
This is independent of factorization. The two controls have opposite product w2*w3, and identical aggregate large-prime parity.

On the original nP branch use the existing F_n, eligible set A_n, raw inert set I_n=I(F_n), K_n=A_n triangle I_n, C_n=(-1)^|K_n|, raw sign g_n=(-1)^n sign(F_n). Then W_n=g_n C_n. For epsilon=±1 let G_epsilon be corresponding control value, c_epsilon=-w2(C^epsilon)w3(C^epsilon). The full local vertical comparison is
    W(E_n) W(C^epsilon_n) = c_epsilon (-1)^|K_n triangle I(F_n G_epsilon)|
                         = epsilon g_n C_n.
Here odd-valuation inert sets add by symmetric difference under multiplication. The same formula for the companion multiplies by the known relative transfer R_n:
    V_n W(C^epsilon_n) = epsilon R_n g_n C_n
                      = -epsilon sign(F_n d_n) C_{p*,n} C_n.
Thus the same true correction occurs in both; reference signs do not remove it.

Exact common-support computations, using D=t^6-30t^4-24t^2-1 and univariate G± at v=1:
    Res(D,G+) = 4301330706489961 = 4657^2 * 14083^2
    Res(D,G-) = 3159840016625933533880589969980809 = 7^12*101^4*46838347^2.
For primitive u,v the case p|v gives F=u^6 mod p, hence cannot give a common prime. Mod 101 the gcd is t^2+32, irreducible, so 101 is excluded as a common rational prime. Thus possible F/G+ common primes are contained in {4657,14083}; F/G- in {7,46838347} (we make no claim all occur on this branch).
Reproduce with SymPy:
    t=symbols('t'); D=t**6-30*t**4-24*t**2-1
    for G in (27*t**6+16,1323*t**6+38416):
        print(factorint(resultant(D,G,t)))
    print(gcd(Poly(D,t,modulus=101),Poly(1323*t**6+38416,t,modulus=101)))
The two polynomials do not automatically have overlapping prime populations merely because both have degree six.

Stronger algebraic obstruction: D is irreducible over Q and has two simple real roots (previous sextic certificate). For ANY fixed rational pullback h=a(t)/b(t), coprime polynomials in Q[t], the normalized control sextics 27a^6+16b^6 and 1323a^6+38416b^6 are strictly positive at a real root of D, since a,b cannot both vanish there. Hence neither has D as a factor, and by irreducibility each is coprime to D. After clearing denominators and primitive evaluation, the common-support primes are in a fixed finite set determined by resultants and coefficient primes (include possible cancellations in h and denominators; they cannot add new primes). This holds for fixed rational reparameterizations, not arbitrary index-dependent parameters. More generally even a rational function on the driver cannot have a nontrivial control zero at a real D-lift; the positive form does not vanish at finite real arguments, and at poles its order is a multiple of six, hence removable by a Weierstrass scaling locally. Since the D-lift set is one Galois orbit, it cannot supply a nontrivial control discriminant divisor under a rational pullback on the driver. General positive norm constructions may share D to even order, but cannot reproduce its simple real-boundary sign; they are not all constant-root families.

Conclusion: these particular controls isolate the correction in the transfer and provide a benchmark with no moving eligibility correction, but their large-prime factors cannot cancel the original's unbounded moving population. No exclusion of eventual negativity follows just from the constant reference signs or this resultant obstruction. A genuinely new control would need a shared discriminant or eligibility mechanism rather than merely the same parameter degree.