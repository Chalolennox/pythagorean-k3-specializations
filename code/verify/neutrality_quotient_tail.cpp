// Exact quotient diagnostic: compile g++ -O3 -std=c++17 neutrality_quotient_tail.cpp -o quotient_tail
// zcat circle_roots_30m.csv.gz | ./quotient_tail 3000000 > quotient_tail.csv
// Input sorted full-circle root CSV. A failed certificate aborts rather than guessing.
#include <algorithm>
#include <numeric>
#include <tuple>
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
Pt mul(Pt a,I n){Pt r=O;while(n){if(n&1)r=plus(r,a);n>>=1;if(n)a=plus(a,a);}return r;}
I rhs(I x){return mm(x,sub((mm(x,x)+2)%p,2*x%p));}
I brute(){std::vector<bool> sq(p,false);for(I i=1;i<=(p-1)/2;i++)sq[mm(i,i)]=true;I N=1;for(I x=0;x<p;x++){I y=rhs(x);N+=!y?1:sq[y]?2:0;}return N;}
std::vector<I> spf; I fallback=0,eligible=0,ambig=0;
Pt minus(Pt a){if(!a.inf)a.y=sub(0,a.y);return a;}
I key(Pt a){return a.inf?UINT64_MAX:(a.x<<32)|a.y;}
int main(int argc,char**argv){I B=argc>1?strtoull(argv[1],0,10):3000000;assert(B<=30000000);spf.resize(2*B+10);for(I i=2;i<spf.size();i++)if(!spf[i])for(I j=i;j<spf.size();j+=i)if(!spf[j])spf[j]=i;std::string line;std::getline(std::cin,line);I cur=0;std::vector<Pt> pts;
 auto process=[&](){if(pts.empty())return; p=cur;I m=ceil(sqrt((double)p+1+2*sqrt((double)p)))+1;std::unordered_map<I,I> tab;tab.reserve(m*2);Pt a=O;I d=0;for(I i=0;i<m;i++){if(i&&a.inf){d=i;break;}tab.emplace(key(a),i);a=plus(a,P);}Pt step=a;if(!d){Pt g=step;for(I i=1;i<=m+1;i++){auto it=tab.find(key(g));if(it!=tab.end()){d=i*m-it->second;break;}g=plus(g,step);}assert(d>0);}auto lookup=[&](Pt a){for(I i=0;i*m<d;i++){auto it=tab.find(key(a));if(it!=tab.end() && i*m+it->second<d)return true;a=plus(a,minus(step));}return false;};assert(mul(P,d).inf);for(I t=d;t>1;){I l=spf[t];assert(!mul(P,d/l).inf);while(t%l==0)t/=l;}
 I lo=p+1-I(sqrt(4.0*p)),hi=p+1+I(sqrt(4.0*p));std::vector<I> cs;for(I N=(lo+d-1)/d*d;N<=hi;N+=d)if(N%2==0)cs.push_back(N);assert(!cs.empty());if(cs.size()>1){ambig++;for(I x=1;x<p&&x<65&&cs.size()>1;x++){I z=rhs(x);if(chi(z)!=1)continue;Pt Q={x,sqrtm(z),false};cs.erase(std::remove_if(cs.begin(),cs.end(),[&](I n){return !mul(Q,n).inf;}),cs.end());assert(!cs.empty());}}I N;if(cs.size()>1){fallback++;N=brute();assert(std::find(cs.begin(),cs.end(),N)!=cs.end());}else N=cs[0];assert(N%d==0);I idx=N/d;
 auto orderq=[&](Pt Q){I e=idx;for(I t=idx;t>1;){I l=spf[t];while(e%l==0 && lookup(mul(Q,e/l)))e/=l;while(t%l==0)t/=l;}assert(lookup(mul(Q,e)));return e;};
 // Certify quotient cyclic or obtain two-generator presentation.
 std::vector<Pt> cand=pts; cand.push_back(T); for(I x=1;x<p&&x<65;x++){I z=rhs(x);if(chi(z)==1)cand.push_back({x,sqrtm(z),false});}
 bool cyclic=(idx==1 || std::gcd(idx,p-1)==1); I lcm=1; Pt R=O,S=O; I e=1,f=1,rel=0;
 std::vector<I> ords; if(!cyclic){for(Pt r:cand){I o=orderq(r);ords.push_back(o);lcm=std::lcm(lcm,o);if(lcm==idx){cyclic=true;break;}}}
 std::unordered_map<I,I> htab; I mp=I(ceil(sqrt(double(d)))),mr=1;Pt dp=mul(P,mp),dr=O;
 auto build=[&](Pt r,I eo){htab.clear();mr=I(ceil(sqrt(double(eo))));dr=mul(r,mr);htab.reserve(2*mp*mr);Pt z=O;for(I i=0;i<mr;i++){Pt a=z;for(I j=0;j<mp;j++){assert(htab.emplace(key(a),i*mp+j).second);a=plus(a,P);}z=plus(z,r);}};
 auto rep=[&](Pt q,I eo)->int64_t{Pt z=q;for(I i=0;i<eo;i+=mr){Pt a=z;for(I j=0;j<d;j+=mp){auto it=htab.find(key(a));if(it!=htab.end()){I u=i+it->second/mp,v=j+it->second%mp;if(u<eo&&v<d)return int64_t(u);}a=plus(a,minus(dp));}z=plus(z,minus(dr));}return -1;};
 if(!cyclic){
  std::vector<size_t> perm(cand.size());std::iota(perm.begin(),perm.end(),0);std::sort(perm.begin(),perm.end(),[&](size_t a,size_t b){return ords[a]>ords[b];});bool found=false;
  for(size_t j:perm){if(ords[j]==1)continue;R=cand[j];e=ords[j];f=idx/e;build(R,e);
   for(Pt q:cand){I o=f;for(I t=f;t>1;){I l=spf[t];while(o%l==0&&rep(mul(q,o/l),e)>=0)o/=l;while(t%l==0)t/=l;}if(o==f){S=q;int64_t a=rep(mul(S,f),e);assert(a>=0);rel=a;found=true;break;}}
   if(found)break;
  }
  if(!found){fprintf(stderr,"NO GENERATOR CERTIFICATE p=%llu idx=%llu\n",(unsigned long long)p,(unsigned long long)idx);abort();}
 }
 auto coords=[&](Pt q){for(I i=0;i<f;i++){auto j=rep(q,e);if(j>=0)return std::pair<I,I>(j,i);q=plus(q,minus(S));}abort();};
 eligible++; for(Pt q:pts){I e0=orderq(q),e1=orderq(plus(q,T));assert((e0==1)==lookup(q));assert((e1==1)==lookup(plus(q,T)));I j0=0,i0=0,j1=0,i1=0;if(!cyclic){std::tie(j0,i0)=coords(q);std::tie(j1,i1)=coords(plus(q,T));assert((e0==1)==(j0==0&&i0==0));assert((e1==1)==(j1==0&&i1==0));}std::cout<<p<<","<<N<<","<<d<<","<<idx<<","<<q.x<<","<<q.y<<","<<e0<<","<<e1<<","<<cyclic<<","<<e<<","<<f<<","<<rel<<","<<j0<<","<<i0<<","<<j1<<","<<i1<<"\n";}
pts.clear();};
 std::cout<<"p,N,d,I,x,y,e0,e1,cyclic,e,f,rel,j0,i0,j1,i1\n";while(std::getline(std::cin,line)){unsigned long long pp,t,kr;int ch;if(sscanf(line.c_str(),"%llu,%llu,%d,%llu",&pp,&t,&ch,&kr)!=4)abort();if(pp>B)break;if(pp!=cur){process();cur=pp;}p=cur;if(p==23||ch!=1)continue;I x=sub(1,t),y2=rhs(x);if(chi(y2)<0)continue;pts.push_back({x,y2?sqrtm(y2):0,false});}process();fprintf(stderr,"eligible primes=%llu ambiguous N=%llu brute fallback=%llu\n",(unsigned long long)eligible,(unsigned long long)ambig,(unsigned long long)fallback);}
