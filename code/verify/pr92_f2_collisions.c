/* Empirical law of r = v2(#J(F_p)) - v2(ord_p(P)) for J: y^2=x^3-2x^2+2x, P=(1,1),
   over all odd primes p <= X (X < 2^31).  I_2 = 2^r is the 2-part of the residual index.
   Usage: ./a.out X part nparts   (primes are dealt round-robin to parts).  Plain BSGS for the
   group order via BSGS on P; if the Hasse window then holds several candidates (ord_p(P) <= 4 sqrt p) a
   second point Q of large order is used instead, so no prime is dropped except when 50 points fail. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef int64_t i64; typedef uint64_t u64;
static i64 p;
typedef struct { i64 x, y; int inf; } Pt;
static i64 inv(i64 a) { i64 t = 0, nt = 1, r = p, nr = a % p; if (nr < 0) nr += p;
  while (nr) { i64 q = r / nr, tmp = t - q * nt; t = nt; nt = tmp; tmp = r - q * nr; r = nr; nr = tmp; }
  return t < 0 ? t + p : t; }
static Pt add(Pt A, Pt B) {
  if (A.inf) return B; if (B.inf) return A;
  i64 lam;
  if (A.x == B.x) {
    if ((A.y + B.y) % p == 0) { Pt O = {0, 0, 1}; return O; }
    i64 num = (3 * A.x % p * A.x % p - 4 * A.x % p + 2 + 2 * p) % p;  /* 3x^2 + 2*a2*x + a4 */
    lam = num * inv(2 * A.y % p) % p;
  } else lam = ((B.y - A.y) % p + p) % p * inv(((B.x - A.x) % p + p) % p) % p;
  i64 x3 = ((lam * lam % p + 2 - A.x - B.x) % p + 2 * p) % p;
  i64 y3 = ((lam * ((A.x - x3 + p) % p) % p - A.y) % p + p) % p;
  Pt R = {x3, y3, 0}; return R;
}
static Pt neg(Pt A) { if (!A.inf) A.y = (p - A.y) % p; return A; }
static Pt mul(i64 n, Pt A) { Pt R = {0, 0, 1}; while (n) { if (n & 1) R = add(R, A); A = add(A, A); n >>= 1; } return R; }
#define TS 4096
static u64 tk[TS]; static int tv[TS]; static int tused[TS];
static u64 key(Pt A) { return A.inf ? ~0ULL : ((u64)A.x << 32) | (u64)A.y; }
static int look(u64 k) { u64 h = (k * 0x9E3779B97F4A7C15ULL) >> 52; while (tused[h]) { if (tk[h] == k) return tv[h]; h = (h + 1) & (TS - 1); } return -1; }
static int put(u64 k, int v) { u64 h = (k * 0x9E3779B97F4A7C15ULL) >> 52; while (tused[h]) { if (tk[h] == k) return 0; h = (h + 1) & (TS - 1); } tused[h] = 1; tk[h] = k; tv[h] = v; return 1; }

static i64 pw(i64 b, i64 e) { i64 r = 1; b %= p; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return r; }
static int sqrtmod(i64 a, i64 *out) { a %= p; if (a == 0) { *out = 0; return 1; } if (pw(a, (p - 1) / 2) != 1) return 0;
  i64 q = p - 1; int S = 0; while (!(q & 1)) { q >>= 1; S++; } i64 z = 2; while (pw(z, (p - 1) / 2) != p - 1) z++;
  i64 M = S, c = pw(z, q), t = pw(a, q), R = pw(a, (q + 1) / 2);
  while (t != 1) { i64 i = 0, tt = t; while (tt != 1) { tt = tt * tt % p; i++; } i64 b = c; for (i64 k = 0; k < M - i - 1; k++) b = b * b % p;
    M = i; c = b * b % p; t = t * c % p; R = R * b % p; } *out = R; return 1; }
static int bsgs(Pt Q, i64 *Nout) {
  i64 B = (i64)(2 * sqrt((double)p)) + 1; i64 W = 2 * B + 1; int m = (int)sqrt((double)W) + 1;
  memset(tused, 0, sizeof tused); Pt c = {0, 0, 1};
  for (int j = 0; j < m; j++) { if (j > 0 && c.inf) return 0; if (!put(key(c), j)) return 0; c = add(c, Q); }
  Pt G = mul(m, Q), nG = neg(G);
  Pt cur = add(mul(p + 1, Q), mul(B, Q)); int hits = 0; i64 aa = -1;
  for (i64 i = 0; i * m < W; i++) { int j = look(key(cur)); if (j >= 0 && i * m + j <= 2 * B) { hits++; aa = i * m + j; } cur = add(cur, nG); }
  if (hits != 1) return 0; *Nout = p + 1 - (aa - B); return 1;
}

