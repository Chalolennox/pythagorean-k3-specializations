// C++17, no external dependencies. Exact ideal relations for 3P.
#include <bits/stdc++.h>
using namespace std; using ll=long long; using U=uint64_t;
ll f(ll x){return x*x*x-1519*x+29520;}
ll inv(ll a,int p){ll r=1;for(int e=p-2;e;e>>=1,a=a*a%p)if(e&1)r=r*a%p;return r;}
int main(){
  // Maximal order Z[alpha]; Minkowski bound <27600.
  assert(307LL*7743563==2377273841LL);
  for(int p:{307,7743563})for(int d=2;1LL*d*d<=p;d++)assert(p%d);
  assert(-4LL*(-1519)*(-1519)*(-1519)-27LL*29520*29520==-9509095364LL);
  int B=27600;vector<int> ps;
  for(int p=2;p<=B;p++){bool ok=true;for(int q:ps){if(q*q>p)break;if(p%q==0){ok=false;break;}}if(ok)ps.push_back(p);}
  map<pair<int,int>,vector<int>> coords; int n=0;
  for(int p:ps){vector<int> roots;for(int x=0;x<p;x++)if(f(x)%p==0)roots.push_back(x);
    if(roots.size()==1){assert((3LL*roots[0]*roots[0]-1519)%p);coords[{p,roots[0]}]={n++};}
    else if(roots.size()==3){coords[{p,roots[0]}]={n};coords[{p,roots[1]}]={n+1};coords[{p,roots[2]}]={n,n+1};n+=2;}
    else if(roots.size()==2){assert(p==2||p==307);for(int x:roots)if((3LL*x*x-1519)%p==0)coords[{p,x}]={n++};else coords[{p,x}]={};}
  }
  assert(n==2447);int W=(n+63)/64;vector<vector<U>> piv(n);int rank=0;
  auto insert=[&](vector<U>&row){for(int j=W-1;j>=0;j--)while(row[j]){int k=64*j+63-__builtin_clzll(row[j]);if(piv[k].empty()){piv[k]=row;rank++;return true;}for(int i=0;i<=j;i++)row[i]^=piv[k][i];}return false;};
  int smooth=0;
  for(int b=1;b<=20&&rank<2446;b++)for(int a=-2500;a<=2500&&rank<2446;a++){
    if(gcd(a,b)!=1)continue;
    ll N=abs((ll)a*a*a-1519LL*a*b*b-29520LL*b*b*b);assert(N);vector<int> fac;
    for(int p:ps){if((ll)p*p>N)break;if(N%p)continue;int e=0;while(N%p==0)N/=p,e++;if(e&1)fac.push_back(p);}
    if(N>1){if(N>B)continue;fac.push_back((int)N);}smooth++;
    vector<U> row(W);for(int p:fac){assert(b%p);int r=((-(ll)a*inv(b%p,p))%p+p)%p;auto it=coords.find({p,r});assert(it!=coords.end());for(int k:it->second)row[k/64]^=1ULL<<(k%64);}insert(row);
  }
  assert(rank==2446);for(int j=0;j<n;j++)assert(piv[j].empty()==(j==2));
  assert(coords.at({3,0})==vector<int>{1});assert(coords.at({3,1})==vector<int>{2});
  assert(coords.at({3,2})==(vector<int>{1,2}));
  // In the remaining 1-d quotient, the class of (3,alpha) vanishes
  // and (3,alpha-1) generates, because pivots have no larger bit.
  cout<<"Ideal relation rank "<<rank<<"/"<<n<<"; smooth elements "<<smooth<<"\n";
  cout<<"Only free coordinate: prime (3,alpha-1); (3,alpha) vanishes\n";
  cout<<"Class group mod 2 dimension <=1; if 1, split-3 valuation constraint nonzero\nPASS\n";
}
