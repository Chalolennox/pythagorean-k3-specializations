// g++ -O3 -std=c++17 code/verify/dyadic_seed_return_scan.cpp -o /tmp/dyadic_seed_return_scan && /tmp/dyadic_seed_return_scan 100000
// Observed runtime about 2 s without compilation. Keep assertions enabled.
// g++ -O3 -std=c++17 dyadic_seed_return_scan.cpp -o scan; ./scan 100000
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
int mod(ll a, int p) {
  a %= p;
  return a < 0 ? a + p : a;
}
int inv(int a, int p) {
  int r = p, s = a;
  ll x = 0, y = 1;
  while (s) {
    int q = r / s, t = r % s;
    r = s;
    s = t;
    ll z = x - q * y;
    x = y;
    y = z;
  }
  if (r != 1)
    abort();
  return mod(x, p);
}
int main(int argc, char **argv) {
  int B = argc > 1 ? atoi(argv[1]) : 100000;
  vector<bool> prime(B + 1, true);
  prime[0] = prime[1] = false;
  for (int p = 2; p * p <= B; p++)
    if (prime[p])
      for (int j = p * p; j <= B; j += p)
        prime[j] = false;
  for (int p = 5; p <= B; p += 2) {
    if (!prime[p] || p % 3 != 2 || p == 23)
      continue;
    vector<char> qr(p), bad(p);
    for (int a = 1; a <= p / 2; a++)
      qr[(ll)a * a % p] = 1;
    int h = 0;
    for (int t = 1; t < p; t++) {
      ll s = (ll)t * t % p;
      if (mod(((s - 30) * s - 24) * s - 1, p) == 0 &&
          qr[mod(2LL * t * (1 - s), p)]) {
        bad[mod(1 - t, p)] = 1;
        h++;
      }
    }
    if (!h)
      continue;
    int x = mod(49LL * inv(9 % p, p), p);
    vector<int> seen(p, -1), hit;
    int k = 0;
    while (x >= 0 && seen[x] < 0) {
      seen[x] = k;
      if (bad[x])
        hit.push_back(k);
      int Y = mod((ll)x * mod((ll)x * x - 2LL * x + 2, p), p);
      if (Y == 0) {
        x = -1;
        break;
      }
      int z = mod((ll)x * x - 2, p);
      x = mod((ll)z * z * inv(mod(4LL * Y, p), p), p);
      k++;
    }
    int start = x < 0 ? k + 1 : seen[x], period = x < 0 ? 1 : k - start;
    vector<int> mask, trans;
    for (int j : hit)
      if (j >= start)
        mask.push_back(j % period);
      else
        trans.push_back(j);
    if (mask.size() || trans.size()) {
      printf("%d %d %d %zu", p, start, period, mask.size());
      for (int j : mask)
        printf(" %d", j);
      for (int j : trans)
        printf(" %d", j);
      puts("");
    }
  }
}
