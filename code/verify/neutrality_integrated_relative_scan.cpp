// Exact degree-one inert projected incidence scan.
// g++ -O3 -std=c++17 neutrality_integrated_relative_scan.cpp -o scan
// ./scan > relative_integral.csv
#include <bits/stdc++.h>
using namespace std; using ll=long long;
int p; struct Pt{int x,y;}; Pt O{-1,0};
int mod(ll a){a%=p;return a<0?a+p:a;}
int powm(int a,int k){int z=1;while(k){if(k&1)z=mod((ll)z*a);a=mod((ll)a*a);k>>=1;}return z;}
Pt add(Pt A,Pt B){if(A.x<0)return B;if(B.x<0)return A;if(A.x==B.x&&mod(A.y+B.y)==0)return O;int s;if(A.x==B.x)s=mod((ll)mod(3LL*A.x*A.x-4LL*A.x+2)*powm(mod(2*A.y),p-2));else s=mod((ll)mod(B.y-A.y)*powm(mod(B.x-A.x),p-2));int x=mod((ll)s*s+2-A.x-B.x);return {x,mod((ll)s*(A.x-x)-A.y)};}
Pt mul(int n,Pt A){Pt B=O;while(n){if(n&1)B=add(B,A);A=add(A,A);n>>=1;}return B;}
vector<int> fac(int n){vector<int> a;for(int l=2;l*l<=n;l++)if(n%l==0){a.push_back(l);while(n%l==0)n/=l;}if(n>1)a.push_back(n);return a;}
int main(){int limit=160000;vector<bool> prime(limit+1,true);prime[0]=prime[1]=false;for(int i=2;i*i<=limit;i++)if(prime[i])for(int j=i*i;j<=limit;j+=i)prime[j]=false;int checked=0,eligible=0,triples=0,ident=0;
for(p=5;p<=limit;p++)if(prime[p]&&p%3==2&&p!=23){checked++; vector<int> root(p,-1);root[0]=0;for(int i=1;i<=(p-1)/2;i++)root[(ll)i*i%p]=i;int nL=0;
for(int t=0;t<p;t++){int s=mod((ll)t*t);if(mod((ll)mod((ll)(s-30)*s-24)*s-1)!=0)continue;int yy=mod((ll)(1-t)*(1+s)),bb=mod(2LL*t*(1-s));if(yy&&bb&&root[yy]>=0&&root[bb]>=0)nL+=4;}
if(!nL)continue;eligible++;int N=p+1;for(int x=0;x<p;x++){int a=mod((ll)x*mod((ll)x*x-2*x+2));if(a)N+=root[a]>=0?1:-1;}int d=N;auto ff=fac(N);for(int l:ff)while(d%l==0&&mul(d/l,{1,1}).x<0)d/=l;assert(mul(d,{1,1}).x<0);for(int l:fac(d))assert(mul(d/l,{1,1}).x>=0);
for(int l:ff){if(l<5||l==p)continue;bool Iden=false;if((p-1)%l==0&&1LL*l*l<=N&&N%(1LL*l*l)==0){Iden=true;for(int x=0;x<p;x++){int a=mod((ll)x*mod((ll)x*x-2*x+2));if(root[a]>=0&&mul(N/l,{x,root[a]}).x>=0){Iden=false;break;}}}if(Iden){ident++;continue;}int H=(N/d)%l==0;cout<<p<<","<<nL<<","<<N<<","<<d<<","<<l<<","<<H<<"\n";triples++;}}
assert(checked==7360&&eligible==1464&&triples==2631&&ident==1);
cerr<<"inert primes "<<checked<<" eligible "<<eligible<<" level rows "<<triples<<" full identity omitted "<<ident<<"\n";}
