// AI-authored (ChatGPT), 2026-12-05; no human review.
// C++17 and GMP/GMPXX. Compile with g++ -O3 -std=c++17 pr92_sieve_r1.cpp -lgmpxx -lgmp -o sieve_r1.
// Run beside R1.gmp.raw. Original replay PASS; runtime not measured on archive turn.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <cstdio>
#include <cstdint>
using namespace std;using Z=mpz_class;
Z prod(const vector<unsigned>&p,size_t l,size_t r){if(r-l<64){Z z=1;for(size_t i=l;i<r;i++)z*=p[i];return z;}auto m=(l+r)/2;Z a=prod(p,l,m),b=prod(p,m,r);return a*b;}
int main(){Z R;FILE *f=fopen("R1.gmp.raw","rb");if(!f||!mpz_inp_raw(R.get_mpz_t(),f))return 1;fclose(f);const unsigned N=20000000;vector<bool> sieve(N+1,true);vector<unsigned> p;for(unsigned i=2;i<=N;i++)if(sieve[i]){p.push_back(i);if((uint64_t)i*i<=N)for(unsigned j=i*i;j<=N;j+=i)sieve[j]=false;}
Z all=prod(p,0,p.size()),g;cerr<<"prime count "<<p.size()<<" product bits "<<mpz_sizeinbase(all.get_mpz_t(),2)<<endl;mpz_gcd(g.get_mpz_t(),R.get_mpz_t(),all.get_mpz_t());cerr<<"gcd="<<g<<endl;Z residual=g;for(unsigned q:p){if(mpz_divisible_ui_p(residual.get_mpz_t(),q)){residual/=q;Z tmp;mpz_set_ui(tmp.get_mpz_t(),q);Z rest;unsigned long e=mpz_remove(rest.get_mpz_t(),R.get_mpz_t(),tmp.get_mpz_t());cerr<<"factor "<<q<<" exponent "<<e<<endl;R=move(rest);}}cerr<<"gcd leftover="<<residual<<" remaining bits="<<mpz_sizeinbase(R.get_mpz_t(),2)<<endl;
}
