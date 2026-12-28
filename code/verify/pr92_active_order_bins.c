/* Independent C replication of the owner's Magma diagnostic code/magma/problem_h_active_order_bins.m (a9b74fb, unexecuted there) for
   J: y^2 = x^3 - 2x^2 + 2x, P = (1,1), candidate x-coordinates = roots a of h(x) = x^6-6x^5-15x^4+100x^3-189x^2+162x-54 with
   2(1-a)a(2-a) a nonzero square and a^3-2a^2+2a a square (U = (a, b)); accessible iff U in <P_bar>.  Primes 5 <= p <= B except 23.
   Usage: ./a.out B part nparts out_prefix.  Writes <prefix>.sums (raw accumulators) and <prefix>.tsv (p d c, eligible primes only; c = #accessible x-coordinates).
   Everything is plain 64-bit integer arithmetic (p < 2^31) with affine addition; group order by BSGS in the Hasse window with a fallback point
   when the window holds several candidates; brute force for p < 1000 and a brute-force accessibility cross-check for p <= 3000. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef int64_t i64; typedef long double LD;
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
    i64 num = (3 * A.x % p * A.x % p - 4 * A.x % p + 2 + 2 * p) % p;
    lam = num * inv(2 * A.y % p) % p;
  } else lam = ((B.y - A.y) % p + p) % p * inv(((B.x - A.x) % p + p) % p) % p;
  i64 x3 = ((lam * lam % p + 2 - A.x - B.x) % p + 2 * p) % p;
  i64 y3 = ((lam * ((A.x - x3 + p) % p) % p - A.y) % p + p) % p;
  Pt R = {x3, y3, 0}; return R;
}
static Pt neg(Pt A) { if (!A.inf) A.y = (p - A.y) % p; return A; }
static Pt mul(i64 n, Pt A) { Pt R = {0, 0, 1}; while (n) { if (n & 1) R = add(R, A); A = add(A, A); n >>= 1; } return R; }
#define TSB 15
#define TS (1 << TSB)
static uint64_t tk[TS]; static int tv[TS]; static int tused[TS];
static uint64_t key(Pt A) { return A.inf ? ~0ULL : ((uint64_t)A.x << 32) | (uint64_t)A.y; }
static int look(uint64_t k) { uint64_t h = (k * 0x9E3779B97F4A7C15ULL) >> (64 - TSB); while (tused[h]) { if (tk[h] == k) return tv[h]; h = (h + 1) & (TS - 1); } return -1; }
static int put(uint64_t k, int v) { uint64_t h = (k * 0x9E3779B97F4A7C15ULL) >> (64 - TSB); while (tused[h]) { if (tk[h] == k) return 0; h = (h + 1) & (TS - 1); } tused[h] = 1; tk[h] = k; tv[h] = v; return 1; }
static i64 pw(i64 b, i64 e) { i64 r = 1; b %= p; if (b < 0) b += p; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return r; }
static int issq(i64 a) { a %= p; if (a < 0) a += p; return a == 0 || pw(a, (p - 1) / 2) == 1; }
static int sqrtmod(i64 a, i64 *out) { a %= p; if (a < 0) a += p; if (a == 0) { *out = 0; return 1; } if (pw(a, (p - 1) / 2) != 1) return 0;
  i64 q = p - 1; int S = 0; while (!(q & 1)) { q >>= 1; S++; } i64 z = 2; while (pw(z, (p - 1) / 2) != p - 1) z++;
  i64 M = S, c = pw(z, q), t = pw(a, q), R = pw(a, (q + 1) / 2);
  while (t != 1) { i64 i = 0, tt = t; while (tt != 1) { tt = tt * tt % p; i++; } i64 b = c; for (i64 k = 0; k < M - i - 1; k++) b = b * b % p;
    M = i; c = b * b % p; t = t * c % p; R = R * b % p; } *out = R; return 1; }
/* All N in the Hasse window with N*Q = O: baby steps detect ord(Q) < m exactly (then the candidates are the multiples of ord(Q)); otherwise the giant steps list every solution. */
static int cands(Pt Q, i64 *out, int maxout) {
  i64 B = (i64)(2 * sqrt((double)p)) + 1; i64 W = 2 * B + 1; int m = (int)sqrt((double)W) + 1; int cnt = 0;
  i64 lo = p + 1 - B, hi = p + 1 + B;
  memset(tused, 0, sizeof tused); Pt c = {0, 0, 1};
  for (int j = 0; j < m; j++) { if (j > 0 && c.inf) { for (i64 n = lo; n <= hi; n++) if (n % j == 0) { if (cnt < maxout) out[cnt] = n; cnt++; } return cnt; } put(key(c), j); c = add(c, Q); }
  Pt G = mul(m, Q), nG = neg(G); Pt cur = add(mul(p + 1, Q), mul(B, Q));
  for (i64 i = 0; i * m < W; i++) { int j = look(key(cur)); if (j >= 0 && i * m + j <= 2 * B) { i64 aa = i * m + j; if (cnt < maxout) out[cnt] = p + 1 - (aa - B); cnt++; } cur = add(cur, nG); }
  return cnt;
}
static long bruteCount = 0;
static i64 groupN(void) {
  if (p < 1000) { i64 N = 1; for (i64 x = 0; x < p; x++) { i64 c = ((x * x % p * x - 2 * x * x % p + 2 * x) % p + p) % p; N += c == 0 ? 1 : (pw(c, (p - 1) / 2) == 1 ? 2 : 0); } return N; }
  static i64 cur[4096], nxt[4096]; Pt P0 = {1, 1, 0}; int nc = cands(P0, cur, 4096); if (nc > 4096) { fprintf(stderr, "too many candidates at %lld\n", (long long)p); exit(1); }
  i64 x = 2; int tries = 0;
  while (nc != 1 && tries < 400) { i64 rhs = ((x * x % p * x - 2 * x * x % p + 2 * x) % p + 2 * p) % p, y; x++;
    if (rhs == 0 || !sqrtmod(rhs, &y)) continue; Pt Q = {x - 1, y, 0}; tries++;
    static i64 tmp[4096]; int nt = cands(Q, tmp, 4096); int nn = 0;
    for (int i = 0; i < nc; i++) for (int j = 0; j < nt && j < 4096; j++) if (cur[i] == tmp[j]) { nxt[nn++] = cur[i]; break; }
    memcpy(cur, nxt, nn * sizeof(i64)); nc = nn; }
  if (nc != 1) { /* small group exponent: the Hasse window keeps several multiples of the exponent; count by brute force with a squares sieve */
    static unsigned char *sq = 0; static i64 sqcap = 0; if (sqcap < p) { free(sq); sq = malloc(p + 1); sqcap = p; }
    memset(sq, 0, p); for (i64 t = 0; t < p; t++) sq[t * t % p] = 1; bruteCount++;
    i64 N = 1; for (i64 x2 = 0; x2 < p; x2++) { i64 c = ((x2 * x2 % p * x2 - 2 * x2 * x2 % p + 2 * x2) % p + p) % p; N += c == 0 ? 1 : (sq[c] ? 2 : 0); }
    return N; }
  return cur[0];
}
/* ---- polynomials over F_p, degree <= 12 ---- */
typedef struct { int n; i64 c[14]; } Poly;   /* n = degree, -1 for zero */
static void trim(Poly *a) { while (a->n >= 0 && a->c[a->n] % p == 0) a->n--; for (int i = 0; i <= a->n; i++) { a->c[i] %= p; if (a->c[i] < 0) a->c[i] += p; } }
static void pmonic(Poly *a) { trim(a); if (a->n < 0) return; i64 iv = inv(a->c[a->n]); for (int i = 0; i <= a->n; i++) a->c[i] = a->c[i] * iv % p; }
static Poly pmod(Poly a, const Poly *m) { /* m monic */
  trim(&a); while (a.n >= m->n) { i64 t = a.c[a.n]; for (int j = 0; j <= m->n; j++) a.c[a.n - m->n + j] = ((a.c[a.n - m->n + j] - t * m->c[j]) % p + p) % p; trim(&a); } return a; }
