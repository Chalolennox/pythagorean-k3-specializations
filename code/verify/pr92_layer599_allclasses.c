/* Claude, 2026-12-05.  All-class version of pr92_layer599_independent.c.
   For every prime 5<=p<=Y, p!=599, with 599 | ord(P mod p) (exact order r = 599^a d, a<=2 here), runs over EVERY class
   n = 9 + k*d, k = 0..599^a-1 (i.e. all n = 9 mod d, every residue mod 599^a) and counts sextic hits D(1-x(nP)) = 0 mod p
   and eligible hits ((2t(1-t^2)/p) = 1).  A hit-free prime leaves all 599^a classes available.
   Build: gcc -O2 -o allclasses pr92_layer599_allclasses.c -lm ; run ./allclasses 20000000 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long I;
static I p;
static I md(I a){a%=p;return a<0?a+p:a;}
static I inv(I a){I t=0,nt=1,r=p,nr=md(a);while(nr){I q=r/nr,x;x=t-q*nt;t=nt;nt=x;x=r-q*nr;r=nr;nr=x;}return t<0?t+p:t;}
typedef struct{I x,y;int inf;}Pt;
static Pt add(Pt A,Pt B){if(A.inf)return B;if(B.inf)return A;I k;
  if(A.x==B.x){if(md(A.y+B.y)==0){Pt O={0,0,1};return O;}k=md((3*A.x%p*A.x-4*A.x+2)%p*inv(2*A.y)%p);}
  else k=md((B.y-A.y)%p*inv(B.x-A.x)%p);
  I X=md(k*k%p+2-A.x-B.x);Pt R={X,md(k*md(A.x-X)%p-A.y),0};return R;}
static Pt mul(I n,Pt A){Pt R={0,0,1};while(n){if(n&1)R=add(R,A);A=add(A,A);n>>=1;}return R;}
static I pw(I a,I e){I r=1;a=md(a);while(e){if(e&1)r=r*a%p;a=a*a%p;e>>=1;}return r;}
static I D(I t){I t2=t*t%p,t4=t2*t2%p,t6=t4*t2%p;return md(t6-30*t4-24*t2-1);}
int main(int argc,char**argv){I Y=argc>1?atoll(argv[1]):1000000;char*s=calloc(Y+1,1);
  for(I i=2;i*i<=Y;i*=1){break;}
  for(I i=2;i*i<=Y;i++)if(!s[i])for(I j=i*i;j<=Y;j+=i)s[j]=1;
  I aff=0,classes=0,hits=0,elig=0;Pt P0={1,1,0};
  for(p=5;p<=Y;p+=2){if(s[p]||p==599)continue;
    I H=(I)sqrt(4.0*p);while((H+1)*(H+1)<=4*p)H++;while(H*H>4*p)H--;
    I lo=p+1-H,hi=p+1+H,N=((lo+598)/599)*599;
    for(;N<=hi;N+=599){Pt A=mul(N,P0);if(!A.inf)continue;Pt B=mul(N/599,P0);if(B.inf)continue;
      I r=N,m=N;for(I f=2;f*f<=m;f++){if(m%f)continue;while(m%f==0)m/=f;while(r%f==0){Pt C=mul(r/f,P0);if(C.inf)r/=f;else break;}}
      if(m>1){I f=m;while(r%f==0){Pt C=mul(r/f,P0);if(C.inf)r/=f;else break;}}
      I a=0,d=r;while(d%599==0){d/=599;a++;}if(a<1)break;aff++;
      I M=1;for(int i=0;i<a;i++)M*=599;
      Pt cur=mul(9,P0),step=mul(d,P0);
      for(I k=0;k<M;k++,cur=add(cur,step)){classes++;if(cur.inf)continue;I t=md(1-cur.x);
        if(D(t)==0){hits++;I c=md(2*t%p*md(1-t*t)%p);if(pw(c,(p-1)/2)==1){elig++;printf("ELIGIBLE HIT p=%lld r=%lld k=%lld\n",p,r,k);}else printf("hit p=%lld r=%lld k=%lld\n",p,r,k);}}
      break;}}
  printf("Y=%lld affected primes=%lld classes tested=%lld sextic hits=%lld eligible hits=%lld\n",Y,aff,classes,hits,elig);return 0;}
