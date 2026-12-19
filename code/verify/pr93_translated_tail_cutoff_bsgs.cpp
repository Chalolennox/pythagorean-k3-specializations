// Exact finite-field scan of Q_k=(864k+3)P+T via BSGS. No rational factorization.
#include <bits/stdc++.h>
using namespace std; using ll=long long;
int p; int mod(ll a){a%=p;return a<0?a+p:a;}
int powm(int a,int n){int b=1;while(n){if(n&1)b=mod(1LL*b*a);a=mod(1LL*a*a);n>>=1;}return b;}
int inv(int a){int b=p,u=1,v=0;while(b){int q=a/b,t=a%b;a=b;b=t;t=u-q*v;u=v;v=t;}assert(a==1);return mod(u);}
int chi(int a){if(!a)return 0;return powm(a,(p-1)/2)==1?1:-1;}
int D(int t){int s=mod(1LL*t*t);return mod(1LL*mod(1LL*mod(s-30)*s-24)*s-1);}
int eligible(int t){int s=mod(1LL*t*t);return D(t)==0&&chi(mod(2LL*t*mod(1-s)))==1;}
struct Pt{int x,y;};Pt O{-1,0},P{1,1};bool eq(Pt a,Pt b){return a.x==b.x&&a.y==b.y;}Pt neg(Pt a){return a.x<0?a:Pt{a.x,mod(-a.y)};}Pt add(Pt a,Pt b){if(a.x<0)return b;if(b.x<0)return a;int l;if(a.x==b.x){if(mod(a.y+b.y)==0)return O;assert(a.y==b.y);l=mod(1LL*mod(3LL*a.x*a.x-4LL*a.x+2)*inv(mod(2*a.y)));}else l=mod(1LL*mod(b.y-a.y)*inv(mod(b.x-a.x)));int x=mod(1LL*l*l+2-a.x-b.x);return{x,mod(1LL*l*(a.x-x)-a.y)};}

