"""Independent check of notes/KUMMER_RELATIVE_CHARACTER_COST_2026-11-29.md (owner, 9a592f7).
A: exact two-primary consequences of G(z)=N(z)/((4-z)(8-z)) (tail laws, E W^s = G(2^(s-1)), E W, E W^2, Pr(W>0), Pr(W>=2^R)).
B: Haar identities E n_k = sum_{i<=k} q^-i, E B_{q^k} = 1, E D_{q^k} = (1-q^-k)/(q^k (q-1)), E R_q = q^-2, by Monte Carlo in the odd affine Haar model (q=3).
C: representation claims for G=(F_q^2 + F_q^2) x| GL_2(F_q), q = 3, 5: C_q=(Pi+(q-1)Theta_{1,0})/q and A_q=(sum_k Theta_{k,1})/q pointwise on Q (here Q = coker(g-1|a), u=[b]);
   <Theta_{r,s},Theta_{r',s'}> = 1 iff [r:s]=[r':s'] else 0 (irreducible, inequivalent); <Pi,Theta>=0; hence L(R_q) = 2(q^2-1)/q, L(C_q/(q-1)) = q+1.
usage: python3 pr92_relative_character_check.py [mc_samples]"""
import sys, cmath, math, random, itertools
from fractions import Fraction as Fr

# ---------- A
N = [Fr(0), Fr(20), Fr(-3,2), Fr(23,8), Fr(-7,8), Fr(15,32), Fr(9,256), Fr(-3,512), Fr(17,8192), Fr(-3,16384), Fr(17,262144), Fr(-3,524288), Fr(1,524288)]
M = 80
c = [Fr(1,4)*(Fr(1,4**(k+1)) - Fr(1,8**(k+1))) for k in range(M+1)]
p = [sum(N[j]*c[k-j] for j in range(len(N)) if 0 <= k-j) for k in range(M+1)]
def Gz(z): return sum(N[j]*z**j for j in range(len(N)))/((4-z)*(8-z))
ok = True
for R in range(11, 40):
    # tails beyond M are geometric: use the closed form p_r = A/4^r + B/8^r for r>M, exact partial sums
    A, B = Fr(177,4), Fr(-5376)
    tail_I   = sum(p[r] for r in range(R, M+1)) + A*Fr(1,4**(M+1))*Fr(4,3) + B*Fr(1,8**(M+1))*Fr(8,7)
    mom_I    = sum(p[r]*2**r for r in range(R, M+1)) + A*Fr(1,2**(M+1))*2 + B*Fr(1,4**(M+1))*Fr(4,3)
    tail_W   = sum(p[r]*Fr(1,2**r) for r in range(R, M+1)) + A*Fr(1,8**(M+1))*Fr(8,7) + B*Fr(1,16**(M+1))*Fr(16,15)
    ok &= tail_I == Fr(59,4**R) - Fr(6144,8**R) if R <= M else True
    ok &= mom_I == Fr(177,2)/2**R - Fr(7168,4**R)
    ok &= tail_W == Fr(354,7)/8**R - Fr(28672,5)/16**R
print("A: tail laws Pr(I>=2^R), E[I 1(I>=2^R)], Pr(W>=2^R), R=11..39:", "PASS" if ok else "FAIL")
print("A: E W = G(1) =", Gz(Fr(1)), " E W^2 = G(2) =", Gz(Fr(2)), " Pr(W>0) = G(1/2) =", Gz(Fr(1,2)), float(Gz(Fr(1,2))))
for s in (0.5, 1.5, 2.5):
    z = 2**(s-1); direct = sum(float(p[r])*2**(r*s)*2.0**(-r) for r in range(M+1)); nz = sum(float(N[j])*z**j for j in range(13))/((4-z)*(8-z))
    print("A: E W^s, s=%.1f: direct %.10f  G(2^(s-1)) %.10f" % (s, direct, nz))

# ---------- B
def val(x, q):
    if x == 0: return 99
    v = 0
    while x % q == 0: x //= q; v += 1
    return v
def d2(cols, q):          # v_q of gcd of the 2x2 minors of the 2 x m integer matrix with columns `cols`
    best = 99
    for (a, b), (c_, d) in itertools.combinations(cols, 2):
        best = min(best, val(a*d - b*c_, q))
    return best
def sample(q, K):
    Q = q**K
    while True:
        g = [random.randrange(Q) for _ in range(4)]
        if (g[0]*g[3]-g[1]*g[2]) % q: break
    a = (random.randrange(Q), random.randrange(Q)); b = (random.randrange(Q), random.randrange(Q))
    cols = [(g[0]-1, g[2]), (g[1], g[3]-1), a]
    return cols, b, q**K
