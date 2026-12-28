// Observed runtime about 2.2 s with assertions enabled, excluding compilation.
// g++ -O2 -std=c++17 code/verify/pr93_orbit/verify_sum_complement.cpp -o /tmp/verify_sum_complement && /tmp/verify_sum_complement
// PR #93. AI-assisted with ChatGPT. Compile with g++ -std=c++17 -O2.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Int = long long;
const Int n0 = 13 * 153958425441043LL;
const unsigned long long kStep = 9516928653032482500ULL;
Int power(Int x, Int e, Int p) {
    Int y = 1;
    for (; e; e /= 2, x = x*x % p)
        if (e % 2) y = y*x % p;
    return y;
}

bool eligible(Int t, Int p) {
    Int s = t*t % p;
    if ((((s-30)*s-24)%p*s-1)%p != 0) return false;
    return power((2*t*(1-s)%p+p)%p, (p-1)/2, p) == 1;
}

// Consecutive multiples of P in projective x coordinates on J.
// The difference stays P, whose x coordinate is 1.
bool first_index(Int p) {
    Int a=1, b=0, c=1, d=1;
    static_assert((n0 >> 50) == 1);
    for (int bit=50; bit>=0; --bit) {
        Int u=(a*c-2*b*d)%p, v=(a*d-b*c)%p;
        u=u*u%p;
        v=v*v%p;
        assert(u || v);
        bool odd = (n0 >> bit) & 1;
        if (odd) { a=c; b=d; }
        Int q=(a*a-2*b*b)%p, r=(a*a-2*a*b+2*b*b)%p;
        b=(4*a*b%p)*r%p;
        a=q*q%p;
        assert(a || b);
        if (odd) { c=a; d=b; a=u; b=v; }
        else { c=u; d=v; }
    }
    return b && eligible(((b-a)*power(b,p-2,p)%p+p)%p, p);
}

struct Event {
    Int prime, period;
    set<Int> hits;
};

// Enumerate one orbit by adding P. Then scan one full period in j.
Event event(Int p) {
    vector<bool> good{false};  // identity
    Int x=1, y=1;
    for (Int i=1; ; ++i) {
        assert(i <= 2*p+2 && (y*y-x*x*x+2*x*x-2*x)%p == 0);
        good.push_back(eligible((1-x+p)%p,p));
        if (x==1 && y==p-1) break;
        assert(i==1 || x!=1);
        Int slope = i==1 ? (p+1)/2 : (y-1)*power((x+p-1)%p,p-2,p)%p;
        x=(slope*slope+1-x+p)%p;
        y=((slope*(1-x)-1)%p+p)%p;
    }
    Int d=good.size(), step=13*(kStep%d)%d;
    Event e{p,d/gcd(step,d),{}};
    for (Int j=0; j<e.period; ++j)
        if (good[(n0%d+step*j)%d]) e.hits.insert(j);
    return e;
}

int main() {
    const Int bound=20000000;
    vector<bool> sieve(bound+1,true);
    set<Int> first, fixed;
    vector<Event> events;
    for (Int p=2; p<=bound; ++p) if (sieve[p]) {
        for (Int i=p*p; i<=bound; i+=p) sieve[i]=false;
        if (p<5) continue;
        bool hit=first_index(p);
        if (hit) first.insert(p);
        if (p>7000) continue;
        Event e=event(p);
        assert(hit == bool(e.hits.count(0)));
        if (e.hits.empty()) continue;
        if (e.period==1) { fixed.insert(p); continue; }
        assert(!hit);
        events.push_back(e);
        cout << p << " mod " << e.period << " residues";
        for (Int r:e.hits) cout << " " << r;
        cout << "\n";
    }
    assert(first == set<Int>({1483,2393,3541,5851}) && fixed==first);
    assert(events.size()==22);
    set<pair<Int,Int>> overlaps;
    for (const auto &e:events) for (const auto &f:events) {
        if (e.prime >= f.prime) continue;
        Int g=gcd(e.period,f.period);
        if (g==1) continue;
        if (e.prime==197 && f.prime==3347) {
            assert(e.period==23 && f.period==1679);
            assert(e.hits==set<Int>({9}) && f.hits==set<Int>({860,1533}));
        } else {
            assert(e.period==1151 && f.period==1151);
            for (Int r:e.hits) for (Int s:f.hits) assert((r-s)%g != 0);
        }
        overlaps.insert({e.prime,f.prime});
    }
    const set<pair<Int,Int>> expected{{197,3347},{4519,6907}};
    assert(overlaps==expected);
    cout << "First index through 20000000: four eligible primes.\n"
         << "Through 7000: four fixed, 18 independent, one compatible pair, one exclusive pair.\n";
}
