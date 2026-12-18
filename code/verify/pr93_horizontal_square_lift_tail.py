#!/usr/bin/env python3
"""Exact correction-support and regular square-lift audit for gap one.

Run at the repo root (requires standard Python and g++ with C++17).
Measured 22.2 s wall clock at bound 999983 with the lag scan running
concurrently (not a portable runtime guarantee):
    python code/verify/pr93_horizontal_square_lift_tail.py --bound 999983

No factorization of growing sextic values. Only finite reduction and p^j
lifts. Reuses pr93_companion_cutoff_bsgs.cpp with the eligibility filter
replaced by the even-correction-support filter beta*chi=-1.
"""
import argparse
import csv
from fractions import Fraction
from math import gcd
from pathlib import Path
import subprocess
import tempfile

def xy(n, p, depth):
    mod = p**depth
    def dbl(P):
        x,z=P
        return ((x*x-2*z*z)**2%mod, 4*x*z*(x*x-2*x*z+2*z*z)%mod)
    def add(P,Q):
        x,z=P
        y,w=Q
        return ((x*y-2*z*w)**2%mod, (x*w-y*z)**2%mod)
    P,Q=(1,0),(1,1)
    for bit in bin(n)[2:]:
        C=add(P,Q)
        if bit=="0":
            P,Q=dbl(P),C
        else:
            P,Q=C,dbl(Q)
        assert gcd(gcd(*P),p)==gcd(gcd(*Q),p)==1
    return P

def f(n,p,depth):
    mod=p**depth
    x,z=xy(n,p,depth)
    assert z%p
    t=(1-x*pow(z,-1,mod))%mod
    return (t**6-30*t**4-24*t*t-1)%mod

