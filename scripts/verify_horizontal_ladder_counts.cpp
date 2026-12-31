#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using ll=long long;
struct Point{int x=0,y=0;bool inf=true;};
struct Stat{ll count=0,sum=0;};
int main(int argc,char **argv){
 int mode=argc>1?stoi(argv[1]):2; assert(mode==1||mode==2);
 for(int p:{23,4241,307,7743563}){
  int r=p==23?10:p==4241?1029:p==307?163:3872025;
  int g=p==23?5:p==4241?3:p==307?1:15;
  bool small=p==23||p==4241;
  vector<int> inv(p);inv[1]=1;
  for(int i=2;i<p;i++)inv[i]=(ll)(p-p/i)*inv[p%i]%p;
  vector<int8_t> chi(p,-1);chi[0]=0;
  for(int i=1;i<=p/2;i++)chi[(ll)i*i%p]=1;
  auto mod=[&](ll n){n%=p;return int(n<0?n+p:n);};
  auto addP=[&](Point Q){
   if(Q.inf)return Point{1,1,false};
   int m;
   if(Q.x==1){
    if(Q.y==p-1)return Point{};
    assert(Q.y==1);m=inv[2];
   }else m=mod((ll)(Q.y-1)*inv[mod(Q.x-1)]);
   int x=mod((ll)m*m+1-Q.x);
   return Point{x,mod((ll)m*(Q.x-x)-Q.y),false};
  };
  vector<int8_t> a[4];
  for(int h=1;h<=3;h++)if(small||h==2)a[h].resize(r);
  int xh[4]={0,1,inv[4],mod(49LL*inv[9])};
  Point Q;
  for(int n=0;n<r;n++){
   assert(Q.inf==(n==0));
   for(int h=1;h<=3;h++)if(small||h==2){
    a[h][n]=Q.inf?chi[p-1]:chi[mod(xh[h]-Q.x)];
    assert((a[h][n]==0)==(n==h||n==r-h));
   }
   Q=addP(Q);
  }
  assert(Q.inf);
  auto at=[&](int n,int k){return (n+k)%r;};
  auto good1=[&](int n){return !small|| (n!=1 && n!=r-2);};
  auto good2=[&](int n){return small?(mode==2||n!=r-2):(n!=1&&n!=r-3);};
  for(int h=1;h<=3;h++){
   int masks=1<<(h-1);
   vector<vector<Stat>> stats(masks,vector<Stat>(g));
   for(int n=0;n<r;n++){
    if(!good1(n)||!good1(at(n,2*h)))continue;
    bool rails=true;
    for(int j=0;j<2*h;j++)rails&=good2(at(n,j));
    if(!rails)continue;
    int w=1;
    if(small)w=a[h][at(n,h-1)]*a[h][at(n,h+2)];
    else for(int j=1;j<=2*h;j++)w*=a[2][at(n,j)];
    assert(w==1||w==-1);
    int mask=0;
    for(int j=1;j<h;j++)if(good1(at(n,2*j)))mask|=1<<(j-1);
    for(int m=0;m<masks;m++)if((m&mask)==m){
     stats[m][n%g].count++;stats[m][n%g].sum+=w;
    }
   }
   for(int m=0;m<masks;m++)for(int j=0;j<g;j++)
    cout<<mode<<" "<<p<<" "<<r<<" "<<g<<" "<<h<<" "<<m<<" "<<j<<" "<<stats[m][j].count<<" "<<stats[m][j].sum<<"\n";
  }
 }
}
