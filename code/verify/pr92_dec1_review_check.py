"""Review checks for owner commits 7ea4677 (universal majorant barrier), 99a3423 (zeta identities) and 591fb2e/950c2b8 (Problem H Fourier tables).
A: stratum S = {g in H : rank(g-1) = 1} has proportion in [1/q, 1/(q-1)] for every H = det^-1(D) containing SL_2(F_q); each g in S fixes exactly q-1 nonzero covectors and no two independent ones;
   |Theta_(r,s)(g,a,b)| <= q-1 = dim/(q+1) on S.  (Brute force q = 3, 5, 7; exact formula for larger q.)
B: permutation character of the affine group on the q^2 points x -> g x + a equals 1 + Theta_(1,0) pointwise; Pi(g) = #fixed nonzero vectors = #fixed nonzero covectors.
C: arithmetic consistency of the numbers printed in notes/PROBLEM_H_FOURIER_TAILS_2026-12-01.md and notes/KUMMER_NORMALIZED_FOURIER_1E7_2026-12-01.md.
Not checked: anything requiring Magma or the unlisted Problem H support data."""
import math, cmath, itertools, re, sys
from fractions import Fraction as Fr
from decimal import Decimal as Dc, getcontext
getcontext().prec = 40

def gl2(q):
    return [(a, b, c, d) for a in range(q) for b in range(q) for c in range(q) for d in range(q) if (a*d-b*c) % q]
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
# ---------- A
for q in (3, 5, 7):
    G = gl2(q); w = [cmath.exp(2j*math.pi*t/q) for t in range(q)]
    vecs = [(x, y) for x in range(q) for y in range(q)]; nz = [v for v in vecs if v != (0, 0)]
    for k in divisors(q-1):                       # D = subgroup of order k of (Z/q)^*
        D = {pow(t, (q-1)//k, q) for t in range(1, q)}
        H = [g for g in G if (g[0]*g[3]-g[1]*g[2]) % q in D]
        S = [g for g in H if ((g[0]-1) * (g[3]-1) - g[1]*g[2]) % q == 0 and (g[0]-1, g[1], g[2], g[3]-1) != (0, 0, 0, 0)]
        # rank of g-1 is exactly 1 iff det(g-1) = 0 and g != 1 (for the matrix g-1: entries (a-1,b,c,d-1))
        S = [g for g in H if ((g[0]-1) % q, g[1], g[2], (g[3]-1) % q) != (0, 0, 0, 0) and (((g[0]-1)*(g[3]-1) - g[1]*g[2]) % q == 0)]
        ratio = Fr(len(S), len(H)); formula = Fr((q*q-1) + (k-1)*q*(q+1), k*q*(q*q-1))
        okS = Fr(1, q) <= ratio <= Fr(1, q-1) and ratio == formula
        okfix = True; maxTheta = 0.0
        for g in S:
            fixed = [l for l in nz if ((l[0]*g[0]+l[1]*g[2]) % q, (l[0]*g[1]+l[1]*g[3]) % q) == l]
            okfix &= len(fixed) == q-1
            # no two independent fixed covectors
            okfix &= all((l[0]*m[1]-l[1]*m[0]) % q == 0 for l in fixed for m in fixed)
            for a in vecs[:q]:                    # sample translations
                for b in vecs[:q]:
                    for (r, s) in ((1, 0), (0, 1), (1, 1), (2 % q, 1)):
                        v = (r*a[0]+s*b[0], r*a[1]+s*b[1])
                        maxTheta = max(maxTheta, abs(sum(w[(l[0]*v[0]+l[1]*v[1]) % q] for l in fixed)))
        print("A: q=%d |D|=%d  |S|/|H| = %s (%.4f) in [1/q,1/(q-1)]=[%.4f,%.4f], matches formula: %s;  fixed-covector structure on S: %s;  max|Theta| on S = %.3f <= q-1 = %d" % (q, k, ratio, float(ratio), 1/q, 1/(q-1), okS, okfix, maxTheta, q-1))
# ---------- B
for q in (3, 5):
    G = gl2(q); w = [cmath.exp(2j*math.pi*t/q) for t in range(q)]
    vecs = [(x, y) for x in range(q) for y in range(q)]; nz = [v for v in vecs if v != (0, 0)]
    bad = 0; badPi = 0
    for g in G:
        fixedcov = [l for l in nz if ((l[0]*g[0]+l[1]*g[2]) % q, (l[0]*g[1]+l[1]*g[3]) % q) == l]
        fixedvec = [v for v in nz if ((g[0]*v[0]+g[1]*v[1]) % q, (g[2]*v[0]+g[3]*v[1]) % q) == v]
        badPi += len(fixedcov) != len(fixedvec)
        for a in vecs:
            pts = sum(1 for x in vecs if ((g[0]*x[0]+g[1]*x[1]+a[0]) % q, (g[2]*x[0]+g[3]*x[1]+a[1]) % q) == x)
            th = sum(w[(l[0]*a[0]+l[1]*a[1]) % q] for l in fixedcov)
            bad += abs(pts - (1 + th)) > 1e-9
    print("B: q=%d  permutation char on q^2 points vs 1+Theta_(1,0): %d mismatches; Pi(vectors) vs Pi(covectors): %d mismatches" % (q, bad, badPi))
# ---------- C
rows = [("1000", "8", ".238411106564528", ".224462727191775", ".220984808377546", "-.003477918814229"),
        ("10000", "74", ".348215958608301", ".333984478951720", ".332738644048495", "-.001245834903225"),
        ("100000", "642", ".470037418279372", ".455702882417048", ".462009968978460", ".006307086561413"),
        ("1000000", "5123", ".559159626385042", ".544817732717414", ".551574249341470", ".006756516624055"),
        ("10000000", "43693", ".635668155628983334", ".621325384268749197", ".628123776877336545", ".00679839260858734814")]
for B, act, mean, iv, av, corr in rows:
    d = Dc(av) - Dc(iv)
    print("C: B=%s  actual-independent variance = %s ; printed signed correction %s ; diff %.2e" % (B, d, corr, float(d - Dc(corr))))
print("C: decade-sum (L=1e6..1e7): tail abs + cross abs =", Dc(".0000302460956723039520") + Dc(".000877288527272641375"), "printed .000907534622944945328")
print("C: ratios tail", Dc(".0000302460956723039520")/Dc(".00013921563176459540"), "cross", Dc(".000877288527272641375")/Dc(".00212386382972355107"), "(printed .21726, .41306)")
print("C: 'above cutoff' pieces tail+cross =", Dc(".00000423768858969708969") + Dc(".00000589418265228378866"), "vs printed full absolute above m=10000: .0000132388090107460301 (third piece not defined in the note)")
# decade table
dec = {  # m -> list of (L, count, E, D, R) for L = 1e6, 1e5, 1e4, 1e3, 0
 2: [(20609, 9.29453127491E-7, 3.34087810122E-7, 2.78206237801), (2440, 2.72828358063E-6, 5.36935492815E-6, .508121295227), (304, 4.75101087968E-6, 7.24664089079E-5, .0655615608841), (37, .000132882641645, .000150408128032, .883480456702), (4, 5.46001091655E-5, .00120074268179, .0454719483147)],
 3: [(12990, 4.63330334279E-8, 1.63512833148E-7, .283360226449), (1488, 9.48573399361E-8, 3.12599156731E-6, .0303447203530), (184, 8.69809716852E-5, 3.59284454343E-5, 2.42095004763), (19, 2.02957898354E-6, 4.94877697685E-5, .0410117286156), (4, .000223298255359, .00241138909299, .0926015034272)]}
cum = {2: (23394, 1.42932066146e-3), 3: (14685, 2.50009481260e-3)}
for m, lst in dec.items():
    cnt = sum(x[0] for x in lst); Ds = sum(x[2] for x in lst)
    Rok = max(abs(E/Dd - R)/R for (_, E, Dd, R) in lst)
    print("C: m=%d  decade counts sum %d (printed cumulative %d); decade D sum %.11e (printed cumulative %.11e); max rel error of R = E/D: %.1e" % (m, cnt, cum[m][0], Ds, cum[m][1], Rok))
decay = [(2, .00165175167039, .000964081494216, .00231718685654, .000578003295944, .249441815325, .603030741544), (3, .000307989188018, .000215251093906, .00176804738831, .000404367200880, .228708349987, .640717979306),
         (17, .00200749525221, .000528933390070, .00167670815815, .000487752934612, .290899124121, .536257586385), (39, .000736654736891, .000195872637544, .000793789848001, .000277357196364, .349408848025, .456666101644),
         (51, .00143928498575, .000447710911792, .00131414458797, .000506347692204, .385305922071, .414194315921)]
for m, oa, na, on, nn, nr, ne in decay:
    print("C: m=%d noiseRatio %.9f vs new/old %.9f ; noiseExponent %.9f vs -log10(ratio) %.9f" % (m, nr, nn/on, ne, -math.log10(nr)))