def euler(a,p):
    j=pow(a%p,(p-1)//2,p)
    assert j in (0,1,p-1)
    return -1 if j==p-1 else j

def scan(bound, directory, kind):
    source=Path(__file__).with_name("pr93_companion_cutoff_bsgs.cpp").read_text()
    assert source.count("if(eligible(u)){")==1 and source.count("label(u)}")==2
    if kind=="correction":
        source=source.replace("if(eligible(u)){",
            "if(D(u)==0&&chi(69%p)*chi(mod(2LL*u*mod(1-1LL*u*u)))==-1){")
        source=source.replace("label(u)}","chi(69%p)}")
    else:
        assert kind=="split"
        source=source.replace("if(eligible(u)){","if(chi(69%p)==1){")
        source=source.replace("label(u)}","eligible(u)?1:0}")
    sentinel="assert(mult(r,P).x<0);"
    assert source.count(sentinel)==1
    source=source.replace(sentinel,sentinel+
        "int rr=r;for(int l=2;1LL*l*l<=rr;l++)if(rr%l==0){"
        "assert(mult(r/l,P).x>=0);while(rr%l==0)rr/=l;}"
        "if(rr>1)assert(mult(r/rr,P).x>=0);")
    cpp=directory/"scan.cpp"
    exe=directory/"scan"
    out=directory/"correction.csv"
    cpp.write_text(source)
    subprocess.run(["g++","-O3","-std=c++17",str(cpp),"-o",str(exe)],check=True)
    with out.open("w") as handle:
        subprocess.run([str(exe),str(bound)],stdout=handle,check=True)
    with out.open() as handle:
        return [tuple(map(int,(row["p"],row["r"],row["n_mod_r"],row["component"])))
                for row in csv.DictReader(handle)]

def analyze(rows):
    by_p={}
    for p,r,h,beta in rows:
        assert p not in (2,3,5,23) and beta in (-1,1)
        by_p.setdefault(p,[]).append((r,h,beta))
    print("correction candidates",len(by_p),"prime hits",len(rows))
    regular=0
    exceptional=[]
    correction_hits=[0,0]
    # Compute exact incidence SUMS across all primes; this is a union bound,
    # not an independence calculation. Use outward decimal rounding of
    # each rational summand instead of a huge common denominator.
    scale=10**18
    cutoffs=(100,1000,10000,100000,1000000)
    sums={cutoff:[0,0,0,0] for cutoff in cutoffs}
    for p, entries in sorted(by_p.items()):
        r=entries[0][0]
        assert all(rr==r for rr,h,b in entries)
        assert len({h for _,h,_ in entries})==len(entries)<=12
        z=xy(r,p,3)[1]
        assert z%p**2==0
        is_regular=(z!=0)
        if not is_regular:
            exceptional.append(p)
        for _,h,beta in entries:
            x,z=xy(h,p,1)
            assert z
            t=(1-x*pow(z,-1,p))%p
            chi=euler(2*t*(1-t*t),p)
            assert beta==euler(69,p) and beta*chi==-1
            assert f(h,p,1)==0
            a0,a1,a2=(f(h+j*r,p,2)//p for j in range(3))
            slope=(a1-a0)%p
            assert (a2-a1)%p==slope and bool(slope)==is_regular
            if not is_regular:
                print("exceptional candidate",p,r,h,"base mod p^2/p",a0)
                continue
            regular+=1
            hh=h+r*((-a0*pow(slope,-1,p))%p)
            assert f(hh,p,2)==0 and f(hh+r,p,2)!=0
            g=gcd(10,r)
            assert gcd(10,r*p)==g
            for j,residue in enumerate((5,6)):
                compatible=(residue-h)%g==0
                assert compatible==((residue-hh)%g==0)
                if not compatible:
                    continue
                correction_hits[j]+=1
                square=Fraction(g,r*p)
                even=Fraction(g,r*(p+1))
                for cutoff in cutoffs:
                    if p>cutoff:
                        continue
                    v=sums[cutoff]
                    v[j]+= (square.numerator*scale+square.denominator-1)//square.denominator
                    v[2+j]+=(even.numerator*scale+even.denominator-1)//even.denominator
    print("regular lift rows",regular,"exceptional primes",exceptional)
    print("compatible regular rows at m,m+1",correction_hits)
    for cutoff,v in sums.items():
        print("cutoff",cutoff,"square upper incidence pair",format(sum(v[:2])/scale,".15g"),
              "even upper incidence pair",format(sum(v[2:])/scale,".15g"))
    # Positive control: the known P-Wieferich prime p=29 (r=12).
    assert xy(12,29,3)[1]==0
    assert xy(12,29,5)[1]%29**4==0 and xy(12,29,5)[1]!=0
    assert all((t**6-30*t**4-24*t*t-1)%5 for t in range(5))
    # A real even-correction hit in the chosen gap-one progression.
    assert f(65445,197,3)==154*197**2 and f(65446,197,1)==17
    print("p197 example m=65445: exact valuation two, next endpoint absent")
    print("PASS: square lifts")
    return exceptional,sums

def cells(split, correction, exceptional):
    # Exact pair-incidence bounds on two 17-primary cells, assuming the
    # checked correction-support primes are regular in the input cutoff.
    assert not exceptional
    assert all((t**6-30*t**4-24*t*t-1)%17 for t in range(17))
    assert {(r,h,c) for p,r,h,c in split if p==547}=={(51,10,1),(51,41,1)}
    assert all(p!=547 for p,r,h,c in correction)
    data={}
    choices=list(range(5,510,10))
    split17=[(p,r,h) for p,r,h,c in split if p!=547 and r%17==0]
    corr17=[(p,r,h) for p,r,h,c in correction if r%17==0]
    for z in choices:
        a=sum((Fraction(gcd(510,r),r)
               for p,r,h in split17 for j in (0,1)
               if (z+j-h)%gcd(510,r)==0),Fraction(0))
        b=sum((Fraction(gcd(510,r),r*(p+1))
               for p,r,h in corr17 for j in (0,1)
               if (z+j-h)%gcd(510,r)==0),Fraction(0))
        seed=sum((z+j)%51 in (10,41) for j in (0,1))
        data[z]=(seed,a,b)
    pairs=[(data[z][1]+data[z][2]+data[w][1]+data[w][2],z,w)
           for z in choices for w in choices
           if z%30==w%30 and data[z][0]==1 and data[w][0]==0]
    D,z,w=min(pairs)
    print("best cells",z,w,"combined interference",float(D))
    print("split duty",float(data[z][1]+data[w][1]),
          "even duty",float(data[z][2]+data[w][2]))
    print("finite positive product lower / progression",float((1-D)/51),
          " / all indices",float((1-D)/510))
    return D,z,w

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--bound",type=int,default=999983)
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="pr93_square_lift_") as tmp:
        rows=scan(args.bound,Path(tmp),"correction")
        exceptional,sums=analyze(rows)
        if args.bound==999983:
            assert len(rows)==12088 and len({r[0] for r in rows})==5159
            assert not exceptional and sum(sums[1000000][2:])<672592000000000
            split=scan(args.bound,Path(tmp),"split")
            assert len(split)==11918 and len({r[0] for r in split})==3831
            D,z,w=cells(split,rows,exceptional)
            assert (z,w)==(295,85) and D<Fraction(371794,10**7)
    print("PASS")

if __name__=="__main__":
    main()
