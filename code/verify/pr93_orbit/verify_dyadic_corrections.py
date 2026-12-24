"""Check the dyadic correction laws in notes/pr93_orbit/dyadic_corrections.md.

AI-assisted with ChatGPT (GPT-6). Python 3.10+, assertions enabled.
The all-precision argument is in the note. These are finite checks.
"""
from collections import Counter
from orbit64 import P, M, add64, encode, rational_add
from orbit_sample import original

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def v2(x):
    assert x
    return (x & -x).bit_length() - 1


def check():
    q = pow(5, -1, M)
    scale = 1 << 12
    phi = [0]
    for _ in range(4 * scale + 1):
        phi.append(add64(phi[-1], q))

    # Compare to rational additions, independently of the modular recurrence.
    point = None
    for n in range(1, 65):
        point = rational_add(point, P)
        assert encode(point) == phi[n]
    delta = [(a - n*q) % M for n, a in enumerate(phi)]
    assert delta[0] == delta[1] == 0
    for n, d in enumerate(delta[2:], 2):
        assert v2(d) == 3 + v2(n*(n-1)*(n+1))
        assert d % 64 == (0 if n % 2 else 8*n % 64)
        assert (phi[n] - 13*n - d) % 64 == 0
    assert delta[6] % 64 == 48
    assert delta[12] % 64 == 32
    assert (phi[1] - 13) % 128 == 64 and delta[1] == 0

    # Distinguish coordinate bits from the actual sign correction C.
    # At 2 and 6 the control is negative by the archived sample.
    assert original(2) == -1 and original(6) == 1
    assert all(delta[n] % 32 == 16 for n in (2, 6))
    for j in (4, 5, 6):
        word = ''.join(str((d >> j) & 1) for d in delta[1:17])
        print('Bit weight', 1 << j, 'at n=1..16:', word)
    for j in range(4, 15):
        period = 1 << (j-2)
        bits = [(d >> j) & 1 for d in delta]
        assert bits[period:] == bits[:-period]
        assert bits[0] != bits[period//2]
    assert Counter((d >> 4) & 3 for d in delta[:8]) == {0:5, 1:1, 2:1, 3:1}
    print('Joint counts at weights 16 and 32 for n=0..7: 5, 1, 1, 1')

    # Test both reference slopes and the exact valuation of differences.
    for slope in (q, 13):
        for step, start, power in ((2, 0, 4), (4, 1, 6), (4, -1, 6)):
            values = []
            for m in range(scale):
                n = step*m + start
                a = phi[n] if n >= 0 else -phi[-n]
                d = (a - slope*n) % M
                assert d % (1 << power) == 0
                values.append(d >> power)
            for k in range(1, 13):
                modulus = 1 << k
                assert len({x % modulus for x in values[:modulus]}) == modulus
                h = modulus // 2
                for i in range(scale-h):
                    assert (values[i+h] - values[i]) % modulus == h
    print('All three normalized classes permute residues through 12 bits for both slopes.')
    parity = [v2(m) % 2 for m in range(1, 33)]
    assert parity == [bit for x in parity[:16] for bit in (0, 1-x)]
    print('First-active-bit offset parity:', ''.join(map(str, parity)))
    print('PASS')


if __name__ == '__main__':
    check()
