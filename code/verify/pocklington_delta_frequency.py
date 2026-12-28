from math import gcd, isqrt, prod
from sympy import isprime
# For all leaves below 2^64, SymPy's test is deterministic.
certs=[
(928615468896957507550954470402067379,[214076442641,2148477483011]),
(1893296188681814585919650357122471,[192510020772681653]),
(22719554264181775031035804285469653,[1893296188681814585919650357122471]),
(514182363436225319787643322205506400496631,[22719554264181775031035804285469653])]
proven=set()
for n,qs in certs:
 F=prod(qs)
 assert F>isqrt(n) and (n-1)%F==0
 for q in qs:
  assert q in proven or (q<2**64 and isprime(q))
  assert pow(2,n-1,n)==1 and gcd(pow(2,(n-1)//q,n)-1,n)==1
 proven.add(n)
 print('POCKLINGTON PASS',n,qs)
assert 928615468896957507550954470402067379 in proven
assert 514182363436225319787643322205506400496631 in proven
print('PASS all large 10P+T primes')
