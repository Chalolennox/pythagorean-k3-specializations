/* Claude (a language model), 2026-12-05; no human review.
   For primes lo<=p<=hi (p>=5) prints  p  a_p  chiV  nroots  where
     a_p   = p+1-#J(F_p), J: y^2=x^3-2x^2+2x
     nroots= number of roots t of D(t)=t^6-30t^4-24t^2-1 in F_p
     chiV  = sum over those roots of the Legendre symbol ((1-t)(1+t^2)/p)  = character of V=Ind_K^Q(chi_delta) at Frob_p.
   Build: gcc -O2 -o twisted_nagao pr92_twisted_nagao.c ; run ./twisted_nagao lo hi > out */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long I;
int main(int argc,char**argv){I lo=atoll(argv[1]),hi=atoll(argv[2]);
  char*c=calloc(hi+1,1);for(I i=2;i*i<=hi;i++)if(!c[i])for(I j=i*i;j<=hi;j+=i)c[j]=1;
  char*sq=malloc(hi+1);
  for(I p=(lo<5?5:lo);p<=hi;p++){if(c[p]||p<5)continue;
    memset(sq,0,p);for(I x=1;x<=(p-1)/2;x++)sq[x*x%p]=1;
    #define LEG(a) (((a)%p)==0?0:(sq[(a)%p]?1:-1))
    I s=0;int nr=0;I chi=0;
    for(I x=0;x<p;x++){I f=x*((x*x-2*x+2+2*p)%p)%p;s+=LEG(f);
      I t2=x*x%p,t4=t2*t2%p,t6=t4*t2%p;I D=((t6-30*t4-24*t2-1)%p+p)%p; /* 30*t4 < 2^40 fine */
      if(D==0){nr++;I d=((1-x+p)%p)*((1+t2)%p)%p;chi+=LEG(d);}}
    printf("%lld %lld %lld %d\n",p,-s,chi,nr);}
  return 0;}