static Poly pmulmod(const Poly *a, const Poly *b, const Poly *m) { Poly r; memset(&r, 0, sizeof r); r.n = a->n + b->n; if (a->n < 0 || b->n < 0) { r.n = -1; return r; }
  for (int i = 0; i <= a->n; i++) for (int j = 0; j <= b->n; j++) r.c[i + j] = (r.c[i + j] + a->c[i] * b->c[j]) % p; return pmod(r, m); }
static Poly ppowmod(Poly base, i64 e, const Poly *m) { Poly r; memset(&r, 0, sizeof r); r.n = 0; r.c[0] = 1; base = pmod(base, m);
  while (e) { if (e & 1) r = pmulmod(&r, &base, m); base = pmulmod(&base, &base, m); e >>= 1; } return r; }
static Poly pgcd(Poly a, Poly b) { trim(&a); trim(&b); while (b.n >= 0) { pmonic(&b); Poly r = pmod(a, &b); a = b; b = r; } pmonic(&a); return a; }
static Poly pdiv(Poly a, const Poly *m) { /* exact quotient, m monic */ Poly q; memset(&q, 0, sizeof q); q.n = a.n - m->n; trim(&a);
  while (a.n >= m->n) { i64 t = a.c[a.n]; q.c[a.n - m->n] = t; for (int j = 0; j <= m->n; j++) a.c[a.n - m->n + j] = ((a.c[a.n - m->n + j] - t * m->c[j]) % p + p) % p; trim(&a); } return q; }
