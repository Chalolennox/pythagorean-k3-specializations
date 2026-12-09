// Requires GMP C++ library. g++ -O3 -std=c++17 orbit_safe_denominator_scan.cpp -lgmpxx -lgmp -o scan
// Input: full circle prime/root/character/k_residue CSV (character is chi(2t(1-t^2))).
// Pipe gzip decompressed circle_roots_30m.csv.gz into ./scan 100.
// Does NOT prove that survivors have no forbidden prime beyond the supplied input.
#include <gmpxx.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
#include <iostream>
using U=uint64_t;
int main(int argc,char**argv){
 int N=argc>1?atoi(argv[1]):100;
 if(N<1)return 2;
 std::vector<mpz_class> u(N+1),v(N+1);
 std::vector<int> alive;
 mpq_class x=1,y=1;
 for(int n=1;n<=N;n++){
  mpq_class t=1-x;t.canonicalize();
  u[n]=t.get_num();v[n]=t.get_den();alive.push_back(n);
  if(n==N)break;
  mpq_class m;
  if(n==1)m=(3*x*x-4*x+2)/(2*y);else m=(1-y)/(1-x);
  mpq_class z=m*m+1-x, yy=m*(x-z)-y;
  x=z;y=yy;x.canonicalize();y.canonicalize();
 }
 char buf[200];
 if(!fgets(buf,sizeof(buf),stdin))return 2;
 unsigned long p,t,k;int c;size_t rows=0,filtered=0;
 while(fgets(buf,sizeof(buf),stdin)){
  if(sscanf(buf,"%lu,%lu,%d,%lu",&p,&t,&c,&k)!=4)return 2;
  rows++;
  if(p<=3||p==23||p%3!=2||c!=1)continue;
  filtered++;
  size_t j=0;
  for(int n:alive){
   U uu=mpz_fdiv_ui(u[n].get_mpz_t(),p),vv=mpz_fdiv_ui(v[n].get_mpz_t(),p);
   if(vv&&uu==U(t)*vv%p){printf("excluded %d %lu %lu\n",n,p,t);continue;}
   alive[j++]=n;
  }
  alive.resize(j);
 }
 std::cerr<<"rows "<<rows<<" common-inert candidate rows "<<filtered<<" survivors "<<alive.size()<<"\n";
 for(int n:alive)std::cout<<"survivor "<<n<<" "<<u[n]<<" "<<v[n]<<"\n";
}
