For Q=9P, substitute S=R+4P, so Q+2R=P+2S. This rational translation removes large Q coordinates. Executed SymPy exact factorization of the following elimination polynomials, obtaining single irreducible factors of degrees 12,24,48 respectively. The x-coordinate resultant combines the plus/minus translation; its irreducibility gives transitivity on the projected target set, and on the actual 48 points for the final pullback since their x coordinates are distinct (48 roots, each arises from a target, and there are exactly 48 points). No full Galois group or quadratic subfield computation claimed. Rational irreducibility does not exclude quadratic constant-field norms. No orbit integer factorization or absolute sign conclusion. Replay:
```python
import sympy as s
x,w=s.symbols('x w')
D=lambda t:t**6-30*t**4-24*t**2-1
B=(x-1)**2*w*w-2*(x*x-x+2)*w+(x-2)**2
F=s.resultant(D(1-w),B,w)
G=s.Poly(F,x)
for num,den in [(x,1),(x*x+4*x-4,4*x),((x*x-2)**2,4*x*(x*x-2*x+2))]:
 H=sum(c*num**i[0]*den**(12-i[0]) for i,c in G.terms())
 print([(s.degree(f,x),e) for f,e in s.factor_list(H)[1]])
```
Output [(12,1)], [(24,1)], [(48,1)]. Next test factorization over specific quadratic fields and divisor norm obstruction. Main and PR83 unchanged.