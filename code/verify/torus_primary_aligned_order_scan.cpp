#include <gmpxx.h>
#include <map>
#include <set>
#include <iostream>
#include <cstdlib>
using namespace std;
map<long,mpz_class> W={{0,0},{1,1},{2,2},{3,3},{4,-20}};
const mpz_class& w(long n){auto it=W.find(n);if(it!=W.end())return it->second;long m=n/2;mpz_class a=w(m+2),b=w(m),c=w(m-1),d=w(m+1),f;if(n%2) f=a*b*b*b-c*d*d*d;else f=b*(a*c*c-w(m-2)*d*d)/2;return W.emplace(n,move(f)).first->second;}
mpz_class gcdz(const mpz_class&a,const mpz_class&b){mpz_class g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
mpz_class strip(mpz_class a,const mpz_class&b){while(a>1){mpz_class g=gcdz(a,b);if(g==1)break;a/=g;}return a;}
int main(int argc,char**argv){long q=599,alpha=574,D=argc>1?atol(argv[1]):4;for(long d=1;d<=D;d++){long r=q*d;mpz_class b=strip(abs(w(r)),138);long s=r;for(long l=2;l<=s/l;l++)if(s%l==0){b=strip(b,w(r/l));while(s%l==0)s/=l;}if(s>1)b=strip(b,w(r/s));set<long> reps;for(long h=alpha;h<r;h+=q)reps.insert(min(h,r-h));long hits=0;for(long a:reps){if(a==0)continue;mpz_class U=w(a-1)*w(a+1)%b,V=w(a)*w(a)%b,U2=U*U%b,V2=V*V%b,F=((U2-30*V2)*U2-24*V2*V2)%b;F=(F*U2-V2*V2*V2)%b;mpz_class g=gcdz(b,F);if(g>1){++hits;cout<<"GCD "<<r<<" "<<a<<" "<<g<<endl;}}cout<<"ORDER "<<r<<" CLASSES "<<reps.size()<<" NONTRIVIAL "<<hits<<endl;}cout<<"COMPLETE "<<D<<endl;}
