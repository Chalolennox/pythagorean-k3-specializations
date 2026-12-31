"""Inverse blocks in the actual nP orbit. Python 3.10+, standard library.
AI-assisted with ChatGPT. Run with assertions enabled.
"""
from math import isqrt
from orbit_local import combine, xcoord

if not __debug__:
    raise RuntimeError("Enable assertions")

# (prime, period multiple, hit). Data selected from orbit_local.py,
# verify_whole_action_returns.py and verify_reciprocity_rotation.py.
A8 = [(35083, 17597, 15928),
    (44867, 22531, 17395),
    (2725691, 1361673, 512232),
    (5227, 2633, 1178),
    (2131, 1031, 388),
    (32939, 16433, 13132),
    (111227, 55661, 48622),
    (48539, 24329, 12484)]
B8 = [(128659, 64123, 57304),
    (159671, 79850, 6949),
    (1316743, 658166, 358087),
    (1835131, 917869, 543750),
    (2445463, 1221578, 728121),
    (869371, 434641, 325847),
    (3482251, 1739597, 364598),
    (2733331, 1366791, 1291488)]
EXTRA = [(1483, 761, 50),
    (4003, 2003, 222),
    (4463, 547, 18),
    (5779, 2903, 1617),
    (7907, 3967, 2096),
    (10987, 5477, 1605),
    (11003, 5501, 382),
    (13763, 6959, 240),
    (17387, 8641, 4631),
    (3539, 1787, 1447),
    (6907, 1151, 1145),
    (23747, 11783, 8746),
    (24043, 12041, 9432),
    (30259, 15131, 12578),
    (33403, 16657, 15141),
    (39779, 19963, 14325),
    (41243, 20717, 14760),
    (42859, 21577, 19664),
    (45979, 23021, 19914),
    (48787, 24203, 16304),
    (55667, 27919, 14464),
    (60139, 30241, 22957),
    (68771, 34519, 28419),
    (72883, 36479, 27086),
    (77347, 38711, 32998),
    (79411, 39503, 34661),
    (90907, 45613, 35419),
    (90931, 45659, 28142),
    (92227, 46103, 44992),
    (93811, 47087, 23774),
    (94531, 47419, 44732),
    (95987, 16001, 8987),
    (96419, 48179, 25807),
    (97259, 48649, 45557),
    (101267, 50707, 27173),
    (101323, 50741, 42635),
    (102539, 51361, 39875),
    (102811, 51341, 38216),
    (106699, 53617, 29201),
    (112331, 56237, 40145),
    (119227, 59693, 33681),
    (121931, 60961, 43934),
    (123923, 61819, 50834),
    (129187, 64403, 61097),
    (3026131, 1513727, 913356),
    (3564139, 1783537, 757431)]


def leg(z, p):
    v = pow(z, (p-1)//2, p)
    assert v in (1,p-1)
    return 1 if v == 1 else -1


def status(n,p):
    x,v = xcoord(n,p)
    u = v-x
    if (u**6-30*u**4*v*v-24*u*u*v**4-v**6) % p:
        return 0
    assert v % p
    return leg(2*u*v*(v*v-u*u),p)


def progression(rows,cols):
    a,m = 1,2
    for p,r,h in rows+cols:
        assert p % 4 == 3 and p > 3 and all(p%j for j in range(2,isqrt(p)+1))
        assert xcoord(r,p)[1] == 0
        assert status(h,p) == (1 if (p,r,h) in rows else -1)
        a,m = combine(a,m,h,r)
    a %= m
    for p,r,h in rows+cols:
        assert a % r == h and m % r == 0
        assert status(a,p) == status(h,p)
    return a,m


def check(rows,cols):
    d = len(rows)
    assert d == len(cols)
    C = [[leg(q,p) for q,_,_ in cols] for p,_,_ in rows]
    R = [[leg(p,q) for p,_,_ in rows] for q,_,_ in cols]
    for i in range(d):
        for j in range(d):
            assert R[i][j] == -C[j][i]
            assert sum(x*y for x,y in zip(C[i],C[j])) == d*(i == j)
            assert sum(C[i][k]*R[k][j] for k in range(d))%3 == int(i == j)
    return C


if __name__ == "__main__":
    assert len({p for p,r,h in A8+B8+EXTRA}) == len(A8+B8+EXTRA) == 62
    A2,B2 = A8[:2],[B8[0],B8[3]]
    a,m = progression(A2,B2)
    assert (a,m) == (34565147731770439131,46670626649771166418)
    assert all(status(a,p)==0 for p,r,h in A8+B8 if (p,r,h) not in A2+B2)
    assert check(A2,B2) == [[-1,-1],[1,-1]]
    b,l = progression(A8,B8)
    assert (b-a)%m == l%m == 0 and b>a
    print("Eight by eight, start",b,"step",l)
    for row in check(A8,B8):
        print(row)
    c,k = progression(A8+EXTRA,B8)
    assert k%l == (c-b)%l == 0
    print("At least 54 rows, 8 columns. Start",c,"step",k)
