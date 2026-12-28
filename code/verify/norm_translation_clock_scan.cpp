// g++ -O3 -std=c++17 code/verify/norm_translation_clock_scan.cpp -o /tmp/norm_translation_clock_scan && /tmp/norm_translation_clock_scan 100000
// Observed runtime about 2.8 s without compilation. Keep assertions enabled.
#include <cstdio>
#include <vector>
#include <cmath>
#include <cstdlib>
using namespace std;
using ll=long long;
int mod(ll x,int p){x%=p;return x<0?x+p:x;}
int inv(int a,int p){int r=p,s=a;ll x=0,y=1;while(s){int q=r/s,t=r%s;r=s;s=t;ll z=x-q*y;x=y;y=z;}if(r!=1)abort();return mod(x,p);}
int main(int argc,char**argv){int B=argc>1?atoi(argv[1]):50000;vector<bool> prime(B+1,true);prime[0]=prime[1]=false;for(int p=2;p*p<=B;p++)if(prime[p])for(int j=p*p;j<=B;j+=p)prime[j]=false;
for(int p=5;p<=B;p+=2){if(!prime[p]||p%3!=2||p==23)continue;vector<char> qr(p),bad(p);for(int a=1;a<=p/2;a++)qr[(ll)a*a%p]=1;int h=0;for(int t=1;t<p;t++){ll s=(ll)t*t%p;int D=mod(((s-30)*s-24)*s-1,p);if(D==0&&qr[mod(2LL*t*(1-s),p)]){bad[mod(1-t,p)]=1;h++;}}if(!h)continue;
int x=1,y=1,r=1;vector<int> hits;for(;;){if(bad[x])hits.push_back(r);if(x==1&&y==p-1){r++;break;}int m=x==1?mod(1LL*inv(2,p),p):mod((ll)(y-1)*inv(mod(x-1,p),p),p);int z=mod((ll)m*m+1-x,p);y=mod((ll)m*(1-z)-1,p);x=z;r++;if(r>p+1+2*sqrt((double)p)+2)abort();}if(!hits.empty()){printf("%d %d",p,r);for(int a:hits)printf(" %d",a);puts("");}}
}