/* ---------- polynomials mod p, degree <= 6 ---------- */
typedef struct { int d; i64 c[16]; } Poly;
static Poly ptrim(Poly a) { while (a.d >= 0 && a.c[a.d] % p == 0) a.d--; for (int i = 0; i <= a.d; i++) a.c[i] = ((a.c[i] % p) + p) % p; return a; }
static Poly pmonic(Poly a) { a = ptrim(a); if (a.d < 0) return a; i64 iv = inv(a.c[a.d]); for (int i = 0; i <= a.d; i++) a.c[i] = a.c[i] * iv % p; return a; }
static void pdivmod(Poly a, Poly f, Poly *q, Poly *r) { /* f monic */
  a = ptrim(a); Poly Q; Q.d = -1; memset(Q.c, 0, sizeof Q.c);
  while (a.d >= f.d && a.d >= 0) { i64 co = a.c[a.d]; int sh = a.d - f.d; if (sh > Q.d) Q.d = sh; Q.c[sh] = co;
    for (int i = 0; i <= f.d; i++) a.c[i + sh] = ((a.c[i + sh] - co * f.c[i]) % p + p) % p; a = ptrim(a); if (a.d < 0) break; }
  if (q) *q = Q; if (r) *r = a; }
static Poly pmulmod(Poly a, Poly b, Poly f) { Poly r; r.d = a.d + b.d; memset(r.c, 0, sizeof r.c); if (a.d < 0 || b.d < 0) { r.d = -1; return r; }
  i64 t[16]; memset(t, 0, sizeof t);
  for (int i = 0; i <= a.d; i++) for (int j = 0; j <= b.d; j++) t[i + j] = (t[i + j] + a.c[i] * b.c[j]) % p;
  for (int i = 0; i <= r.d; i++) r.c[i] = t[i]; Poly rem; pdivmod(r, f, 0, &rem); return rem; }
static Poly ppowmod(Poly b, i64 e, Poly f) { Poly r; r.d = 0; memset(r.c, 0, sizeof r.c); r.c[0] = 1; Poly base; pdivmod(b, f, 0, &base);
  while (e) { if (e & 1) r = pmulmod(r, base, f); base = pmulmod(base, base, f); e >>= 1; } return r; }
static Poly pgcd(Poly a, Poly b) { a = pmonic(a); b = pmonic(b); while (b.d >= 0) { Poly r; pdivmod(a, b, 0, &r); a = b; b = pmonic(r); } return pmonic(a); }
static void proots(Poly f, i64 *rts, int *nr, int depth) {
  f = pmonic(f); if (f.d <= 0) return;
  if (f.d == 1) { rts[(*nr)++] = (p - f.c[0]) % p; return; }
  for (i64 a = 0; a < 50; a++) {
    Poly g; g.d = 1; memset(g.c, 0, sizeof g.c); g.c[0] = a; g.c[1] = 1;
    Poly t = ppowmod(g, (p - 1) / 2, f); t.c[0] = (t.c[0] + p - 1) % p; if (t.d < 0) { t.d = 0; t.c[0] = p - 1; }
    Poly h = pgcd(f, t); if (h.d > 0 && h.d < f.d) { Poly qq; pdivmod(f, h, &qq, 0); proots(h, rts, nr, depth + 1); proots(qq, rts, nr, depth + 1); return; } }
}
static int sextic_roots(i64 *rts) {
  Poly h; h.d = 6; memset(h.c, 0, sizeof h.c);
  i64 co[7] = {-54, 162, -189, 100, -15, -6, 1}; for (int i = 0; i < 7; i++) h.c[i] = ((co[i] % p) + p) % p;
  Poly x; x.d = 1; memset(x.c, 0, sizeof x.c); x.c[1] = 1;
  Poly xp = ppowmod(x, p, h); /* x^p mod h */
  Poly diff = xp; if (diff.d < 1) diff.d = 1; diff.c[1] = (diff.c[1] + p - 1) % p; diff = ptrim(diff);
  Poly g = pgcd(h, diff); int nr = 0; if (g.d >= 1) proots(g, rts, &nr, 0); return nr; }
static int isqr(i64 a) { a %= p; if (a < 0) a += p; return a == 0 || pw(a, (p - 1) / 2) == 1; }
/* discrete log in <T0> of order q: returns lambda in [0,q) or -1 */
static i64 dlog_q(Pt T0, Pt W, i64 q) {
  if (W.inf) return 0; int m = (int)sqrt((double)q) + 1; memset(tused, 0, sizeof tused);
  Pt c = {0, 0, 1}; for (int j = 0; j < m; j++) { put(key(c), j); c = add(c, T0); }
  Pt G = neg(mul(m, T0)); Pt cur = W;
  for (i64 i = 0; i <= m; i++) { int j = look(key(cur)); if (j >= 0) return (i * m + j) % q; cur = add(cur, G); }
  return -1; }
