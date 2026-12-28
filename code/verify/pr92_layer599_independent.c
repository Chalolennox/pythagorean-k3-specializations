/* Claude, 2026-12-05.  Independent scan (no GMP, own code) for notes/EXACT_FIRST_599_TORSION_LAYER: for every prime 5<=p<=Y, p!=599,
   find whether 599 | ord(P mod p) (Hasse-interval multiples of 599 annihilating P), compute the exact order r = 599^a d, and test the
   prescribed profinite class n = 9 (mod d), n = n_* (mod 599^a), where n_* = 9+306 z_*, z_* = 133 + 421*599 (mod 599^2) is the 599-adic
   root of D(t_n)=0 found by the Hensel lift.  Reports affected primes, layer-2 primes and sextic hits (t=1-x(nP) with D(t)=0 mod p).
   Build: gcc -O2 -o layer599_indep pr92_layer599_independent.c -lm ;  run: ./layer599_indep 20000000 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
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
static I D(I t){I t2=t*t%p,t4=t2*t2%p,t6=t4*t2%p;return md(t6-30*t4-24*t2-1);}
static I crt(I d,I M,I c9,I cM){ /* n=c9 mod d, n=cM mod M, gcd(d,M)=1 */
  I dinv=1;{I a=d%M,b=M,x0=1,x1=0;while(b){I q=a/b,t=a-q*b;a=b;b=t;t=x0-q*x1;x0=x1;x1=t;}dinv=((x0%M)+M)%M;}
  I k=(((cM-c9)%M+M)%M)*dinv%M;return c9+d*k;}
int main(int argc,char**argv){I Y=argc>1?atoll(argv[1]):1000000;char*s=calloc(Y+1,1);
  for(I i=2;i*i<=Y;i++)if(!s[i])for(I j=i*i;j<=Y;j+=i)s[j]=1;
  I tested=0,aff=0,aff2=0,hits=0,maxv=0;Pt P0={1,1,0};
  I M2=599LL*599LL;I nstar2=(9+306*(133+421*599))%M2;I nstar1=nstar2%599;
  for(p=5;p<=Y;p+=2){if(s[p]||p==599)continue;tested++;
    I H=(I)sqrt(4.0*p);while((H+1)*(H+1)<=4*p)H++;while(H*H>4*p)H--;
    I lo=p+1-H,hi=p+1+H,N=((lo+598)/599)*599;
    for(;N<=hi;N+=599){Pt A=mul(N,P0);if(!A.inf)continue;Pt B=mul(N/599,P0);if(B.inf)continue;
      I r=N;I m=N;for(I f=2;f*f<=m;f++){if(m%f)continue;while(m%f==0)m/=f;while(r%f==0){Pt C=mul(r/f,P0);if(C.inf)r/=f;else break;}}
      if(m>1){I f=m;while(r%f==0){Pt C=mul(r/f,P0);if(C.inf)r/=f;else break;}}
      I a=0,d=r;while(d%599==0){d/=599;a++;}if(a<1)break;aff++;if(a>maxv)maxv=a;if(a>=2)aff2++;
      I M=(a==1)?599:M2;I c=(a==1)?nstar1:nstar2;if(a>2){printf("v599=%lld at p=%lld (not handled)\n",a,p);break;}
      I n=crt(d,M,9%d,c);Pt Q=mul(n%r,P0);
      if(!Q.inf&&D(md(1-Q.x))==0){hits++;printf("HIT p=%lld r=%lld n=%lld\n",p,r,n);}
      if(a>=2)printf("layer2 p=%lld r=%lld d=%lld\n",p,r,d);
      break;}}
  printf("Y=%lld primes tested=%lld affected(599|r)=%lld layer2=%lld max v599=%lld sextic hits=%lld\n",Y,tested,aff,aff2,maxv,hits);return 0;}