using V=vector<int>;
void trim(V& a){while(!a.empty()&&!a.back())a.pop_back();}
V sub(V a,const V& b){a.resize(max(a.size(),b.size()));for(int i=0;i<(int)b.size();i++)a[i]=mod(a[i]-b[i]);trim(a);return a;}
V rem(V a,const V& b){int z=inv(b.back());for(int i=(int)a.size()-(int)b.size();i>=0;i--){int c=mod(1LL*a[i+b.size()-1]*z);if(c)for(int j=0;j<(int)b.size();j++)a[i+j]=mod(a[i+j]-1LL*c*b[j]);}trim(a);return a;}
V gcdp(V a,V b){while(!b.empty()){V c=rem(a,b);a=b;b=c;}if(!a.empty()){int z=inv(a.back());for(int& x:a)x=mod(1LL*x*z);}return a;}
V mul(V a,V b,const V& f){if(a.empty()||b.empty())return {};V c(a.size()+b.size()-1);for(int i=0;i<(int)a.size();i++)for(int j=0;j<(int)b.size();j++)c[i+j]=mod(c[i+j]+1LL*a[i]*b[j]);return rem(c,f);}
V power(V a,int n,const V& f){V b{1};a=rem(a,f);while(n){if(n&1)b=mul(b,a,f);a=mul(a,a,f);n>>=1;}return b;}
V quotient(V a,const V& b){V c(a.size()-b.size()+1);int z=inv(b.back());for(int i=(int)c.size()-1;i>=0;i--){c[i]=mod(1LL*a[i+b.size()-1]*z);for(int j=0;j<(int)b.size();j++)a[i+j]=mod(a[i+j]-1LL*c[i]*b[j]);}trim(a);assert(a.empty());trim(c);return c;}
void roots(V f,V& out){if(f.size()<=1)return;if(f.size()==2){out.push_back(mod(-1LL*f[0]*inv(f[1])));return;}for(int a=0;a<p;a++){V g=gcdp(f,sub(power(V{a,1},(p-1)/2,f),V{1}));if(g.size()>1&&g.size()<f.size()){roots(g,out);roots(quotient(f,g),out);return;}}assert(false);}
int sqrtm(int a){if(!a)return 0;if(chi(a)!=1)return -1;if(p%4==3)return powm(a,(p+1)/4);int q=p-1,s=0;while(q%2==0)q/=2,s++;int z=2;while(chi(z)!=-1)z++;int c=powm(z,q),x=powm(a,(q+1)/2),t=powm(a,q),m=s;while(t!=1){int i=1,b=mod(1LL*t*t);while(b!=1){b=mod(1LL*b*b);i++;}assert(i<m);int d=powm(c,1<<(m-i-1));x=mod(1LL*x*d);c=mod(1LL*d*d);t=mod(1LL*t*c);m=i;}assert(mod(1LL*x*x)==a);return x;}
Pt mult(int n,Pt a){Pt b=O;while(n){if(n&1)b=add(b,a);a=add(a,a);n>>=1;}return b;}
ll key(Pt a){return a.x<0?-1:1LL*a.x*p+a.y;}
int main(int argc,char**argv){
 int hi=argc>1?atoi(argv[1]):1000000,lo=argc>2?atoi(argv[2]):5;
 vector<bool> isp(hi+1,true); isp[0]=isp[1]=false;
 for(int j=2;j*j<=hi;j++)if(isp[j])for(int k=j*j;k<=hi;k+=j)isp[k]=false;
 cout<<"p,r,k_mod_r\n"; int active=0,hit=0,checked=0;
 for(p=max(5,lo);p<=hi;p++)if(isp[p]){
  Pt Q=add(mult(3,P),Pt{0,0}), R=mult(864,P);
  if(p==23){ // direct walk includes the ramified sextic prime
    Pt a=Q; vector<int> hits; int r=0;
    do {if(a.x>=0&&eligible(mod(1-a.x)))hits.push_back(r);a=add(a,R);r++;}while(!eq(a,Q));
    if(!hits.empty()){active++;for(int k:hits){cout<<p<<','<<r<<','<<k<<'\n';hit++;}} continue;
  }
  V f{mod(-1),mod(-24),mod(-30),1},ss;
  roots(gcdp(f,sub(power(V{0,1},p,f),V{0,1})),ss);
  vector<Pt> targets;
  for(int s:ss){
    int t=sqrtm(s); if(t<0)continue;assert(t);
    for(int u:{t,p-t})if(eligible(u)){
      int x=mod(1-u),y=sqrtm(mod(1LL*x*mod(1LL*x*x-2*x+2)));if(y<0)continue;
      targets.push_back({x,y});if(y)targets.push_back({x,p-y});
    }
  }
  if(targets.empty())continue;checked++;
  int bound=p+1+2*ceil(sqrt(p)),m=ceil(sqrt(bound));
  unordered_map<ll,int> baby;baby.reserve(2*m);Pt a=O;int r=0;
  for(int j=0;j<m;j++){if(j&&a.x<0){r=j;break;} baby.emplace(key(a),j);a=add(a,R);}
  Pt step=a;
  if(!r){Pt b=step;for(int i=1;i<=bound/m+1;i++){auto it=baby.find(key(b));if(it!=baby.end()){r=i*m-it->second;break;}b=add(b,step);}assert(r&&r<=bound);}
  assert(mult(r,R).x<0);
  // Independent minimal order certification.
  int tmp=r;for(int ell=2;ell*ell<=tmp;ell++)if(tmp%ell==0){assert(mult(r/ell,R).x>=0);while(tmp%ell==0)tmp/=ell;}if(tmp>1)assert(mult(r/tmp,R).x>=0);
  vector<int> hits;
  for(Pt q:targets){
    Pt b=add(q,neg(Q)), negstep=neg(step);
    for(int i=0;i<=r/m;i++){auto it=baby.find(key(b));if(it!=baby.end()){
      int k=(i*m+it->second)%r;assert(eq(add(Q,mult(k,R)),q));hits.push_back(k);break;
    }b=add(b,negstep);}
  }
  sort(hits.begin(),hits.end());hits.erase(unique(hits.begin(),hits.end()),hits.end());
  if(!hits.empty()){active++;for(int k:hits){cout<<p<<','<<r<<','<<k<<'\n';hit++;}}
 }
 cerr<<"active="<<active<<" hits="<<hit<<" candidate primes="<<checked<<"\n";
}
