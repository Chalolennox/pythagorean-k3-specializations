// Exact joint eligible/ineligible hit-class scan. C++17 + OpenMP.
// Input: inclusive lower/upper prime bounds (upper <= 1000000000).
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; using I=long long; using V=vector<I>;
struct F { I p; I m(I x)const{x%=p;return x<0?x+p:x;} I mul(I a,I b)const{return a*b%p;} I pw(I a,I n)const{I b=1;for(;n;n>>=1,a=mul(a,a))if(n&1)b=mul(b,a);return b;} I inv(I a)const{I b=p,x=1,y=0; while(b){I q=a/b; I r=a-q*b;a=b;b=r;r=x-q*y;x=y;y=r;}assert(a==1);return m(x);} int chi(I a)const{a=m(a);return !a?0:pw(a,(p-1)/2)==1?1:-1;}
 I sqrt(I a)const{if(!a)return 0;assert(chi(a)==1);if(p%4==3)return pw(a,(p+1)/4);I q=p-1,s=0;while(!(q&1))q>>=1,++s;I z=2;while(chi(z)!=-1)++z;I c=pw(z,q),x=pw(a,(q+1)/2),t=pw(a,q);while(t!=1){I i=0,u=t;while(u!=1)u=mul(u,u),++i;assert(i<s);I b=pw(c,1LL<<(s-i-1));x=mul(x,b);c=mul(b,b);t=mul(t,c);s=i;}return x;}
 void trim(V &a)const{while(!a.empty()&&!a.back())a.pop_back();}
 V rem(V a,const V&b)const{assert(!b.empty());I c=inv(b.back());while(a.size()>=b.size()){int k=a.size()-b.size();I x=mul(a.back(),c);for(int j=0;j<(int)b.size();j++)a[k+j]=m(a[k+j]-mul(x,b[j]));trim(a);}return a;}
 V monic(V a)const{if(a.empty())return a;I c=inv(a.back());for(auto &x:a)x=mul(x,c);return a;}
 V gcd(V a,V b)const{while(!b.empty()){V r=rem(a,b);a=move(b);b=move(r);}return monic(a);}
 V pmul(const V&a,const V&b,const V&f)const{if(a.empty()||b.empty())return {};V c(a.size()+b.size()-1);for(int i=0;i<(int)a.size();i++)for(int j=0;j<(int)b.size();j++)c[i+j]=(c[i+j]+mul(a[i],b[j]))%p;trim(c);return rem(c,f);}
 V ppow(V a,I n,const V&f)const{V b={1};a=rem(a,f);for(;n;n>>=1){if(n&1)b=pmul(b,a,f);if(n>1)a=pmul(a,a,f);}return b;}
 V quotient(V a,const V&b)const{V q(a.size()-b.size()+1);I c=inv(b.back());while(a.size()>=b.size()){int k=a.size()-b.size();I x=mul(a.back(),c);q[k]=x;for(int j=0;j<(int)b.size();j++)a[k+j]=m(a[k+j]-mul(x,b[j]));trim(a);}assert(a.empty());trim(q);return q;}
 void split(const V&g,V&out,mt19937_64&rng)const{if(g.size()<2)return;if(g.size()==2){out.push_back(m(-mul(g[0],inv(g[1]))));return;}for(;;){I a=rng()%p;V h=ppow({a,1},(p-1)/2,g);if(h.empty())h={p-1};else h[0]=m(h[0]-1);trim(h);V d=gcd(g,h);if(d.size()<=1||d.size()==g.size())continue;split(d,out,rng);split(quotient(g,d),out,rng);return;}}
 V roots()const{V g={m(-1),m(-24),m(-30),1};V h=ppow({0,1},p,g);h.resize(max<size_t>(2,h.size()));h[1]=m(h[1]-1);trim(h);V a=gcd(g,h),s,t;mt19937_64 rng(p);split(a,s,rng);for(I u:s)if(chi(u)==1){I v=sqrt(u);t.push_back(v);t.push_back(p-v);}return t;}
 struct Pt{I x,y;}; Pt O{-1,0},P{1,1};
 bool inf(Pt a)const{return a.x<0;} I key(Pt a)const{return inf(a)?0:1+a.x*p+a.y;} Pt neg(Pt a)const{if(!inf(a))a.y=m(-a.y);return a;}
 Pt add(Pt a,Pt b)const{if(inf(a))return b;if(inf(b))return a;I s;if(a.x==b.x){if(m(a.y+b.y)==0)return O;s=mul(m(3*mul(a.x,a.x)-4*a.x+2),inv(m(2*a.y)));}else s=mul(m(b.y-a.y),inv(m(b.x-a.x)));I w=m(mul(s,s)+2-a.x-b.x);return {w,m(mul(s,m(a.x-w))-a.y)};}
 string scan()const{vector<pair<Pt,int>> T;for(I t:roots()){I t2=mul(t,t),x=m(1-t),s=m(1+t2);if(chi(x)!=1||chi(s)!=1)continue;int ch=chi(mul(m(2*t),m(1-t2)));assert(ch);I y=sqrt(mul(x,s));T.push_back({{x,y},ch});T.push_back({{x,p-y},ch});}if(T.empty())return ""; I U=p+1+(I)sqrtl(4.L*p),M=(I)sqrtl(U)+1,d=0;unordered_map<I,I> baby;baby.reserve(M*2);baby[0]=0;Pt cur=O;for(I j=1;j<=M;j++){cur=add(cur,P);if(inf(cur)){d=j;break;}if(j<M)baby[key(cur)]=j;}
 Pt step=cur; bool shortd=d!=0;if(!d){for(I i=1;i<=M;i++){auto it=baby.find(key(cur));if(it!=baby.end()){d=i*M-it->second;break;}cur=add(cur,step);}assert(d>M&&d<=U);} set<I> e,j;for(auto [a,ch]:T){if(shortd){auto it=baby.find(key(a));if(it!=baby.end())(ch==1?e:j).insert(it->second);}else{for(I i=0;i<=(d-1)/M;i++){auto it=baby.find(key(a));if(it!=baby.end()){(ch==1?e:j).insert((i*M+it->second)%d);break;}a=add(a,neg(step));}}}if(e.empty()&&j.empty())return "";for(I h:e){assert(h&&e.count(d-h)&&!e.count((h+2)%d));}for(I h:j)assert(h&&j.count(d-h));ostringstream o;o<<p<<' '<<d<<' '<<e.size();for(I h:e)o<<' '<<h;o<<' '<<j.size();for(I h:j)o<<' '<<h;return o.str();}
};
int main(int argc,char**argv){assert(argc==3);int L=stoi(argv[1]),B=stoi(argv[2]);assert(L>=5&&B>=L&&B<=1000000000);vector<bool> c(B+1);vector<int> primes;for(int p=2;p<=B;p++)if(!c[p]){if(p>=L)primes.push_back(p);if((I)p*p<=B)for(I j=(I)p*p;j<=B;j+=p)c[j]=true;}vector<string> rows(primes.size());
#pragma omp parallel for schedule(dynamic,64)
 for(size_t i=0;i<primes.size();i++)rows[i]=F{primes[i]}.scan();
 for(auto&s:rows)if(!s.empty())cout<<s<<'\n';cerr<<"PASS primes="<<primes.size()<<" range="<<L<<".."<<B<<'\n';}
