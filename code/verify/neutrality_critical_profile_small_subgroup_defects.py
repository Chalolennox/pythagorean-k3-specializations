"""Exact local finite-quotient bounds; no arithmetic prime-distribution claim."""
from fractions import Fraction as F
checks=0
for l in (2,3,5,7):
 for a in range(4):
  for b in range(a,6):
   for h in range(b+1):
    w=[l**(min(j,a)+j) if j<=h else 0 for j in range(b+1)]
    W=w[h]
    for t in (F(1,2),F(2,3),F(9,10),F(99,100),F(1)):
     f=sum((w[j]-(w[j-1] if j else 0))*t**j for j in range(b+1))
     assert 0<=f<=W
     if h<b:
      assert f==(1-t)*sum(w[j]*t**j for j in range(h+1))
      assert f<=F(l,l-1)*(1-t)*W
      assert W<=l**(a+b-1)
     else:
      assert t**b*W<=f
     checks+=1
print('local defect bounds',checks,'PASS')
for k in range(1,8):
 for a in (F(k+1)-F(1,10), F(k+1),F(k+1)+F(1,10)):
  exponent=1-F(k+1)/a
  assert (exponent<0)==(a<k+1)
print('deep order exponent thresholds',21,'PASS')
