// Executed finite-field scan on the original nP orbit. No rational factorization.
#include <bits/stdc++.h>
using namespace std; using ll=long long;
int p; int mod(ll a){a%=p;return a<0?a+p:a;}
int powm(int a,int n){int b=1;while(n){if(n&1)b=mod(1LL*b*a);a=mod(1LL*a*a);n>>=1;}return b;}
int chi(int a){if(!a)return 0;return powm(a,(p-1)/2)==1?1:-1;}
int D(int t){int s=mod(1LL*t*t);return mod(1LL*mod(1LL*mod(s-30)*s-24)*s-1);}
int eligible(int t){int s=mod(1LL*t*t);return D(t)==0&&chi(mod(2LL*t*mod(1-s)))==1;}
int label(int t){int a=chi(69%p);assert(a);if(a==-1)return 1;int b=chi(mod(1LL*t*mod(-1LL*mod(1LL*t*t)*t+30LL*t+2)));assert(b);return b==-1?2:3;}
int main(int argc,char**argv){int maxp=argc>1?atoi(argv[1]):100000;vector<bool> isp(maxp+1,true);isp[0]=isp[1]=false;for(int j=2;j*j<=maxp;j++)if(isp[j])for(int k=j*j;k<=maxp;k+=j)isp[k]=false;cout<<"p,r,n_mod_r,component\n";int active=0,hit=0,checked=0;
for(p=5;p<=maxp;p++)if(isp[p]&&p!=23){vector<int> targets;for(int t=1;t<=(p-1)/2;t++){if(D(t))continue;for(int s:{t,p-t})if(eligible(s))targets.push_back(mod(1-s));}if(targets.empty())continue;
vector<int> inverses(p);inverses[1]=1;for(int j=2;j<p;j++)inverses[j]=p-(ll)(p/j)*inverses[p%j]%p;
int x=1,y=1,n=1;vector<pair<int,int>> hits;
while(true){if(find(targets.begin(),targets.end(),x)!=targets.end())hits.push_back({n,label(mod(1-x))});int l;if(x==1){if(y==p-1)break;assert(y==1);l=inverses[2];}else l=mod(1LL*mod(y-1)*inverses[mod(x-1)]);int z=mod(1LL*l*l+1-x);y=mod(1LL*l*(x-z)-y);x=z;n++;assert(n<=p+1+2*ceil(sqrt(p)));}
int r=n+1;if(!hits.empty()){active++;for(auto [n,l]:hits){cout<<p<<','<<r<<','<<n<<','<<l<<'\n';hit++;}}checked++;}
cerr<<"active="<<active<<" hits="<<hit<<" walked="<<checked<<"\n";}
