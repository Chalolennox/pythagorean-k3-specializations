#include <gmpxx.h>
#include <bits/stdc++.h>
using namespace std;using Z=mpz_class;struct X{Z a,b;};
Z gcd(const Z&a,const Z&b){Z g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return g;}
X norm(Z a,Z b){Z g=gcd(a,b);return {a/g,b/g};}
X dbl(const X&p){Z a=p.a,b=p.b,u=a*a-2*b*b;return norm(u*u,4*a*b*(a*a-2*a*b+2*b*b));}
X add(const X&p,const X&q){Z u=p.a*q.a-2*p.b*q.b,v=p.a*q.b-p.b*q.a;return norm(u*u,v*v);}
map<int,X> memo{{0,{1,0}},{1,{1,1}}};
const X& pt(int n){auto i=memo.find(n);if(i!=memo.end())return i->second; if(n%2==0) return memo.emplace(n,dbl(pt(n/2))).first->second;return memo.emplace(n,add(pt(n/2),pt(n/2+1))).first->second;}
void strip(Z &a,const Z &b){while(true){Z g=gcd(a,b);if(g==1)return;a/=g;}}
int main(int argc,char**argv){int R=argc>1?atoi(argv[1]):1014;Z small=1;for(int p=2;p<=10000;p++){bool isp=true;for(int q=2;q*q<=p;q++)if(p%q==0){isp=false;break;}if(isp)small*=p;}for(int r=169;r<=R;r+=169){Z B=pt(r).b;int v=r;for(int q=2;q<=v;q++)if(v%q==0){strip(B,pt(r/q).b);while(v%q==0)v/=q;}strip(B,small);int hits=0;for(int h=1;h<=r/2;h++){auto &x=pt(h);Z u=(x.b-x.a)%B,v=x.b%B;Z a=u*u%B,b=v*v%B;Z f=((a-30*b)*a-24*b*b)*a-b*b*b;Z g=gcd(f,B);if(g!=1){hits++;cout<<"HIT "<<r<<" "<<h<<" "<<g<<endl;}}cout<<r<<" "<<mpz_sizeinbase(B.get_mpz_t(),2)<<" "<<r/2<<" "<<hits<<endl;}}
