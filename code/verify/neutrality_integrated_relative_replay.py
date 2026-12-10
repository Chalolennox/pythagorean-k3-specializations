"""Evaluate degree-one prime contribution only; not the full zero integral.
Run after neutrality_integrated_relative_scan.cpp; optional CSV path argument.
"""
import csv,math,sys
rows=[tuple(map(int,r)) for r in csv.reader(open(sys.argv[1] if len(sys.argv)>1 else 'relative_integral.csv'))]
L=math.log(2);e=L/4
F=lambda z:7*z**5-14*z**6+10*z**7-2.5*z**8
def primitive(t):
    if t<=-2*L:return 0.
    if t<-L:return L*F((t+2*L)/L)
    if t<=2*L:return L/2+t+L
    if t<3*L:return 4*L-L*F((3*L-t)/L)
    return 4*L
for X in [512,1024,2048,4096,8192,16384]:
    V=X**.25/math.log(X)**.1;Y=X**(2/3)*math.log(math.log(X))
    A=B=0.;hit=set();support=0
    for p,n,N,d,l,H in rows:
        if not V<l<=Y:continue
        t=math.log(p/X);w=primitive(t+e)-primitive(t-e)
        if w<=1e-14:continue
        support+=1;c=n*math.log(p)*w;A+=c*H;B+=c/l
        if H:hit.add(p)
    print(X,round(V,3),round(Y,3),support,len(hit),round(A/(2*e*X),8),round(B/(2*e*X),8),round((A-B)/(e*X),8))
