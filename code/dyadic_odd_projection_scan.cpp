#include <bits/stdc++.h>
using namespace std; using I=long long; I p;
I mod(I x){x%=p;return x<0?x+p:x;}
I inv(I a,I m){I b=m,x=1,y=0;while(b){I q=a/b;I t=a-q*b;a=b;b=t;t=x-q*y;x=y;y=t;}assert(a==1);return (x%m+m)%m;}
I powm(I x,I k){I r=1;while(k){if(k&1)r=r*x%p;x=x*x%p;k>>=1;}return r;}
struct P{I x,y;bool operator==(P b)const{return x==b.x&&y==b.y;}};const P O={-1,-1};
P neg(P a){return a==O?a:P{a.x,mod(-a.y)};}
P add(P a,P b){if(a==O)return b;if(b==O)return a;I s;if(a.x==b.x){if(mod(a.y+b.y)==0)return O;s=mod(mod(3*a.x*a.x-4*a.x+2)*inv(mod(2*a.y),p));}else s=mod(mod(b.y-a.y)*inv(mod(b.x-a.x),p));I x=mod(s*s+2-a.x-b.x);return {x,mod(s*(a.x-x)-a.y)};}
P mul(I k,P a){P r=O;while(k){if(k&1)r=add(r,a);a=add(a,a);k>>=1;}return r;}
I multiple(P S){I H=ceil(2*sqrt((double)p)), L=p+1-H, B=ceil(sqrt(2*H+1.0));unordered_map<I,I> tab;tab.reserve(B*2);P a=O;for(I i=0;i<B;i++){I key=(a.x+1)*p+(a.y+1);tab.emplace(key,i);a=add(a,S);}P step=neg(a);a=neg(mul(L,S));for(I j=0;j<=(2*H)/B+1;j++){I key=(a.x+1)*p+(a.y+1);auto it=tab.find(key);if(it!=tab.end()){I r=L+j*B+it->second;assert(r>0&&mul(r,S)==O);return r;}a=add(a,step);}abort();}
I h(I x){I r=1;for(I c:{-6,-15,100,-189,162,-54})r=mod(r*x+c);return r;}
bool hit(P q){if(q==O||h(q.x))return false;I t=mod(1-q.x),g=mod(2*t*mod(1-t*t));return g&&powm(g,(p-1)/2)==1;}
I ord(I r,P S){I n=r;for(I l=2;l*l<=n;l+=(l==2?1:2))if(n%l==0){while(n%l==0)n/=l;while(r%l==0&&mul(r/l,S)==O)r/=l;}if(n>1)while(r%n==0&&mul(r/n,S)==O)r/=n;return r;}
int main(int argc,char**argv){int N=argc>1?atoi(argv[1]):1000000,lo=argc>2?atoi(argv[2]):5;vector<bool> v(N+1,true);v[0]=v[1]=false;for(I i=2;i*i<=N;i++)if(v[i])for(I j=i*i;j<=N;j+=i)v[j]=false;I count=0,dep[64]={},roots=0;for(p=max(5,lo);p<=N;p++)if(v[p]&&p%3==2&&p!=23){count++;P S=mul(3,{1,1});I r=multiple(S),m=r,a=0;while(m%2==0){m/=2;a++;}I b=1LL<<a;P U=m==1?O:mul(b*inv(b%m,m),S);P V=add(U,U);if(hit(U)||hit(V)){I o=ord(r,S);cout<<"HIT p="<<p<<" multiple="<<r<<" ord="<<o<<" U="<<U.x<<","<<U.y<<" V="<<V.x<<","<<V.y<<" first="<<hit(U)<<" second="<<hit(V)<<endl;return 0;} if(U!=O&&h(U.x)==0||V!=O&&h(V.x)==0){roots++;cout<<"INELIGIBLE p="<<p<<" U="<<U.x<<","<<U.y<<" V="<<V.x<<","<<V.y<<endl;} I o2=a;P W=mul(m,S);while(W==O&&o2>0){o2--;break;} // exact depth by doubling 2-primary component
I d=0;while(W!=O){W=add(W,W);d++;}dep[d]++;}cout<<"DONE count="<<count<<" roots="<<roots<<" range="<<lo<<".."<<N<<" depth counts ";for(int i=0;i<64;i++)if(dep[i])cout<<i<<":"<<dep[i]<<" ";cout<<endl;}
