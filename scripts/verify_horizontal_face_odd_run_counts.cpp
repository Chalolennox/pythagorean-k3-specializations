#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <fstream>
#include <utility>
using namespace std;
using ll=long long;
struct Point{int x=0,y=0;bool inf=true;};
int main(int argc,char**argv){
 vector<pair<int,int>> shapes;
 for(int len:{1,3})for(int c=0;c<(len==1?3:27);c++)shapes.push_back({len,c});
 if(argc>1){ifstream in(argv[1]);assert(in);int l,c;while(in>>l>>c)shapes.push_back({l,c});}
 for(int p:{307,7743563}){
  int r=p==307?163:3872025,g=p==307?1:15;
  vector<int> inv(p);inv[1]=1;for(int i=2;i<p;i++)inv[i]=(ll)(p-p/i)*inv[p%i]%p;
  vector<int8_t> chi(p,-1);chi[0]=0;for(int i=1;i<=p/2;i++)chi[(ll)i*i%p]=1;
  auto mod=[&](ll a){a%=p;return int(a<0?a+p:a);};
  auto addP=[&](Point Q){if(Q.inf)return Point{1,1,false};int m;
   if(Q.x==1){if(Q.y==p-1)return Point{};assert(Q.y==1);m=inv[2];}
   else m=mod((ll)(Q.y-1)*inv[mod(Q.x-1)]);
   int x=mod((ll)m*m+1-Q.x);return Point{x,mod((ll)m*(Q.x-x)-Q.y),false};};
  // Sequence indexed by starting gap2 edge n: b_p(n+1). Scan one complete orbit.
  vector<int> b(r);
  Point Q;
  for(int n=0;n<r;n++){
   assert(Q.inf==(n==0));int s=Q.inf?chi[p-1]:chi[mod(inv[4]-Q.x)];
   b[(n+r-1)%r]=s;Q=addP(Q);
  }
  assert(Q.inf);
  vector<int> ps(2*r+1),pz(2*r+1);
  for(int i=0;i<2*r;i++){
   assert((b[i%r]==0)==(i%r==1||i%r==r-3));
   ps[i+1]=ps[i]^(b[i%r]<0);pz[i+1]=pz[i]+(b[i%r]==0);
  }
  for(auto [len,code]:shapes){
    vector<int> ds(len),ends(len+1);int z=code;
    for(int j=0;j<len;j++){ds[j]=1+z%3;z/=3;ends[j+1]=ends[j]+ds[j];}
    vector<vector<ll>> counts(g,vector<ll>(1<<len));
    for(int n=0;n<r;n++){
     if(pz[n+ends[len]]!=pz[n])continue;
     int mask=0;for(int j=0;j<len;j++)mask|=(ps[n+ends[j+1]]^ps[n+ends[j]])<<j;
     counts[n%g][mask]++;
    }
    for(int j=0;j<g;j++)for(int m=0;m<(1<<len);m++)cout<<p<<" "<<len<<" "<<code<<" "<<j<<" "<<m<<" "<<counts[j][m]<<"\n";
  }
 }
}
