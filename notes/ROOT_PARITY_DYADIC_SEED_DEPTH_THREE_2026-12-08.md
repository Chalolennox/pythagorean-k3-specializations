# Depth-three return: primitive factors and odd-order projection (2026-12-08)

AI-authored, independently reviewable; continuation of e36318b. Partial result, not a proof of depth three. Previous depth-two certificate is used as an input, not independently replayed in this run.

## Exact reduction

At good inert p, write S=3P=S_2+S_odd, with ord(S)=2^a m, m odd. For k>=a and 2^k=+-1 mod m, Q_k=+-S_odd. Thus the local return obstruction is exactly whether x(S_odd) or x(2S_odd) is a forbidden eligible sextic root (O is safe). For exact a, an odd-order forbidden target U at the first endpoint necessarily has U-(+-S) of exact order 2^a; at the second endpoint U-(+-2S) has exact order 2^(a-1) if a>=1. Conversely [2^a]U=+-[2^a]S and U odd imply U=+-S_odd by injectivity on the odd subgroup; analogous for the second endpoint. This gives an exact all-depth primitive difference criterion, not all-depth exclusion.

Let f=N/D with N=(x^2-2)^2, D=4x(x^2-2x+2). Set x(24P)=c/d (obtained by three exact doublings of 49/9). At exact a=3, the first endpoint satisfies f^3(u)=c/d, second satisfies f^2(u)=c/d. Factors inherited from the equations f^2(u)=x(12P) or f(u)=x(12P) respectively cannot contain odd-order U, because 12P has even order at exact depth three. Inherited depths <=2 use the prior certificate. If 24P=O, both odd projections are O, so no hit. The remaining equations are three degree-16 factors (first endpoint) and three degree-4 factors (second). They can be obtained without expanding the full degree-64 polynomial: write G_i as below; second endpoint uses G_i(x), first uses D(x)^4 G_i(N(x)/D(x)).

G0=56935532446099191034530241*x^4-6177576096534560434090012800*x^3+12127410063284724104041904636*x^2-12355152193069120868180025600*x+227742129784396764138120964.
G1=222868099053918479755257049*x^4-1323242826806152648492542436*x^3+6453170444865011302669058508*x^2-14194509734920457018693676872*x+19884177491119828106998378276.
G2=4971044372779957026749594569*x^4-7097254867460228509346838436*x^3+6453170444865011302669058508*x^2-2646485653612305296985084872*x+891472396215673919021028196.

Exact integer factorization of both return polynomials and resultants was executed in SymPy. Partial factorint(limit=100000) gives the following complete integer product decompositions, NOT complete prime factorizations (C_i composite by SymPy isprime false):
second G0: 2^6*7^2*2084287*90613591*C0;
second G1: 2^6*3541*1144193*29475353*C1;
second G2: 2^6*3568133*C2;
first lifted G0: 2^24*36913*C3;
first lifted G1: 2^24*8273*C4;
first lifted G2: 2^24*4520573*709337*C5.
C0=372123846281057206529862956430349946953201706008579843642410582529700495246551011810682314347643099315438540179763490516624174119141481437924898402789943
C1=134896309234089186257485612328138639357275172691097723626655678285725869708324740235874280600492905251503919627467040815156773276991015097518166969798213
C2=21496952206944865711010348468852290953592696608679169632435719870283108543262489282620027604143548228695817757182235969042912416784717314317683345152510663297942349
C3=96518115421055416540038305576493252891369918755200971412171817587160460791317303996001752654892177189301417189224137075400203263019435624660759126134926142696947253341469811136127338459567
C4=1444499084716930886076165570729994275185959320938243148220521414316580467469160586055268984007160538097686697272317694181031732322588452592400207334360873272983553307105053166787804925122049
C5=161445203553727961202634798602712886119067417120233090800335769869409860138242219635060372540335624612003366450599140329254693894603789727355181990298291346550966078230559179762317
C_i are pairwise coprime (exact gcd checks); digits 153,153,164,188,190,180. Mod 3 residues 2,2,1,2,1,2 do not exclude inert prime factors.

## All identified inert prime factors excluded

All six explicitly identified inert primes certified by exhaustive trial division to sqrt(p). Modular gcd of h with respective factor is linear in each case. Characters gamma=2(1-u)(1-(1-u)^2), x=u, Y=u(u^2-2u+2):

| endpoint | p | u | chi(gamma) | chi(u) | chi(Y) | exclusion |
|---|---:|---:|---:|---:|---:|---|
| second | 1144193 | 57287 | -1 | +1 | +1 | ineligible |
| second | 29475353 | 19090357 | +1 | -1 | +1 | not in 2J |
| second | 3568133 | 3278717 | +1 | +1 | +1 | seed depth 2, target even order |
| first | 8273 | 8200 | +1 | +1 | +1 | seed depth 0, target even order |
| first | 4520573 | 1116774 | +1 | +1 | +1 | seed depth 3, target even order |
| first | 709337 | 348465 | +1 | -1 | +1 | not in 2J |

Exact group orders obtained by Hasse-interval BSGS and stripping prime factors by scalar multiplication:
p=3568133, ord(S)=ord(U)=594932=4*13*17*673, U=(3278717,629976).
p=8273, ord(S)=131, ord(U)=1048=8*131, U=(8200,3599).
p=4520573, ord(S)=2259992=8*7*40357, ord(U)=1129996=4*7*40357, U=(1116774,57523).
At p=4520573 the genuine odd projection is (2006117,2303105) and its double is (1399201,3835550), not the target. Also [8]U=(4287518,314583) and [8]S=(4287518,4205990), negatives, illustrating the need for odd-order constraint. A return exponent is k=13452, with 2^k=1 mod 282499.

## Remaining gap

The six composite C_i have not been factored or universally excluded by modular identities. No assertion that the genuine depth-three exceptional set is empty. The exact-depth theorem reduces remaining candidates to divisors of these six integers only. The primitive difference criterion remains valid at every depth; it avoids all inherited lower-depth factors. No global infinitude or root-number sign conclusion. Main and PR83 untouched.
