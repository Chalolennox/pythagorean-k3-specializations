// AI-authored (ChatGPT), 2026-12-05; no human review.
// Requires C++17 and GMP/GMPXX. g++ -O3 -std=c++17 pr92_construct_r1.cpp -lgmpxx -lgmp -o construct_r1
// Run in desired output directory. Exact computation is substantial; runtime not measured on archive replay.
// Original generator executed; archive path and redundant cache initialization changed.
// Output R1.gmp.raw: SHA256 70cc7f4f6d2fe7cafeb62db2f279275e6a14c17333b2c7e6751ac17d801589d7.
#include <gmpxx.h>
#include <array>
#include <map>
#include <iostream>
#include <cstdio>
#include <cstdlib>
using namespace std;
using Z=mpz_class;
using V=array<Z,6>;
V constant(long a){V r{};r[0]=a;return r;}
V add(const V&a,const V&b){V r;for(int i=0;i<6;i++)r[i]=a[i]+b[i];return r;}
V sub(const V&a,const V&b){V r;for(int i=0;i<6;i++)r[i]=a[i]-b[i];return r;}
V scale(const V&a,const Z&b){V r;for(int i=0;i<6;i++)r[i]=a[i]*b;return r;}
V mul(const V&a,const V&b){array<Z,11> t{};for(int i=0;i<6;i++)for(int j=0;j<6;j++)mpz_addmul(t[i+j].get_mpz_t(),a[i].get_mpz_t(),b[j].get_mpz_t());const long c[]={54,-162,189,-100,15,6};for(int i=10;i>=6;i--)for(int j=0;j<6;j++)if(c[j]>0)mpz_addmul_ui(t[i-6+j].get_mpz_t(),t[i].get_mpz_t(),c[j]);else mpz_submul_ui(t[i-6+j].get_mpz_t(),t[i].get_mpz_t(),-c[j]);V r;for(int i=0;i<6;i++)r[i]=move(t[i]);return r;}
V sq(const V&a){return mul(a,a);}
V cube(const V&a){return mul(a,sq(a));}
V F={0,8,-8,4,0,0};
V F2=sq(F);
map<int,V> cache={{0,constant(0)},{1,constant(1)},{2,constant(1)},{3,V{-4,0,12,-8,3,0}},{4,V{92,-292,338,-200,50,4}}};
const V& f(int n){auto it=cache.find(n);if(it!=cache.end())return it->second;int k=n/2;V v;if(n%2){V a=mul(f(k+2),cube(f(k))),b=mul(f(k-1),cube(f(k+1)));if(k%2==0)a=mul(F2,a);else b=mul(F2,b);v=sub(a,b);}else v=mul(f(k),sub(mul(f(k+2),sq(f(k-1))),mul(f(k-2),sq(f(k+1)))));return cache.emplace(n,move(v)).first->second;}
map<int,Z> pc={{0,0},{1,1},{2,2},{3,3},{4,-20}};
const Z& psi(int n){auto it=pc.find(n);if(it!=pc.end())return it->second;int k=n/2;Z v;if(n%2){Z a,b;mpz_pow_ui(a.get_mpz_t(),psi(k).get_mpz_t(),3);mpz_pow_ui(b.get_mpz_t(),psi(k+1).get_mpz_t(),3);v=psi(k+2)*a-psi(k-1)*b;}else {Z a=psi(k-1)*psi(k-1),b=psi(k+1)*psi(k+1);v=psi(k)*(psi(k+2)*a-psi(k-2)*b);if(!mpz_even_p(v.get_mpz_t()))abort();v/=2;}return pc.emplace(n,move(v)).first->second;}
size_t bits(const Z&a){return mpz_sizeinbase(a.get_mpz_t(),2);}
size_t maxbits(const V&a){size_t m=0;for(auto &z:a)m=max(m,bits(z));return m;}
int main(){int n=5391,m=599;Z B=psi(n)*psi(n),A=B-psi(n-1)*psi(n+1),g;mpz_gcd(g.get_mpz_t(),A.get_mpz_t(),B.get_mpz_t());A/=g;B/=g;cerr<<"A,B bits "<<bits(A)<<" "<<bits(B)<<" gcd bits "<<bits(g)<<endl;
V den=sq(f(m)),x=V{0,1,0,0,0,0};V num=sub(mul(x,den),mul(F,mul(f(m-1),f(m+1))));cerr<<"num,den bits "<<maxbits(num)<<" "<<maxbits(den)<<endl;V w=sub(scale(num,B),scale(den,A));cerr<<"w bits "<<maxbits(w)<<endl;
V wt{};int bin[6][6]={{1},{1,1},{1,2,1},{1,3,3,1},{1,4,6,4,1},{1,5,10,10,5,1}};
for(int i=0;i<6;i++)for(int j=0;j<=i;j++)wt[j]+=w[i]*bin[i][j]*(j%2?-1:1);
using U=array<Z,3>;auto cmul=[](const U&a,const U&b){array<Z,5> t{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)mpz_addmul(t[i+j].get_mpz_t(),a[i].get_mpz_t(),b[j].get_mpz_t());for(int i=4;i>=3;i--){t[i-3]+=t[i];t[i-2]+=24*t[i];t[i-1]+=30*t[i];}return U{t[0],t[1],t[2]};};
U even={wt[0],wt[2],wt[4]},odd={wt[1],wt[3],wt[5]},ss={0,1,0};U u=cmul(even,even),v=cmul(ss,cmul(odd,odd));for(int i=0;i<3;i++)u[i]-=v[i];cerr<<"cubic norm intermediate bits "<<bits(u[0])<<endl;
U u1=cmul(ss,u),u2=cmul(ss,u1);
Z R=u[0]*(u1[1]*u2[2]-u1[2]*u2[1])-u1[0]*(u[1]*u2[2]-u[2]*u2[1])+u2[0]*(u[1]*u1[2]-u[2]*u1[1]);
cerr<<"R bits "<<bits(R)<<" sign "<<mpz_sgn(R.get_mpz_t())<<endl;FILE *out=fopen("R1.gmp.raw","wb");if(!out)return 1;mpz_out_raw(out,R.get_mpz_t());fclose(out);cerr<<"saved raw"<<endl;for(long p:{2,3,23,599,1000003,1000033})cerr<<"mod "<<p<<" "<<mpz_fdiv_ui(R.get_mpz_t(),p)<<endl;
}
