// Fixed-bound norm-one Lucas support extraction from a known-root quadratic algebra.
// g++ -O3 norm_pencil_lucas.cpp -lgmpxx -lgmp -o norm_pencil_lucas
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <string>
#include <chrono>
using Z=mpz_class;
Z gcd(Z a,Z b){Z g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
Z mod(Z a,const Z& n){mpz_mod(a.get_mpz_t(),a.get_mpz_t(),n.get_mpz_t());return a;}
Z V(const Z& t,unsigned m,const Z& n){Z a=2,b=t;int k=31-__builtin_clz(m);for(;k>=0;k--){Z c=mod(a*b-t,n);if((m>>k)&1){a=c;b=mod(b*b-2,n);}else{b=c;a=mod(a*a-2,n);}}return a;}
int main(){const unsigned B=999983;std::vector<bool> ps(B+1,true);ps[0]=ps[1]=false;std::vector<unsigned> powers;for(unsigned p=2;p<=B;p++)if(ps[p]){if(p<=B/p)for(unsigned j=p*p;j<=B;j+=p)ps[j]=false;unsigned q=p;while(q<=B/p)q*=p;powers.push_back(q);}std::string label;Z n,d;while(std::cin>>label>>n>>d){auto start=std::chrono::steady_clock::now();for(int c:{1,2,3,5}){Z den=c*c-d;Z g=gcd(den,n);if(g!=1){std::cout<<label<<" seed "<<c<<" denominator gcd "<<g<<std::endl;continue;}Z inv;mpz_invert(inv.get_mpz_t(),den.get_mpz_t(),n.get_mpz_t());Z t=mod(2*(c*c+d)*inv,n);bool hit=false;for(size_t i=0;i<powers.size();++i){t=V(t,powers[i],n);if(i%128==127||i+1==powers.size()){g=gcd(t-2,n);if(g!=1){std::cout<<label<<" seed "<<c<<" step "<<i+1<<" gcd "<<g<<std::endl;hit=true;break;}}}if(!hit)std::cout<<label<<" seed "<<c<<" no gcd through "<<B<<std::endl;if(hit&&g!=n&&g!=1)break;}std::cout<<label<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<std::endl;}}
