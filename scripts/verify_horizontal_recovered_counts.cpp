#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using ll=long long;
struct Point {int x=0,y=0; bool inf=true;};
struct Stat {ll count=0,sum=0;};
int main(int argc,char**argv){
 int mode=argc>1?stoi(argv[1]):0;assert(mode>=0&&mode<=2);
 for(int p:{23,4241,307,7743563}){
  int r = p==23?10:p==4241?1029:p==307?163:3872025;
  int g = p==23?5:p==4241?3:p==307?1:15;
  bool small = p==23||p==4241;
  vector<int> inv(p); inv[1]=1;
  for(int i=2;i<p;i++)inv[i]=(ll)(p-p/i)*inv[p%i]%p;
  vector<int8_t> chi(p,-1);chi[0]=0;
  for(int i=1;i<=p/2;i++)chi[(ll)i*i%p]=1;
  vector<int8_t> t(r),v(r);
  auto mod=[&](ll a){a%=p;return int(a<0?a+p:a);};
  auto addP=[&](Point Q){
    if(Q.inf)return Point{1,1,false};
    int m;
    if(Q.x==1){
       if(Q.y==p-1)return Point{};
       assert(Q.y==1);m=inv[2];
    } else m=mod((ll)(Q.y-1)*inv[mod(Q.x-1)]);
    int x=mod((ll)m*m+1-Q.x);
    return Point{x,mod((ll)m*(Q.x-x)-Q.y),false};
  };
  Point Q;
  int x2=inv[4];
  for(int n=0;n<r;n++){
    assert(Q.inf==(n==0));
    t[n]=Q.inf?chi[p-1]:chi[mod(1-Q.x)];
    v[n]=Q.inf?chi[p-1]:chi[mod(x2-Q.x)];
    assert((t[n]==0)==(n==1||n==r-1));
    assert((v[n]==0)==(n==2||n==r-2));
    Q=addP(Q);
  }
  assert(Q.inf);
  set<int> b1,b2;
  if(small){b1={1,r-2}; if(mode==0)b2={0,r-2}; if(mode==1)b2={r-2};}
  else b2={1,r-3};
  auto at=[&](int n,int off){return (n+off)%r;};
  auto good=[&](int n,int k,int off){return !(k==1?b1:b2).count(at(n,off));};
  vector<Stat> stats[3];for(auto &x:stats)x.resize(g);
  for(int n=0;n<r;n++){
    bool ok2=good(n,2,0);
    bool ok3=ok2&&good(n,1,0)&&good(n,1,1);
    bool ok4=ok2&&good(n,1,0)&&good(n,1,2)&&good(n,2,1);
    int w2=small?1:v[at(n,1)];
    int w3=small?t[at(n,1)]*v[at(n,1)]:v[at(n,1)];
    int w4=small?t[n]*t[at(n,3)]:v[at(n,1)]*v[at(n,2)];
    for(int k=0;k<3;k++){
      bool ok=k==0?ok2:k==1?ok3:ok4;
      int w=k==0?w2:k==1?w3:w4;
      if(ok){assert(w==1||w==-1);stats[k][n%g].count++;stats[k][n%g].sum+=w;}
    }
  }
  for(int k=0;k<3;k++)for(int j=0;j<g;j++)
    cout<<p<<" "<<r<<" "<<g<<" "<<k+2<<" "<<j<<" "<<stats[k][j].count<<" "<<stats[k][j].sum<<"\n";
 }
}
