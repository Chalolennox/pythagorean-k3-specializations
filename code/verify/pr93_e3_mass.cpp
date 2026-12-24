// PR93 section 40: explicit e3 rare-mask mass, exact upward rounding.
// g++ -O3 -std=c++17 pr93_e3_mass.cpp -o e3_mass && ./e3_mass 100000
#include <bits/stdc++.h>
using namespace std; using I=long long; using W=__int128_t;
I p;
I mod(I a){a%=p;return a<0?a+p:a;}
I inv(I a){I b=p,u=1,v=0;while(b){I q=a/b;I t=a-q*b;a=b;b=t;t=u-q*v;u=v;v=t;}assert(a==1);return mod(u);}
struct Pt{I x,y;bool operator==(const Pt& b)const{return x==b.x&&y==b.y;}};Pt O={-1,-1},P={1,1};
Pt add(Pt a,Pt b){if(a==O)return b;if(b==O)return a;if(a.x==b.x&&mod(a.y+b.y)==0)return O;I l=a.x==b.x?mod(mod(3*a.x*a.x-4*a.x+2)*inv(mod(2*a.y))):mod(mod(b.y-a.y)*inv(mod(b.x-a.x)));I x=mod(l*l+2-a.x-b.x);return {x,mod(l*(a.x-x)-a.y)};}
Pt mul(I n){Pt a=O,b=P;while(n){if(n&1)a=add(a,b);b=add(b,b);n>>=1;}return a;}
I key(Pt a){return a==O?-1:a.x*p+a.y;}
I order(){I m=sqrt(p+1+2*sqrt(p))+2;unordered_map<I,I> tab;tab.reserve(m*2);Pt a=O;for(I j=0;j<m;j++){if(tab.count(key(a)))return j;tab[key(a)]=j;a=add(a,P);}Pt b=a;for(I i=1;i<=m+1;i++){auto it=tab.find(key(b));if(it!=tab.end()){I r=i*m-it->second;assert(r>0&&mul(r)==O);I s=r;for(I q=2;q*q<=s;q++)if(s%q==0){while(s%q==0)s/=q;while(r%q==0&&mul(r/q)==O)r/=q;}if(s>1)while(r%s==0&&mul(r/s)==O)r/=s;assert(mul(r)==O);return r;}b=add(b,a);}abort();}
I D(I t){I s=mod(t*t);return mod(mod(s*s)*s-30*s*s-24*s-1);}
I M; I mm(I a,I b){return W(a)*b%M;} I md(I a){a%=M;return a<0?a+M:a;} using Pair=pair<I,I>;
Pair dbl(Pair a){auto [x,z]=a;I xx=mm(x,x),zz=mm(z,z),xz=mm(x,z);I u=md(xx-2*zz);return {mm(u,u),mm(md(4*xz),md(xx-2*xz+2*zz))};}
Pair df(Pair a,Pair b){auto [x,z]=a;auto [y,w]=b;I u=md(mm(x,y)-2*mm(z,w)),v=md(mm(x,w)-mm(y,z));return {mm(u,u),mm(v,v)};}
Pair lad(I n){Pair a={1,0},b={1,1};for(I i=63-__builtin_clzll(n);i>=0;i--){Pair s=df(a,b);if((n>>i)&1){a=s;b=dbl(b);}else{a=dbl(a);b=s;}}return a;}
int main(int argc,char**argv){int B=argc>1?atoi(argv[1]):100000;assert(B>=5&&B<=100000);vector<bool> prime(B+1,true);prime[0]=prime[1]=false;for(I i=2;i*i<=B;i++)if(prime[i])for(I j=i*i;j<=B;j+=i)prime[j]=false;const I S=1000000000000LL;I sum=0,small=0,count=0,exceptions=0,hitpr=0;for(p=5;p<=B;p++)if(prime[p]&&(p%12==5||p%12==7)){I r=order();count++; M=p*p*p;auto [x,z]=lad(r);assert(x%p!=0&&z%(p*p)==0);bool exceptional=z==0;I h=12;if(p<=2000||exceptional){h=0;Pt a=O;for(I k=1;k<r;k++){a=add(a,P);if(D(mod(1-a.x))==0){h++; if(p<=100)cout<<"hit "<<p<<" "<<r<<" "<<k<<"\n";}}assert(add(a,P)==O);if(h)hitpr++;}if(exceptional){cout<<"exception "<<p<<" "<<r<<" hits "<<h<<"\n";exceptions++;assert(h==0);}I den=r*(p+1);I term=(h*S+den-1)/den;sum+=term;if(p<=2000)small+=term;}cout<<"count "<<count<<" exceptions "<<exceptions<<" smallhitpr "<<hitpr<<" smallnumerator "<<small<<" totalnumerator "<<sum<<" scale "<<S<<"\n";}