static int nroots; static i64 roots[8];
static void split(Poly g) { pmonic(&g); if (g.n <= 0) return; if (g.n == 1) { roots[nroots++] = (p - g.c[0]) % p; return; }
  for (i64 a = 0;; a++) { Poly s; memset(&s, 0, sizeof s); s.n = 1; s.c[0] = a % p; s.c[1] = 1;
    Poly w = ppowmod(s, (p - 1) / 2, &g); w.c[0] = (w.c[0] + p - 1) % p; if (w.n < 0) w.n = 0; trim(&w);
    Poly f = pgcd(g, w); if (f.n > 0 && f.n < g.n) { Poly q = pdiv(g, &f); split(f); split(q); return; } }
}
static void findroots(void) {
  static const i64 hc[7] = {-54, 162, -189, 100, -15, -6, 1};
  Poly h; memset(&h, 0, sizeof h); h.n = 6; for (int i = 0; i <= 6; i++) h.c[i] = ((hc[i] % p) + p) % p;
  Poly x; memset(&x, 0, sizeof x); x.n = 1; x.c[1] = 1;
  Poly xp = ppowmod(x, p, &h); xp.c[1] = (xp.c[1] + p - 1) % p; if (xp.n < 1) xp.n = 1; trim(&xp);
  Poly g = pgcd(h, xp); nroots = 0; split(g);
}
/* ---- Moebius / phi ---- */
static int mob(int n) { int r = 1; for (int q = 2; q <= n; q++) if (n % q == 0) { n /= q; if (n % q == 0) return 0; r = -r; } return r; }
static int phi(int n) { int r = n; int m = n; for (int q = 2; q <= m; q++) if (m % q == 0) { while (m % q == 0) m /= q; r -= r / q; } return r; }
static int gcdi(int a, int b) { while (b) { int t = a % b; a = b; b = t; } return a; }
static i64 kernel(i64 *A, int na, int m) { i64 z = 0; for (int i = 0; i < na; i++) for (int j = 0; j < na; j++) { int df = (int)llabs(A[i] - A[j]); int t = m / gcdi(m, df); z += mob(t) * (phi(m) / phi(t)); } return z; }

