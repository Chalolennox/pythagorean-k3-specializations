// g++ -O3 -std=c++17 code/verify/orbit_allocation_scan.cpp -o /tmp/orbit_allocation_scan && /tmp/orbit_allocation_scan
// Observed runtime about 6.4 s without compilation. Keep assertions enabled.
// Compile: g++ -O3 -std=c++17 orbit_allocation_scan.cpp -o orbit_allocation_scan
// Run: ./orbit_allocation_scan > orbit_allocation_scan.txt
#include <iostream>
#include <vector>
#include <cstdint>
#include <cmath>
#include <cassert>
using namespace std;
int mod(int64_t x,int p){x%=p;return x<0?x+p:x;}
int main(){
 int B=100000;vector<bool> comp(B+1);
 for(int p=2;p*p<=B;p++)if(!comp[p])for(int k=p*p;k<=B;k+=p)comp[k]=true;
 bool seen[8]={};long double conic=0,pot=0,orbit=0,orb_p=0,idx2mass=0;
 int nr=0,nt=0,nh=0,full=0,active=0,nonfull=0,potential_primes=0,idx2=0,idx2active=0;
 for(int p=5;p<=B;p++){
  if(comp[p]||p==23)continue;
  vector<int8_t> c(p,-1),hit(p,0);c[0]=0;
  for(int64_t a=1;a<=(p-1)/2;a++)c[a*a%p]=1;
  int target=0;
  for(int t=0;t<p;t++){
   int64_t t2=(int64_t)t*t%p,t4=t2*t2%p,t6=t4*t2%p;
   if(mod(t6-30*t4-24*t2-1,p)||c[(t2+1)%p]!=1)continue;
   int z=mod(1-t,p);
   int code=(p%3==1?0:4)+(c[2LL*t%p]==1?0:2)+(c[z]==1?0:1);
   if(!seen[code]){seen[code]=1;cout<<"witness "<<code<<" p="<<p<<" t="<<t<<" z="<<z<<"\n";}
   if(code<6)continue;
   nr+=2;conic+=2.L/p;
   if(code==7)continue;
   target+=2;hit[z]=1;
  }
  if(!target)continue;
  potential_primes++;nt+=target;pot+=(long double)target/p;
  vector<int> inv(p);inv[1]=1;
  for(int i=2;i<p;i++)inv[i]=p-(int64_t)(p/i)*inv[p%i]%p;
  vector<int> H;int x=1,y=1,r=1,h=0;
  while(true){
   h+=hit[x];if(hit[x])H.push_back(r);
   if(x==1&&y==p-1){r++;break;}
   int m=x==1?inv[2]:mod((int64_t)(y-1)*inv[mod(x-1,p)],p);
   int z=mod((int64_t)m*m+1-x,p);y=mod((int64_t)m*(1-z)-1,p);x=z;r++;
   assert(r<p+1+2*sqrt(p)+2);
  }
  int Np=p+1;for(int64_t z=0;z<p;z++)Np+=c[mod(z*mod(z*z-2*z+2,p),p)];
  assert(Np%r==0 && (Np/r)%2==0);
  if(h){cout<<"clock "<<p<<" "<<r;for(int a:H)cout<<" "<<a;cout<<"\n";}
  if(Np==2*r){idx2++;assert(h==target);if(h)idx2active++;idx2mass+=(long double)h/r;}
  nh+=h;orb_p+=(long double)h/p;orbit+=(long double)h/r;
  if(h){active++;if(h==target)full++;else nonfull++;}
 }
 assert(nr==2502 && nt==1248 && nh==780 && active==371);
 cout.precision(15);
 cout<<"conic roots "<<nr<<" mass "<<(double)conic<<" square-z potential "<<nt<<" mass "<<(double)pot
 <<" accessible "<<nh<<" mass/p "<<(double)orb_p<<" mass/r "<<(double)orbit<<" active "<<active
 <<" all targets reached "<<full<<" partial "<<nonfull<<" potential primes "<<potential_primes
 <<" index2 "<<idx2<<" index2 active "<<idx2active<<" index2 mass "<<(double)idx2mass<<"\n";
}
