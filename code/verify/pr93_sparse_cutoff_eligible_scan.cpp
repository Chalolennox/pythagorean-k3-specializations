// Independent eligible-prime scan using the exact ordinary order engine.
#define main ordinary_main
#include "pr93_packet_cutoff.cpp"
#undef main
using V=vector<int>;
int pw(int a,int n){int b=1;while(n){if(n&1)b=mod(1LL*b*a);a=mod(1LL*a*a);n>>=1;}return b;}
int chi(int a){if(!a)return 0;return pw(a,(p-1)/2)==1?1:-1;}
void trim(V&a){while(!a.empty()&&!a.back())a.pop_back();}
V sub(V a,const V&b){a.resize(max(a.size(),b.size()));for(int i=0;i<(int)b.size();i++)a[i]=mod(a[i]-b[i]);trim(a);return a;}
V rem(V a,const V&b){int z=inv(b.back());for(int i=(int)a.size()-(int)b.size();i>=0;i--){int c=mod(1LL*a[i+b.size()-1]*z);if(c)for(int j=0;j<(int)b.size();j++)a[i+j]=mod(a[i+j]-1LL*c*b[j]);}trim(a);return a;}
V gcdp(V a,V b){while(!b.empty()){V c=rem(a,b);a=b;b=c;}if(!a.empty()){int z=inv(a.back());for(int&x:a)x=mod(1LL*x*z);}return a;}
V pmul(V a,V b,const V&f){if(a.empty()||b.empty())return {};V c(a.size()+b.size()-1);for(int i=0;i<(int)a.size();i++)for(int j=0;j<(int)b.size();j++)c[i+j]=mod(c[i+j]+1LL*a[i]*b[j]);return rem(c,f);}
V power(V a,int n,const V&f){V b{1};a=rem(a,f);while(n){if(n&1)b=pmul(b,a,f);a=pmul(a,a,f);n>>=1;}return b;}
V quotient(V a,const V&b){V c(a.size()-b.size()+1);int z=inv(b.back());for(int i=(int)c.size()-1;i>=0;i--){c[i]=mod(1LL*a[i+b.size()-1]*z);for(int j=0;j<(int)b.size();j++)a[i+j]=mod(a[i+j]-1LL*c[i]*b[j]);}trim(a);assert(a.empty());trim(c);return c;}
void roots(V f,V&out){if(f.size()<=1)return;if(f.size()==2){out.push_back(mod(-1LL*f[0]*inv(f[1])));return;}for(int a=0;a<p;a++){V g=gcdp(f,sub(power(V{a,1},(p-1)/2,f),V{1}));if(g.size()>1&&g.size()<f.size()){roots(g,out);roots(quotient(f,g),out);return;}}assert(false);}
int sqrtm(int a){if(!a)return 0;if(chi(a)!=1)return -1;if(p%4==3)return pw(a,(p+1)/4);int q=p-1,s=0;while(q%2==0)q/=2,s++;int z=2;while(chi(z)!=-1)z++;int c=pw(z,q),x=pw(a,(q+1)/2),t=pw(a,q),m=s;while(t!=1){int i=0,b=t;while(b!=1)b=mod(1LL*b*b),i++;assert(i<m);int d=pw(c,1<<(m-i-1));x=mod(1LL*x*d);c=mod(1LL*d*d);t=mod(1LL*t*c);m=i;}assert(mod(1LL*x*x)==a);return x;}
int main(int argc,char**argv){int X=argc>1?atoi(argv[1]):2000000;vector<bool>s(X+1,true);s[0]=s[1]=false;for(int j=2;j*j<=X;j++)if(s[j])for(int k=j*j;k<=X;k+=j)s[k]=false;cout<<"p,r,h\n";int hits=0,active=0;for(p=5;p<=X;p++)if(s[p]&&p!=23){V f{mod(-1),mod(-24),mod(-30),1},ss;roots(gcdp(f,sub(power(V{0,1},p,f),V{0,1})),ss);vector<Pt> targets;for(int s:ss){int t=sqrtm(s);if(t<0)continue;for(int u:{t,p-t}){if(chi(mod(2LL*u*mod(1-1LL*u*u)))!=1)continue;int x=mod(1-u),y=sqrtm(mod(1LL*x*mod(1LL*x*x-2*x+2)));if(y<0)continue;targets.push_back({x,y});if(y)targets.push_back({x,p-y});}}if(targets.empty())continue;int r=order(),m=ceil(sqrt(r));unordered_map<ll,int> baby;Pt a=O;for(int j=0;j<m;j++){baby[key(a)]=j;a=add(a,P);}Pt step=a==O?O:Pt{a.x,mod(-a.y)};set<int> h;for(auto b:targets){auto orig=b;for(int i=0;i<=r/m;i++){auto it=baby.find(key(b));if(it!=baby.end()){int j=(i*m+it->second)%r;assert(mul(j)==orig);int tt=mod(1-orig.x);assert(chi(mod(2LL*tt*mod(1-1LL*tt*tt)))==1);h.insert(j);break;}b=add(b,step);}}if(!h.empty())active++;for(int j:h){hits++;cout<<p<<','<<r<<','<<j<<'\n';}}cerr<<active<<" primes "<<hits<<" hits\n";}
