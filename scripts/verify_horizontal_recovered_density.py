"""Run: python verify_horizontal_recovered_density.py PATH_TO_SCANNER_BINARY."""
from fractions import Fraction as Q
from math import lcm,prod
import subprocess,sys
P=[23,4241,307,7743563];rs=[10,1029,163,3872025];gs=[5,3,1,15];L=lcm(*rs)
a_lo=Q(4821562479,16310924966);a_hi=Q(477465708401,1614387789944)
b_lo=Q(830992704,8155462483);b_hi=Q(41151815891,403596947486)
expected=[
    {2:(341454562512,-2466780),3:(255592260448,-27360),4:(167949750342,128858)},
    {2:(384510447650,-5309940),3:(255592260448,-27360),4:(210142377666,73872)},
    {2:(427649452258,-8180550),3:(255592260448,-27360),4:(252417091602,48450)},
]
for mode in range(3):
    d={}
    out=subprocess.check_output([sys.argv[1],str(mode)],text=True)
    for line in out.splitlines():
        p,r,g,k,j,c,s=map(int,line.split())
        assert (r,g)==(rs[P.index(p)],gs[P.index(p)])
        d[p,k,j]=c,s
    print('MODE',mode)
    for k in [2,3,4]:
        c=sum(prod(d[p,k,j%g][0] for p,g in zip(P,gs)) for j in range(15))
        s=sum(prod(d[p,k,j%g][1] for p,g in zip(P,gs)) for j in range(15))*(-1 if k==3 else 1)
        assert (c,s)==expected[mode][k]
        lo,hi={2:(2*b_lo,2*b_hi),3:(2*(a_lo-b_hi),2*(a_hi-b_lo)),4:(2*a_lo,2*a_hi)}[k]
        f=lambda x:Q(c-s,2*L)+Q(s,L)*x
        low,high=sorted((f(lo),f(hi)))
        print('kind',k,'count',c,'signed',s,'density',Q(c,L),float(Q(c,L)),'neg bounds',float(low),float(high),'pos lower',float(Q(c,L)-high))
        if k==4 and mode==1:assert low>Q(24267989,10**8)
        if k==4 and mode==2:assert low>Q(29150023,10**8)
print('PASS')