def mc(q, T, kmax=3, K=7):
    sums = {k: [0.0, 0.0, 0.0] for k in range(1, kmax+1)}; sumR = 0.0
    for _ in range(T):
        cols, b, Q = sample(q, K)
        for k in range(1, kmax+1):
            qk = q**k
            Lc = cols + [(qk, 0), (0, qk)]
            n_k = q**d2(Lc, q) if False else None
            # |Z^2 / L| = q^(v of gcd of 2x2 minors of L)
            idx = d2(Lc, q); n_k = q**idx
            inL = d2(Lc + [b], q) == idx
            B = n_k if inL else 0
            sums[k][0] += n_k; sums[k][1] += B; sums[k][2] += (n_k - B)/qk
        # R_q: d = dim Q/qQ
        Lc = cols + [(q, 0), (0, q)]; idx = d2(Lc, q); dd = idx
        inL = d2(Lc + [b], q) == idx
        sumR += 0 if inL else q**(dd-1)
    print("B: q=%d, %d samples (Monte Carlo; sd of E B about 1/sqrt(T) times a few)" % (q, T))
    for k in range(1, kmax+1):
        print("   k=%d  E n_k %.4f (exact %.4f)   E B %.4f (1)   E D %.5f (exact %.5f)" % (k, sums[k][0]/T, sum(q**-i for i in range(k+1)), sums[k][1]/T, sums[k][2]/T, (1-q**-k)/(q**k*(q-1))))
    print("   E R_q %.5f (exact %.5f)" % (sumR/T, 1/q**2))
T = int(sys.argv[1]) if len(sys.argv) > 1 else 60000
random.seed(20261129)
mc(3, T); mc(5, T//2)

# ---------- C
def rep_check(q):
    w = [cmath.exp(2j*math.pi*t/q) for t in range(q)]
    vecs = [(x, y) for x in range(q) for y in range(q)]
    nz = [v for v in vecs if v != (0, 0)]
    gl = [(a, b, c_, d) for a in range(q) for b in range(q) for c_ in range(q) for d in range(q) if (a*d-b*c_) % q]
    pts = [(1, 0)] + [(k, 1) for k in range(q)] ; allrs = [(r, s) for r in range(q) for s in range(q) if (r, s) != (0, 0)]
    # projective classes of (r,s)
    def proj(r, s):
        for t in range(1, q):
            if (r*t) % q == 1 and r: return (1, (s*t) % q)
        t = pow(s, -1, q); return (0, 1) if r == 0 else None
    def cls(r, s):
        if r % q: t = pow(r, -1, q); return (1, (s*t) % q)
        return (0, 1)
    labels = [(1, 0)] + [(k, 1) for k in range(q)]
    nlab = len(labels)
    acc = [[0j]*nlab for _ in range(nlab)]; accPiTh = [0j]*nlab; accPiPi = 0.0; accTh_self_dim = 0
    maxdev_C = maxdev_A = 0.0
    for g in gl:
        fixed = [l for l in nz if ((l[0]*g[0]+l[1]*g[2]) % q, (l[0]*g[1]+l[1]*g[3]) % q) == l]   # lambda g = lambda, lambda row vector
        Pi = len(fixed)
        for a in vecs:
            for b in vecs:
                th = []
                for (r, s) in labels:
                    v = (r*a[0]+s*b[0], r*a[1]+s*b[1])
                    th.append(sum(w[(l[0]*v[0]+l[1]*v[1]) % q] for l in fixed))
                for i in range(nlab):
                    ti = th[i]
                    accPiTh[i] += Pi*ti.conjugate()
                    for j in range(i, nlab): acc[i][j] += ti*th[j].conjugate()
                accPiPi += Pi*Pi
                # Q = coker(g-1 | a):  characters = fixed lambda with lambda.a = 0 ; C_q = #, A_q = sum chi(u=b)
                C = sum(1 for l in fixed if (l[0]*a[0]+l[1]*a[1]) % q == 0)
                A = sum(w[(l[0]*b[0]+l[1]*b[1]) % q] for l in fixed if (l[0]*a[0]+l[1]*a[1]) % q == 0)
                C2 = (Pi + (q-1)*th[0])/q; A2 = sum(th[1+k] for k in range(q))/q
                maxdev_C = max(maxdev_C, abs(C-C2)); maxdev_A = max(maxdev_A, abs(A-A2))
    Gord = len(gl)*q**4
    print("C: q=%d |G|=%d   max|C_q - (Pi+(q-1)Th_10)/q| = %.2e   max|A_q - sum_k Th_k1/q| = %.2e" % (q, Gord, maxdev_C, maxdev_A))
    gram = [[(acc[i][j] if j >= i else acc[j][i].conjugate())/Gord for j in range(nlab)] for i in range(nlab)]
    print("   Gram matrix of Theta_(1,0), Theta_(k,1), k=0..%d (rounded): diagonal %s, max off-diagonal %.2e" % (q-1, [round(gram[i][i].real, 6) for i in range(nlab)], max(abs(gram[i][j]) for i in range(nlab) for j in range(nlab) if i != j)))
    print("   <Pi,Theta> max |.| = %.2e;  <Pi,Pi> = %.4f (Pi is inflated from GL_2, so disjoint from Theta; degree %d)" % (max(abs(x/Gord) for x in accPiTh), accPiPi/Gord, q*q-1))
    LR = ((q*q-1) + (q-1)*(q*q-1) + q*(q*q-1))/q**2; LC = ((q*q-1)+(q-1)*(q*q-1))/(q*(q-1))
    print("   L(R_q) = %.6f vs 2(q^2-1)/q = %.6f;  L(C_q/(q-1)) = %.6f vs q+1 = %d" % (LR, 2*(q*q-1)/q, LC, q+1))
rep_check(3)
if len(sys.argv) > 2 and sys.argv[2] == "q5": rep_check(5)
