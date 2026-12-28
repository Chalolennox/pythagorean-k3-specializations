/* Index tail I_p = N_p/ord_p(P): counts of primes p in (X,2X] with I_p >= 2^k, with ord_p(P) <= p^(3/4) (the P3/4 statement of KUMMER_ZQ_REDUCTION), and with a prime q > p^(1/4) dividing I_p.  Derived from pr92_prime_side_moments.c (same BSGS).
   Original header: Empirical law of r = v2(#J(F_p)) - v2(ord_p(P)) for J: y^2=x^3-2x^2+2x, P=(1,1),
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


static int legendre(i64 a){ a%=p; if(a<0)a+=p; if(a==0) return 0; return pw(a,(p-1)/2)==1?1:-1; }
int main(int argc, char **argv) {
  i64 B = atoll(argv[1]); int part = atoi(argv[2]), nparts = atoi(argv[3]); i64 RMAX = atoll(argv[4]);
  char *s = calloc(B + 1, 1); for (i64 i = 2; i * i <= B; i++) if (!s[i]) for (i64 j = i * i; j <= B; j += i) s[j] = 1;
  Pt P0 = {1, 1, 0}; long idx = 0, skipped = 0, nprimes = 0;
  for (i64 q0 = 5; q0 <= B; q0++) { if (s[q0]) continue; if ((idx++ % nparts) != part) continue; p = q0; nprimes++;
    /* small primes: order of P by direct walk if p small */
    i64 d = 0;
    if (p < 2000) { Pt c = P0; d = 1; while (!c.inf) { c = add(c, P0); d++; } }
    else {
      i64 N; int ok = bsgs(P0, &N);
      if (!ok) { i64 x = 2; int tries = 0;
        while (!ok && tries < 50) { i64 rhs = ((x * x % p * x - 2 * x * x % p + 2 * x) % p + 2 * p) % p, y; x++;
          if (rhs == 0 || !sqrtmod(rhs, &y)) continue; Pt Q = {x - 1, y, 0}; tries++; ok = bsgs(Q, &N); } }
      if (!ok) { /* fallback: naive point count (rare: every point has small order) */
        skipped++; i64 cnt = 1; for (i64 x = 0; x < p; x++) { i64 rhs = ((x * x % p * x - 2 * x * x % p + 2 * x) % p + 2 * p) % p; if (rhs == 0) cnt++; else cnt += (pw(rhs, (p - 1) / 2) == 1) ? 2 : 0; }
        N = cnt; ok = 1; fprintf(stderr, "FALLBACK %lld N=%lld\n", (long long)p, (long long)N); }
      i64 pf[40]; int nf = 0; i64 m = N;
      for (i64 l = 2; l * l <= m; l += (l == 2 ? 1 : 2)) if (m % l == 0) { while (m % l == 0) m /= l; pf[nf++] = l; }
      if (m > 1) pf[nf++] = m;
      d = N; /* exact order: strip prime factors while still killing P */
      for (int i = 0; i < nf; i++) while (d % pf[i] == 0) { Pt T = mul(d / pf[i], P0); if (T.inf) d /= pf[i]; else break; }
    }
    if (d > RMAX) continue;
    /* enumerate aP, 2<=a<=d-2 */
    printf("R %lld %lld [", (long long)d, (long long)p);
    Pt c = P0; int first = 1;
    for (i64 a = 2; a <= d - 2; a++) { c = add(c, P0); if (c.inf) break;
      i64 t = ((1 - c.x) % p + p) % p; i64 t2 = t * t % p, t4 = t2 * t2 % p, t6 = t4 * t2 % p;
      i64 Dv = ((t6 - 30 * t4 - 24 * t2 - 1) % p + 2 * p) % p; if (Dv) continue;
      i64 g = 2 * t % p * ((1 - t2 + p) % p) % p; if (legendre(g) != 1) continue;
      if (legendre(c.x) != 1) { fprintf(stderr, "x not square?! p=%lld a=%lld\n", (long long)p, (long long)a); }
      printf(first ? "%lld" : ",%lld", (long long)a); first = 0; }
    printf("]\n");
  }
  fprintf(stderr, "primes %ld skipped %ld\n", nprimes, skipped);
  return 0;
}
