// Uniform CRT Monte Carlo for finite clocks. Estimates only, not exact densities.
#include <bits/stdc++.h>
using namespace std;using ll=long long;
struct Clock{int p,d;vector<pair<int,ll>> terms;vector<int> hits;};
vector<pair<int,int>> factor(int n){vector<pair<int,int>> f;for(int q=2;q*q<=n;q++)if(n%q==0){int u=1;while(n%q==0){n/=q;u*=q;}f.push_back({q,u});}if(n>1)f.push_back({n,n});return f;}
ll inv(ll a,ll m){ll x=a,y=m,u=1,v=0;while(y){ll q=x/y,t=x%y;x=y;y=t;t=u-q*v;u=v;v=t;}assert(x==1);return (u%m+m)%m;}
int main(int argc,char**argv){
 string path=argv[1];int N=argc>2?atoi(argv[2]):50000;ifstream in(path);string s;getline(in,s);
 vector<Clock> rows;map<int,int> maxpow,basepow;
 ll L=58087565190655LL;
 // L factors are all small; factor exactly.
 ll tmp=L;for(int q=2;1LL*q*q<=tmp;q++)if(tmp%q==0){int u=1;while(tmp%q==0){u*=q;tmp/=q;}basepow[q]=u;maxpow[q]=u;}if(tmp>1){basepow[tmp]=tmp;maxpow[tmp]=tmp;}
 while(getline(in,s)){replace(s.begin(),s.end(),',',' ');istringstream is(s);int p,d,k;is>>p>>d>>k;if(p<=1000)continue;
 if(rows.empty()||rows.back().p!=p){rows.push_back({p,d,{}, {}});for(auto [q,u]:factor(d))maxpow[q]=max(maxpow[q],u);}
 rows.back().hits.push_back(k);}
 vector<int> mod,base;map<int,int> idx;for(auto [q,u]:maxpow){idx[q]=mod.size();mod.push_back(u);base.push_back(basepow.count(q)?basepow[q]:1);}
 for(auto &c:rows)for(auto [q,u]:factor(c.d)){ll m=c.d/u;c.terms.push_back({idx[q], m*inv(m%u,u)});}
 // To avoid needing each term's prime-power in the inner loop, a residue
 // modulo the maximum power is sufficient: its excess multiples of u
 // disappear modulo d after multiplication by m*inv(m mod u,u).
 mt19937_64 rng(20261219);vector<int> a(mod.size()),b(mod.size());
 ll cnt[3][3]{};int limits[]={10000,100000,1000000};
 for(int j=0;j<N;j++){
  for(int i=0;i<(int)mod.size();i++){a[i]=uniform_int_distribution<int>(0,mod[i]-1)(rng);b[i]=a[i]%base[i]+base[i]*uniform_int_distribution<int>(0,mod[i]/base[i]-1)(rng);}
  int s0=0,s1=0,s2=0,t=0;
  for(auto &c:rows){
    while(t<3&&c.p>limits[t]){cnt[t][0]+=s0;cnt[t][1]+=(s0^s1);cnt[t][2]+=(s0^s2);t++;}
    ll x=0,y=0;for(auto [i,m]:c.terms){x+=m*a[i];y+=m*b[i];}x%=c.d;y%=c.d;ll z=(x+L%c.d)%c.d;
    for(int h:c.hits){s0^=(x==h);s1^=(z==h);s2^=(y==h);}
  }
  while(t<3){cnt[t][0]+=s0;cnt[t][1]+=(s0^s1);cnt[t][2]+=(s0^s2);t++;}
 }
 cout<<setprecision(12);
 for(int t=0;t<3;t++){double f=(double)cnt[t][2]/N,C=max(0.,1-2*f);cout<<limits[t]<<" N="<<N<<" odd="<<(double)cnt[t][0]/N<<" L_flip="<<(double)cnt[t][1]/N<<" same_L_class_pair_flip="<<f<<" estimated_conditional_predictor_error_interval=["<<(1-sqrt(C))/2<<","<<f<<"]\n";}
}
