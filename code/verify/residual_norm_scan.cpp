// g++ -O3 -std=c++17 residual_norm_scan.cpp -o residual_norm_scan
// ./residual_norm_scan 50000 1000000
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
int main(int argc,char**argv){int B=argc>1?atoi(argv[1]):50000,N=argc>2?atoi(argv[2]):1000000; vector<bool> composite(B+1);for(int p=2;p*p<=B;p++)if(!composite[p])for(int k=p*p;k<=B;k+=p)composite[k]=true;
array<vector<uint16_t>,2> total,third,res;for(int b=0;b<2;b++){total[b].resize(N+1);third[b].resize(N+1);res[b].resize(N+1);}array<int,2> active{};array<long double,2> mass{},mass3{};
vector<int> cuts={1000,5000,10000,20000,50000,100000,200000};int next=0;
auto report=[&](int C){for(int b=0;b<2;b++){long long zero=0,positive=0,nonempty=0,center=0,zero3=0,positive3=0,positives=0;for(int n=2;n<=N;n++){int k=n%18;bool f=(b==0||k==0||k==4||k==6||k==7||k==8||k==10||k==11||k==12||k==14);bool w=(total[b][n]%2==0)==f;positives+=w;zero3+=third[b][n]==0;positive3+=(third[b][n]==0&&w);center+=total[b][n]==0;if(res[b][n]==0){zero++;positive+=w;nonempty+=(w&&total[b][n]>0);}}cout<<C<<','<<b<<','<<N-1<<','<<active[b]<<','<<(double)mass[b]<<','<<(double)mass3[b]<<','<<zero<<','<<positive<<','<<nonempty<<','<<center<<','<<zero3<<','<<positive3<<','<<positives<<'\n';}};
cout.precision(12);cout<<"cutoff,branch,indices,residual_active_primes,residual_mass,component3_mass,residual_empty,residual_empty_Wplus,residual_empty_Wplus_nonempty,centre,component3_empty,component3_empty_Wplus,Wplus\n";
for(int p=5;p<=B;p++){while(next<(int)cuts.size()&&p>cuts[next])report(cuts[next++]);if(composite[p]||p==23)continue;vector<int8_t> chi(p,-1);chi[0]=0;for(int64_t a=1;a<=(p-1)/2;a++)chi[a*a%p]=1;array<vector<int8_t>,2> hit={vector<int8_t>(p,-1),vector<int8_t>(p,-1)};vector<int> inv(p);inv[1]=1;for(int i=2;i<p;i++)inv[i]=p-(int64_t)(p/i)*inv[p%i]%p;bool any=false;
for(int t=0;t<p;t++){int64_t t2=(int64_t)t*t%p,t4=t2*t2%p,t6=t4*t2%p;if(mod(t6-30*t4-24*t2-1,p)||chi[mod(2LL*t*(1-t2),p)]!=1)continue;int k=chi[69%p]==-1?0:chi[mod((int64_t)t*(30LL*t+2-(int64_t)t*t2),p)]==-1?1:2;int x=mod(1-t,p);assert(x);hit[0][x]=k;hit[1][2LL*inv[x]%p]=k;any=true;}if(!any)continue;array<array<vector<int>,3>,2> h;Point Q{1,1};int r=1;while(true){for(int b=0;b<2;b++){int k=hit[b][Q.x];if(k>=0)h[b][k].push_back(r);}if(Q.x==1&&Q.y==p-1){r++;break;}int m=Q.x==1?inv[2]:mod((int64_t)(Q.y-1)*inv[mod(Q.x-1,p)],p);int z=mod((int64_t)m*m+1-Q.x,p);Q={z,mod((int64_t)m*(1-z)-1,p)};r++;assert(r<p+1+2*sqrt(p)+2);}
for(int b=0;b<2;b++)for(int k=0;k<3;k++)if(!h[b][k].empty()){bool residual=k==2&&p%12==1;if(k==2)mass3[b]+=(long double)h[b][k].size()/r;if(residual){active[b]++;mass[b]+=(long double)h[b][k].size()/r;}for(int t:h[b][k])for(int n=t;n<=N;n+=r){total[b][n]++;if(k==2)third[b][n]++;if(residual)res[b][n]++;}}}
while(next<(int)cuts.size()&&cuts[next]<=B)report(cuts[next++]);}
