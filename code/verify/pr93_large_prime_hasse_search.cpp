#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;
mpz_class p;
mpz_class mod(mpz_class x){mpz_mod(x.get_mpz_t(),x.get_mpz_t(),p.get_mpz_t());return x;}
struct Pt{mpz_class x,y;bool inf=true;Pt(){} Pt(mpz_class x,mpz_class y):x(x),y(y),inf(false){}};
Pt neg(Pt a){if(!a.inf)a.y=mod(-a.y);return a;}
Pt add(const Pt &a,const Pt &b){
 if(a.inf)return b;if(b.inf)return a;
 mpz_class num,den,inv;
 if(a.x==b.x){if(mod(a.y+b.y)==0)return Pt();num=mod(3*a.x*a.x-4*a.x+2);den=mod(2*a.y);}
 else{num=mod(b.y-a.y);den=mod(b.x-a.x);}
 if(!mpz_invert(inv.get_mpz_t(),den.get_mpz_t(),p.get_mpz_t()))throw runtime_error("nonunit");
 mpz_class l=mod(num*inv),x=mod(l*l+2-a.x-b.x);return Pt(x,mod(l*(a.x-x)-a.y));
}
Pt mul(mpz_class n,Pt a){Pt b;while(n>0){if(mpz_odd_p(n.get_mpz_t()))b=add(b,a);a=add(a,a);n>>=1;}return b;}
struct Entry{uint64_t h;uint32_t j;bool operator<(const Entry& o)const{return h<o.h||(h==o.h&&j<o.j);}};
int main(int argc,char**argv){
 if(argc!=2)return 2;p=mpz_class(argv[1]);Pt P(1,1);
 mpz_class B=4*p;mpz_sqrt(B.get_mpz_t(),B.get_mpz_t());
 mpz_class lo=p+1-B,hi=p+1+B,h=B;mpz_sqrt(h.get_mpz_t(),h.get_mpz_t());unsigned long m=h.get_ui()+1;
 if(m>10000000)throw runtime_error("large table");
 cerr<<"m="<<m<<endl;
 vector<Entry> rows;rows.reserve(m);Pt Q;
 for(unsigned long j=1;j<=m;j++){Q=add(Q,P);if(Q.inf){cout<<"annihilator "<<j<<endl;return 0;}rows.push_back({Q.x.get_ui(),(uint32_t)j});}
 sort(rows.begin(),rows.end());cerr<<"baby done"<<endl;
 mpz_class center=lo+m;Pt G=mul(center,P),step=mul(mpz_class(2*m),P);
 for(;center-m<=hi;center+=2*m,G=add(G,step)){
  if(G.inf){cout<<"annihilator "<<center<<endl;return 0;}
  auto it=lower_bound(rows.begin(),rows.end(),Entry{G.x.get_ui(),0});
  for(;it!=rows.end()&&it->h==G.x.get_ui();it++){
   for(int s:{-1,1}){mpz_class n=center+s*(long)it->j;if(n>=lo&&n<=hi&&mul(n,P).inf){cout<<"annihilator "<<n<<endl;return 0;}}
  }
 }
 throw runtime_error("Hasse search failed");
}
