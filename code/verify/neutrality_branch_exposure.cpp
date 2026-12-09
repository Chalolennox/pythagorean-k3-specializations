// Compile g++ -O3 -std=c++17 neutrality_branch_exposure.cpp -o branch_exposure
// Run: zcat circle_roots_30m.csv.gz | ./branch_exposure 3000000 > branch_exposure.csv
// Input is the full-circle root sieve CSV, sorted by p,t. For p<=3e7.
// Output: p,d,eligible count on nP,eligible count on nP+T,T in <P> (active union).
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <unordered_map>
#include <iostream>
#include <string>
#include <vector>
using I=uint64_t; I p;
I mm(I a,I b){return a*b%p;}
I sub(I a,I b){return (a+p-b)%p;}
I powm(I a,I e){I r=1;for(;e;e>>=1,a=mm(a,a))if(e&1)r=mm(r,a);return r;}
int chi(I a){return !a?0:powm(a,(p-1)/2)==1?1:-1;}
I sqrtm(I a){assert(chi(a)==1);if(p%4==3)return powm(a,(p+1)/4);I q=p-1;int s=0;while(!(q&1)){q>>=1;++s;}I z=2;while(chi(z)!=-1)++z;I c=powm(z,q),t=powm(a,q),r=powm(a,(q+1)/2);while(t!=1){int i=0;I w=t;while(w!=1){w=mm(w,w);++i;}I b=powm(c,I(1)<<(s-i-1));r=mm(r,b);c=mm(b,b);t=mm(t,c);s=i;}return r;}
struct Pt{I x,y;bool inf;};
Pt O={0,0,true},P={1,1,false},T={0,0,false};
I ei(I a){assert(a);int64_t r=p,s=a,u=0,v=1;while(s){auto q=r/s;auto z=r-q*s;r=s;s=z;z=u-q*v;u=v;v=z;}assert(r==1);return (u%int64_t(p)+p)%p;}
Pt plus(Pt a,Pt b){if(a.inf)return b;if(b.inf)return a;if(a.x==b.x && (a.y+b.y)%p==0)return O;I m=a.x==b.x?mm(sub((3*mm(a.x,a.x)+2)%p,4*a.x%p),ei(2*a.y%p)):mm(sub(b.y,a.y),ei(sub(b.x,a.x)));I x=sub(sub((mm(m,m)+2)%p,a.x),b.x);return{x,sub(mm(m,sub(a.x,x)),a.y),false};}
Pt minus(Pt a){if(!a.inf)a.y=sub(0,a.y);return a;}
I key(Pt a){return a.inf?UINT64_MAX:(a.x<<32)|a.y;}
int main(int argc,char**argv){I B=argc>1?strtoull(argv[1],0,10):3000000;assert(B<=30000000);std::string line;std::getline(std::cin,line);I cur=0;std::vector<Pt> pts;
 auto process=[&](){if(pts.empty())return; p=cur;I m=ceil(sqrt((double)p+1+2*sqrt((double)p)))+1;std::unordered_map<I,I> tab;tab.reserve(m*2);Pt a=O;I d=0;for(I i=0;i<m;i++){if(i&&a.inf){d=i;break;}tab.emplace(key(a),i);a=plus(a,P);}Pt step=a;if(!d){Pt g=step;for(I i=1;i<=m+1;i++){auto it=tab.find(key(g));if(it!=tab.end()){d=i*m-it->second;break;}g=plus(g,step);}assert(d>0);}auto lookup=[&](Pt a){for(I i=0;i*m<d;i++){auto it=tab.find(key(a));if(it!=tab.end() && i*m+it->second<d)return true;a=plus(a,minus(step));}return false;};I c0=0,c1=0;bool tin=lookup(T);for(Pt q:pts){I mult=q.y?2:1;bool v=lookup(q);c0+=mult*v;c1+=mult*(tin?v:lookup(plus(q,T)));}if(c0||c1)std::cout<<p<<","<<d<<","<<c0<<","<<c1<<","<<tin<<"\n";pts.clear();};
 std::cout<<"p,d,c0,c1,T_in_H\n";while(std::getline(std::cin,line)){unsigned long long pp,t,kr;int ch;if(sscanf(line.c_str(),"%llu,%llu,%d,%llu",&pp,&t,&ch,&kr)!=4)abort();if(pp>B)break;if(pp!=cur){process();cur=pp;}p=cur;if(ch!=1)continue;I x=sub(1,t),y2=mm(x,sub((mm(x,x)+2)%p,2*x%p));if(chi(y2)<0)continue;pts.push_back({x,y2?sqrtm(y2):0,false});}process();}
