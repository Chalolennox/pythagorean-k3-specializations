"""Exact Hasse-window upper count; no prime enumeration up to Y.

The selected prime's archived primality and its exact point-order/
singleton-phase certificate are inherited from pr93_largest_archived_prime_phase.py.
All arithmetic in this checker is integer, except illustrative print ratios.
"""
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import json

q = 48518230118844103
p_seed = 42860533277935211047396357
s = 441695144
Y = 10**22
B = q - 2*(isqrt(q)+1) - 2  # q is nonsquare
assert B == 48518229678307019
assert Y < p_seed and Y+1+isqrt(4*Y) < q*q

# Standard exact rational chord addition at the two anchor vertices.
def add(A,B):
    if A is None:
        return B
    if B is None:
        return A
    x,y=A; z,w=B
    if x==z and y==-w:
        return None
    m=(3*x*x-4*x+2)/(2*y) if x==z else (w-y)/(z-x)
    xx=m*m+2-x-z
    return xx,m*(x-xx)-y

P=(Fraction(1),Fraction(1)); Q=None
data=json.loads((Path(__file__).resolve().parents[2]/"data/factorizations.json").read_text())["entries"]
for n in range(1,7):
    Q=add(Q,P)
    if n not in (5,6):
        continue
    row=next(e for e in data if e["orbit"]=="nP" and e["n"]==n)
    t=1-Q[0];u,v=t.numerator,t.denominator
    F=abs(u**6-30*u**4*v*v-24*u*u*v**4-v**6)
    ps=list(map(int,row["primes"]))
    assert row["status"]=="complete" and prod(ps)==F==int(row["N"])
    chi=2*u*v*(v*v-u*u)
    eligible=[p for p in ps if pow(chi%p,(p-1)//2,p)==1]
    assert eligible==({5:[12281],6:[6907,p_seed]}[n])
    print("anchor",n,"eligible",eligible)

# Finite regression check for the mod-4 group order law.
# This is not the proof of that law, which is in the note.
for p in range(5,1000):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):
        continue
    sq={a*a%p for a in range(1,p)}
    N=1+sum(1 if (f:=(x*(x*x-2*x+2))%p)==0 else
            2 if f in sq else 0 for x in range(p))
    assert (N%4==2)==(p%8==3)

# Periodic sieving of candidate integer p values; p must be prime >23,
# so none of the wheel primes may divide p.
ps=(2,3,5,7,11,13,17,19,23)
W=4*prod(ps)
phi=4*prod(p-1 for p in ps)
assert (W,phi)==(892371480,145981440)
K=(Y+1+isqrt(4*Y))//q
J2=J0=0
for k in range(2,K+1,2):
    # If #J(F_p)=k*q, Hasse is equivalent to
    # (p-(k*q+1))**2 <= 4*k*q.
    R=isqrt(4*k*q); center=k*q+1
    lo=max(31,center-R); hi=min(Y,center+R)
    length=max(0,hi-lo+1)
    blocks=(length+W-1)//W
    if k%4==2:
        J2+=blocks
    else:
        J0+=blocks

# k=2 mod4 only p=3 mod8; <=12 edge phases per prime.
# k=0 mod4 only p=1,5,7 mod8; <=24,24,12 edge phases.
# Each allowed residue mod8 has exactly phi/4 reduced classes mod W.
bad=phi*(3*J2+15*J0)
clean=q-1-bad  # also remove selected spike phase
assert (K,J2,J0)==(206108,15423539,15423752)
assert bad==40528374206791680
assert clean==7989855912052422 and clean>0
assert Fraction(clean,q)>Fraction(1646,10000)
print("q",q,"Y",Y,"Hasse k bound",K)
print("wheel",W,"phi",phi,"block counts",J2,J0)
print("bad phase upper bound",bad,"clean nonspike lower bound",clean)
print("clean conditional fraction",float(Fraction(clean,q)))
print("cutoff gain",float(Fraction(Y,B)))
print("PASS")
