#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
mpz_class gcdz(const mpz_class&a,const mpz_class&b){mpz_class c;mpz_gcd(c.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return c;}
mpz_class remove_factors(mpz_class a,const mpz_class&b){while(a!=1){mpz_class g=gcdz(a,b);if(g==1)break;a/=g;}return a;}
int main(int argc,char**argv){int R=argc>1?atoi(argv[1]):450;if(R<4)return 1;vector<mpz_class> w(R+2),u(R/2+1),v(R/2+1);w[0]=0;w[1]=1;w[2]=2;w[3]=3;w[4]=-20;
for(int n=5;n<=R+1;n++){int m=n/2;if(n%2)w[n]=w[m+2]*w[m]*w[m]*w[m]-w[m-1]*w[m+1]*w[m+1]*w[m+1];else w[n]=w[m]*(w[m+2]*w[m-1]*w[m-1]-w[m-2]*w[m+1]*w[m+1])/2;}
for(int a=1;a<=R/2;a++){u[a]=w[a-1]*w[a+1];v[a]=w[a]*w[a];}
for(int r=2;r<=R;r++){mpz_class b=abs(w[r]);b=remove_factors(b,6);int s=r;for(int q=2;q<=s;q++)if(s%q==0){b=remove_factors(b,w[r/q]);while(s%q==0)s/=q;}if(b!=1){for(int a=2;a<=r/2;a++){mpz_class U=u[a]%b,V=v[a]%b;mpz_class U2=U*U%b,V2=V*V%b;mpz_class F=((U2-30*V2)*U2-24*V2*V2)%b;F=(F*U2-V2*V2*V2)%b;mpz_class g=gcdz(b,F);if(g>1)cout<<"GCD "<<r<<" "<<a<<" "<<g<<endl;}}if(r%25==0)cerr<<"r="<<r<<endl;}
cout<<"SCAN COMPLETE "<<R<<endl;
}