#define KMAX 26
static long Cn[KMAX][7]; static LD Hs[KMAX][7], S1[KMAX][7], S2[KMAX][7], S3[KMAX][7], Wt[KMAX][7];
static long Nb[5][5]; static LD Mass[5][5], Weighted[5][5], Diag[5][5][5];
int main(int argc, char **argv) {
  i64 B = atoll(argv[1]); int part = atoi(argv[2]), nparts = atoi(argv[3]); char fn[512];
  char *s = calloc(B + 1, 1); for (i64 i = 2; i * i <= B; i++) if (!s[i]) for (i64 j = i * i; j <= B; j += i) s[j] = 1;
  snprintf(fn, sizeof fn, "%s.tsv", argv[4]); FILE *tsv = fopen(fn, "w");
  const int Ms[5] = {2, 3, 17, 39, 51}; const i64 bounds[5] = {1000, 10000, 100000, 1000000, 10000000};
  long examined = 0, eligible = 0, active = 0, coords = 0, idx = 0, bruteChecked = 0; LD mean = 0;
  for (i64 q = 5; q <= B; q++) {
    if (s[q] || q == 23) continue; if ((idx++ % nparts) != part) continue; p = q; examined++;
    findroots();
    i64 xs[8]; int nx = 0;
    for (int r = 0; r < nroots; r++) { i64 a = roots[r]; i64 g = 2 * ((1 - a + p) % p) % p * a % p * ((2 - a + p) % p) % p; i64 c = ((a * a % p * a - 2 * a * a % p + 2 * a) % p + p) % p;
      if (g != 0 && issq(g) && issq(c)) xs[nx++] = a; }
    if (!nx) continue; eligible++;
    i64 N = groupN(); Pt P0 = {1, 1, 0};
    i64 d = N; { i64 m = N; for (i64 f = 2; f * f <= m; f++) if (m % f == 0) { while (m % f == 0) m /= f; while (d % f == 0 && mul(d / f, P0).inf) d /= f; } if (m > 1) while (d % m == 0 && mul(d / m, P0).inf) d /= m; }
    if (!mul(d, P0).inf || N % d) { fprintf(stderr, "order error at %lld\n", (long long)p); return 1; }
    Pt U[8]; int cand = 0; for (int i = 0; i < nx; i++) { i64 b; sqrtmod(((xs[i] * xs[i] % p * xs[i] - 2 * xs[i] * xs[i] % p + 2 * xs[i]) % p + p) % p, &b); Pt u = {xs[i], b, 0}; if (mul(d, u).inf) U[cand++] = u; }
    i64 A[16]; int na = 0, cacc = 0;
    if (cand) { int m = (int)sqrt((double)d) + 1; memset(tused, 0, sizeof tused); Pt c = {0, 0, 1};
      for (int j = 0; j < m; j++) { put(key(c), j); c = add(c, P0); }  /* order d >= j+1 so keys distinct while j < d */
      Pt G = mul(m, P0), nG = neg(G);
      for (int i = 0; i < cand; i++) { Pt V = U[i]; for (i64 k = 0; k <= d / m; k++) { int j = look(key(V)); if (j >= 0) { i64 n = k * m + j; if (n < d && add(mul(n, P0), (Pt){0,0,1}).x == U[i].x && mul(n, P0).x == U[i].x && mul(n, P0).y == U[i].y) { A[na++] = n; A[na++] = (d - n) % d; cacc++; break; } } V = add(V, nG); } } }
    fprintf(tsv, "%lld %lld %d %lld %d\n", (long long)p, (long long)d, cacc, (long long)N, nx);
    if (p <= 3000) { /* brute-force check of the number of accessible x-coordinates */
      int found = 0; Pt Q = {0, 0, 1}; i64 seen[8]; int ns = 0;
      for (i64 n = 1; n < d; n++) { Q = add(Q, P0); if (!Q.inf) for (int i = 0; i < nx; i++) if (Q.x == xs[i]) { int dup = 0; for (int t = 0; t < ns; t++) if (seen[t] == xs[i]) dup = 1; if (!dup) { seen[ns++] = xs[i]; found++; } } }
      if (found != cacc) { fprintf(stderr, "brute mismatch at %lld: %d vs %d\n", (long long)p, found, cacc); return 1; } bruteChecked++; }
    coords += cacc; if (!na) continue;
    active++; if (cacc < 1 || cacc > 6 || na != 2 * cacc) { fprintf(stderr, "multiplicity error at %lld\n", (long long)p); return 1; }
    mean += (LD)na / d;
    int k = 0; while ((1LL << (k + 1)) <= d) k++; LD lp = logl((LD)p), w = 1.0L / d;
    Cn[k][cacc]++; Hs[k][cacc] += lp; S1[k][cacc] += w; S2[k][cacc] += w * w; S3[k][cacc] += w * w * w; Wt[k][cacc] += lp * w * w;
    int j = 0; while (p > bounds[j]) j++; int qq; double dd = (double)d, pd = (double)p;
    if (powl(dd, 4) < pd) qq = 0; else if (powl(dd, 3) < pd) qq = 1; else if (powl(dd, 2) < pd) qq = 2; else if (powl(dd, 4) < powl(pd, 3)) qq = 3; else qq = 4;
    Nb[j][qq]++; Mass[j][qq] += w * w; Weighted[j][qq] += lp * w * w;
    for (int a = 0; a < 5; a++) if (d % Ms[a] == 0) Diag[j][qq][a] += (LD)kernel(A, na, Ms[a]) * w * w;
  }
  snprintf(fn, sizeof fn, "%s.sums", argv[4]); FILE *o = fopen(fn, "w");
  fprintf(o, "totals %ld %ld %ld %ld %.20Lg %ld %ld\n", examined, eligible, active, coords, mean, bruteChecked, bruteCount);
  for (int k = 0; k < KMAX; k++) for (int c = 1; c <= 6; c++) if (Cn[k][c]) fprintf(o, "bin %d %d %ld %.20Lg %.20Lg %.20Lg %.20Lg %.20Lg\n", k, c, Cn[k][c], Hs[k][c], S1[k][c], S2[k][c], S3[k][c], Wt[k][c]);
  for (int j = 0; j < 5; j++) for (int q2 = 0; q2 < 5; q2++) { fprintf(o, "dec %d %d %ld %.20Lg %.20Lg", j, q2, Nb[j][q2], Mass[j][q2], Weighted[j][q2]); for (int a = 0; a < 5; a++) fprintf(o, " %.20Lg", Diag[j][q2][a]); fprintf(o, "\n"); }
  fclose(o); fclose(tsv); return 0;
}
