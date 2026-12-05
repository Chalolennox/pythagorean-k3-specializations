// AI-authored, 2026-12-05; no human review.
// C++17/GMP/GMPXX. g++ -O3 -std=c++17 pr92_r1_residual.cpp -lgmpxx -lgmp -o residual
// Run beside R1.gmp.raw. Adapted from replayed original cofactor.cpp
// (unneeded polynomial routines removed, relative paths, extra assertions).
// This compact version has not been separately run.
#include <gmpxx.h>
#include <map>
#include <iostream>
#include <cstdio>
#include <cassert>
using namespace std;
using Z=mpz_class;
map<int,Z> pc={{0,0},{1,1},{2,2},{3,3},{4,-20}};
const Z& psi(int n){
 auto it=pc.find(n);if(it!=pc.end())return it->second;
 int k=n/2;Z v;
 if(n%2){Z a,b;mpz_pow_ui(a.get_mpz_t(),psi(k).get_mpz_t(),3);mpz_pow_ui(b.get_mpz_t(),psi(k+1).get_mpz_t(),3);v=psi(k+2)*a-psi(k-1)*b;}
 else{Z a=psi(k-1)*psi(k-1),b=psi(k+1)*psi(k+1);v=psi(k)*(psi(k+2)*a-psi(k-2)*b);assert(mpz_even_p(v.get_mpz_t()));v/=2;}
 return pc.emplace(n,move(v)).first->second;
}
int main(){
 Z R;FILE*f=fopen("R1.gmp.raw","rb");if(!f||!mpz_inp_raw(R.get_mpz_t(),f))return 1;fclose(f);
 assert(mpz_scan1(R.get_mpz_t(),0)==538200);
 Z C=R>>538200,p=599,rest;assert(mpz_remove(rest.get_mpz_t(),C.get_mpz_t(),p.get_mpz_t())==2);C=move(rest);
 for(const char*s:{"27269502419","505725298418800171","941088050120417071","949422469729513196700385704989772978754361"}){
 Z q(s);auto e=mpz_remove(rest.get_mpz_t(),C.get_mpz_t(),q.get_mpz_t());assert(e==1);C=move(rest);cout<<"old factor "<<q<<" exponent "<<e<<endl;}
 assert(mpz_sizeinbase(C.get_mpz_t(),2)==111076162);
 Z B=psi(5391),g;mpz_gcd(g.get_mpz_t(),C.get_mpz_t(),B.get_mpz_t());assert(g==1);
 cout<<"residual bits "<<mpz_sizeinbase(C.get_mpz_t(),2)<<" psi5391 bits "<<mpz_sizeinbase(B.get_mpz_t(),2)<<" gcd "<<g<<endl;
 f=fopen("r1_primitive_residual.gmp.raw","wb");if(!f)return 1;mpz_out_raw(f,C.get_mpz_t());fclose(f);
}