int main(int argc, char **argv) {
  i64 X = atoll(argv[1]); int part = atoi(argv[2]), nparts = atoi(argv[3]); i64 X2 = 2 * X;
  char *s = calloc(X2 + 1, 1); for (i64 i = 2; i * i <= X2; i *= 1) { if (i * i > X2) break; if (!s[i]) for (i64 j = i * i; j <= X2; j += i) s[j] = 1; i++; }
  i64 QMIN = (i64)pow((double)X, 0.25), QMAX = (i64)(sqrt((double)X2)) + 1;
  long idx = 0, total = 0, skipped = 0, noncyc = 0, nevents = 0; Pt P0 = {1, 1, 0};
  for (i64 q0 = X + 1; q0 <= X2; q0++) { if (s[q0]) continue; if ((idx++ % nparts) != part) continue; p = q0; total++;
    if (p == 23 || p < 5) continue;
    i64 N; int ok = bsgs(P0, &N);
    if (!ok) { i64 x = 2; int tries = 0;
      while (!ok && tries < 50) { i64 rhs = ((x * x % p * x - 2 * x * x % p + 2 * x) % p + 2 * p) % p, y; x++;
        if (rhs == 0 || !sqrtmod(rhs, &y)) continue; Pt Q = {x - 1, y, 0}; tries++; ok = bsgs(Q, &N); } }
    if (!ok) { skipped++; continue; }
    i64 qs[40]; int nq = 0; i64 m = N;
    for (i64 l = 2; l * l <= m; l += (l == 2 ? 1 : 2)) if (m % l == 0) { while (m % l == 0) m /= l; if (l > QMIN && l <= QMAX) qs[nq++] = l; }
    if (m > 1 && m > QMIN && m <= QMAX) qs[nq++] = m;
    if (!nq) continue;
    i64 rts[8]; int nr = sextic_roots(rts);
    /* eligible points */
    Pt U[16]; int nu = 0;
    for (int i = 0; i < nr; i++) { i64 x = rts[i];
      i64 A = 2 * ((1 - x + p) % p) % p * x % p * ((2 - x + 2 * p) % p) % p; if (A == 0 || !isqr(A)) continue;
      i64 B = ((x * x % p * x - 2 * x * x % p + 2 * x) % p + 2 * p) % p; if (!isqr(B)) continue; i64 y; if (!sqrtmod(B, &y)) continue;
      Pt u1 = {x, y, 0}; U[nu++] = u1; if (y != 0) { Pt u2 = {x, p - y, 0}; U[nu++] = u2; } }
    printf("P %lld %d %d\n", (long long)p, nr, nu);
    if (!nu) continue;
    double lg = log((double)p);
    for (int a = 0; a < nq; a++) { i64 q = qs[a];
      /* find G with (N/q)G != O */
      Pt T0; int found = 0;
      for (i64 x = 2; x < 400 && !found; x++) { i64 rhs = ((x * x % p * x - 2 * x * x % p + 2 * x) % p + 2 * p) % p, y; if (rhs == 0 || !sqrtmod(rhs, &y)) continue;
        Pt G = {x, y, 0}; Pt W = mul(N / q, G); if (!W.inf) { T0 = W; found = 1; } }
      if (!found) { noncyc++; printf("N %lld %lld\n", (long long)p, (long long)q); continue; }
      i64 lamP = dlog_q(T0, mul(N / q, P0), q); if (lamP < 0) { printf("D %lld %lld\n", (long long)p, (long long)q); continue; }
      /* group U's by xi */
      i64 xi[16]; int cnt[16]; int ng = 0, zc = 0;
      for (int i = 0; i < nu; i++) { i64 lamU = dlog_q(T0, mul(N / q, U[i]), q); if (lamU < 0) { printf("D %lld %lld\n", (long long)p, (long long)q); ng = -1; break; }
        if (lamU == 0 && lamP == 0) { zc++; continue; }
        i64 id; if (lamP == 0) id = q; else { i64 t = (q - lamU) % q; /* -lamU */
          /* inverse of lamP mod q */ i64 a0 = lamP, b0 = q, x0 = 1, x1 = 0; while (b0) { i64 qq = a0 / b0, tt = a0 - qq * b0; a0 = b0; b0 = tt; tt = x0 - qq * x1; x0 = x1; x1 = tt; }
          i64 ip = ((x0 % q) + q) % q; id = t * ip % q; }
        int g = -1; for (int k = 0; k < ng; k++) if (xi[k] == id) g = k; if (g < 0) { xi[ng] = id; cnt[ng] = 0; g = ng++; } cnt[g]++; }
      if (ng < 0) continue;
      if (zc) printf("Z %lld %lld %d %.6f\n", (long long)q, (long long)p, zc, lg);
      for (int k = 0; k < ng; k++) { printf("E %lld %lld %d %d %.6f\n", (long long)q, (long long)xi[k], cnt[k], (int)(p & 0x7fffffff), lg); nevents++; }
    }
  }
  fprintf(stderr, "#total %ld skipped %ld noncyc %ld events %ld\n", total, skipped, noncyc, nevents);
  return 0; }
