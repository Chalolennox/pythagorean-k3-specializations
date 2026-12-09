# Replay the mod-16 obstruction to cubic square-class laws.
# Python 3; no external dependencies.
from itertools import product

def q(r):
    a,B,c,x,Y,z=r
    return (29*B*B+2*B*a+106*B*c+53*Y*Y+2*Y*z+54*c*c+x*x-z*z,
            53*B*Y+29*B*x+B*z+54*Y*c+a*x+53*c*x)

def coeff(r):
    a,B,c,x,Y,z=r
    return (144*B*B-12*B*a+12*B*c-9216*Y*Y+636*Y*x-360*Y*z+6*a*a+636*a*c+7458*c*c-6*x*x+12*x*z+180*z*z,
            12*B*Y+288*B*x-12*B*z+636*Y*a+14916*Y*c-12*a*x+12*a*z+12*c*x+636*c*z,
            6*B*B-174*Y*Y+12*Y*x+348*Y*z-6*a*a+12*a*c+318*c*c-12*x*z+150*z*z,
            12*B*x+12*Y*a+636*Y*c-12*a*z+12*c*z)

def count(u,v):
    old=[(0,)*6]
    counts=[]
    for m in (2,4,8,16):
        squares={w*w % m for w in range(m)}
        new=[]
        for r in old:
            for bits in product((0,1), repeat=6):
                if m==2 and not any(bits): continue
                s=tuple(x+b*(m//2) for x,b in zip(r,bits))
                if any(x%m for x in q(s)): continue
                A,B,C,D=coeff(s)
                if (A*u**3+B*u*u*v+C*u*v*v+D*v**3)%m not in squares: continue
                new.append(s)
        counts.append(len(new))
        old=new
    return counts

if __name__ == '__main__':
    for v in (0,4):
        for u in (3,7,11,15):
            counts=count(u,v)
            print(u,v,counts)
            assert counts==[15,64,1024,0]
    # A genuine quartic that is a Q2 square at every t with v2(t)<=-2.
    r=(-11,2,-4,-9,0,-13)
    q1,q2=q(r)
    L=(12*q2,)+coeff(r)
    assert q1==0 and L==(17508,180120,29160,28860,-1308)
    # L4=4*4377, unit 1 mod8. Lower terms relative to L4*t^4
    # have 2-adic valuation at least 3 for v2(t)<=-2.
    print('Quartic local control:',L)
