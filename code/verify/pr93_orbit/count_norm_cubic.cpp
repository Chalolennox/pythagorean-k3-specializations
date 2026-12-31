// Observed runtime about 5.9 s with assertions enabled, excluding compilation.
// g++ -O2 -std=c++17 code/verify/pr93_orbit/count_norm_cubic.cpp -o /tmp/count_norm_cubic && /tmp/count_norm_cubic
// Direct cubic counts for the two original branches through n=3.
// AI-assisted with ChatGPT. C++17, no factor table or prime tests.
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
using I = std::int64_t;

// All six inputs are small. Products before reduction fit signed 64 bits.
I count(I u, I v) {
    I a = u*u, b = v*v;
    I N = std::abs(a*a*a - 30*a*a*b - 24*a*b*b - b*b*b);
    for (I p : {2,3}) while (N % p == 0) N /= p;
    I D = 2*u*v*(b-a);
    if (std::gcd(D, N) != 1) throw std::logic_error("nonunit");
    auto mod = [N](I z) { return (z%N+N)%N; };
    // f(0), Delta f(0), Delta^2 f(0), Delta^3 f(0) = 0,1-D,6,6
    I y = 0, step = mod(1-D), next = mod(6), six = next;
    I pairs = 0;
    for (I k=1; k<=N/2; ++k) {
        y += step; if (y >= N) y -= N;
        step += next; if (step >= N) step -= N;
        next += six; if (next >= N) next -= N;
        pairs += (y == 0);
    }
    I total = 1+2*pairs;
    std::cout << u << "/" << v << " N=" << N << " count=" << total
              << " parity sign=" << (pairs%2 ? -1 : 1) << "\n";
    return total;
}

int main() {
    if (count(0,1)!=1 || count(-1,1)!=1 ||
        count(3,4)!=3 || count(-7,1)!=3 ||
        count(-40,9)!=3 || count(31,49)!=1) return 1;
}
