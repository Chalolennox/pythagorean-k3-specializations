// g++ -O3 -std=c++17 component_pair_scan.cpp -o component_pair_scan
// ./component_pair_scan 50000 1000000
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
int mod(int64_t x,int p){x%=p;return x<0?x+p:x;}
struct Point{int x,y;};
int main(int argc,char**argv){int B=argc>1?atoi(argv[1]):50000,N=argc>2?atoi(argv[2]):1000000;vector<bool> composite(B+1);for(int p=2;p*p<=B;++p)if(!composite[p])for(int k=p*p;k<=B;k+=p)composite[k]=true;
array<array<vector<uint16_t>,3>,2> counts;for(auto &a:counts)for(auto &v:a)v.resize(N+1);
int next=0;vector<int> cuts={1000,5000,10000,20000,50000,100000,200000};array<array<long double,3>,2> mass{};array<array<int,3>,2> active{};
auto report=[&](int C){for(int b=0;b<2;b++){long long m=N-1,eq[3]={},nonempty[3]={},even=0,centre=0;long double sum[3]={},prod[3]={};for(int n=2;n<=N;n++){int x[3]={counts[b][0][n],counts[b][1][n],counts[b][2][n]};for(int i=0;i<3;i++){sum[i]+=x[i];prod[i]+=(long double)x[(i+1)%3]*x[(i+2)%3];if(x[(i+1)%3]==x[(i+2)%3]&&x[i]%2==0){eq[i]++;if(x[(i+1)%3]>0)nonempty[i]++;}}even+=(x[0]+x[1]+x[2])%2==0;centre+=x[0]+x[1]+x[2]==0;}cout<<C<<","<<b<<","<<m;for(int i=0;i<3;i++)cout<<","<<active[b][i];for(int i=0;i<3;i++)cout<<","<<(double)mass[b][i];for(int i=0;i<3;i++)cout<<","<<(double)(sum[i]/m);for(int i=0;i<3;i++)cout<<","<<eq[i]<<","<<nonempty[i];cout<<","<<even<<","<<centre;for(int i=0;i<3;i++)cout<<","<<(double)(prod[i]/m-sum[(i+1)%3]*sum[(i+2)%3]/m/m);cout<<"\n";}};
cout.precision(12);cout<<"B,branch,N,active1,active2,active3,mass1,mass2,mass3,mean1,mean2,mean3,pair23,pair23_nonempty,pair13,pair13_nonempty,pair12,pair12_nonempty,even,centre,cov23,cov13,cov12\n";
for(int p=5;p<=B;p++){while(next<(int)cuts.size()&&p>cuts[next])report(cuts[next++]);if(composite[p]||p==23)continue;vector<int8_t> chi(p,-1);chi[0]=0;for(int64_t a=1;a<=(p-1)/2;a++)chi[a*a%p]=1;array<vector<int8_t>,2> hit={vector<int8_t>(p,-1),vector<int8_t>(p,-1)};bool any=false;
vector<int> inv(p);inv[1]=1;for(int i=2;i<p;i++)inv[i]=p-(int64_t)(p/i)*inv[p%i]%p;
for(int t=0;t<p;t++){int64_t t2=(int64_t)t*t%p,t4=t2*t2%p,t6=t4*t2%p;if(mod(t6-30*t4-24*t2-1,p)||chi[mod(2LL*t*(1-t2),p)]!=1)continue;int k=chi[69%p]==-1?0:chi[mod((int64_t)t*(30LL*t+2-(int64_t)t*t2),p)]==-1?1:2;int x=mod(1-t,p);assert(x);hit[0][x]=k;hit[1][2LL*inv[x]%p]=k;any=true;}if(!any)continue;
array<array<vector<int>,3>,2> h;Point Q{1,1};int r=1;while(true){for(int b=0;b<2;b++){int k=hit[b][Q.x];if(k>=0)h[b][k].push_back(r);}if(Q.x==1&&Q.y==p-1){r++;break;}int m=Q.x==1?inv[2]:mod((int64_t)(Q.y-1)*inv[mod(Q.x-1,p)],p);
int z=mod((int64_t)m*m+1-Q.x,p);Q={z,mod((int64_t)m*(1-z)-1,p)};r++;assert(r< p+1+2*sqrt(p)+2);}
for(int b=0;b<2;b++)for(int k=0;k<3;k++)if(!h[b][k].empty()){active[b][k]++;mass[b][k]+=(long double)h[b][k].size()/r;for(int t:h[b][k])for(int n=t;n<=N;n+=r)counts[b][k][n]++;}}
while(next<(int)cuts.size()&&cuts[next]<=B)report(cuts[next++]);}
