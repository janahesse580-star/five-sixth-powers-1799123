"""Exact verifier for sums of positive sixth powers equal to y**5.

Run with Python 3.9+ (standard library). Do not use -O. Order is ignored.
The five-term scan is restricted to gcd > 1. The 18-term scan is not.
"""
from bisect import bisect_right
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O so that all assertions are enabled.")


def power_sum(row):
    return sum(t**6 for t in row)


def five():
    # If g is the exact gcd, write x_i = g u_i. Then sum u_i^6 = y^5/g^6.
    limit = 3125
    w = [0]
    while len(w)**6 <= limit**5:
        w.append(len(w)**6)
    bound = bisect_right(w, limit**5//2**6 - 4) - 1
    pairs = {}
    for b in range(1, bound+1):
        for a in range(1, b+1):
            pairs.setdefault(w[a]+w[b], []).append((a, b))
    cases, hits = 0, []
    for y in range(1, limit+1):
        for g in range(2, bisect_right(w, y**5//5)):
            n, rem = divmod(y**5, w[g])
            if rem or any(n % m not in range(1, 6) for m in (7, 8, 9)):
                continue
            cases += 1
            # Sorted a <= b <= c <= d <= e. At each step, all remaining
            # terms lie between 1 and the current largest sixth power.
            for e in range(1, bisect_right(w, n-4)):
                r = n - w[e]
                if 4*w[e] < r:
                    continue
                for d in range(1, min(e+1, bisect_right(w, r-3))):
                    z = r - w[d]
                    if 3*w[d] < z:
                        continue
                    for c in range(1, min(d+1, bisect_right(w, z-2))):
                        if 3*w[c] < z:
                            continue
                        for a, b in pairs.get(z-w[c], ()):
                            if b <= c and gcd(a,b,c,d,e) == 1:
                                hits.append((y, tuple(g*t for t in (a,b,c,d,e))))
    return cases, hits


def representations(k, n, cap):
    if k == 0:
        if n == 0:
            yield ()
        return
    for x in range(cap, 0, -1):
        p = x**6
        if k*p < n:
            break
        if n-p >= k-1:
            for row in representations(k-1, n-p, x):
                yield row + (x,)


def divisors(x):
    return [d for d in range(1, x+1) if x % d == 0]


def reductions(row, y):
    # A strict reduction must lower y. Every permutation of the smaller
    # row is allowed by choosing one divisor independently at each index.
    assert power_sum(row) == y**5
    targets = {z**5: z for z in divisors(y) if z < y}
    top = max(targets)
    sums = {0}
    for a in row:
        sums = {s+b**6 for b in divisors(a) for s in sums if s+b**6 <= top}
    return sorted(targets[t] for t in sums.intersection(targets))


def main():
    cases, hits = five()
    assert cases == 85 and hits == [(3125, (625,)*5)]
    print("Five terms, nonprimitive, y <= 3125:", cases, "cases,", hits)

    small = (3,)*17 + (6,)
    first_even = (2,)*3 + (4,)*7 + (6,)*5 + (8,)*3
    family = (8,) + (18,)*8 + (26,)*8 + (44,)
    assert 10**6 <= 16**5 < 11**6
    all18 = [(y, row) for y in range(1, 17)
             for row in representations(18, y**5, 10)]
    assert [y for y, row in all18] == [9, 12, 16, 16, 16]
    assert [(y, row) for y, row in all18 if gcd(*row) > 1] == [
        (9, small), (16, first_even)]
    assert all18[1] == (12, (3,)*7 + (4,)*8 + (6,)*2 + (7,))
    for y, row in all18:
        assert len(row) == 18 and power_sum(row) == y**5
        print("18 terms:", y, "gcd", gcd(*row), row)
    assert len(family) == 18 and gcd(*family) == 2
    for y, row in hits + [(9, small), (16, first_even), (100, family)]:
        possible = reductions(row, y)
        print("Proper right divisors reached at y =", y, possible)
        assert possible == []

    # An orbit-minimal row which admits a nonuniform reduction.
    ratio = (1,1,2,2,4,5,5,5,5,5,7,10)
    large = tuple(648*t for t in ratio)
    assert gcd(*large) == 648 == 2**3 * 3**4
    assert power_sum(large) == 38880**5
    assert power_sum((648,)*12) == 3888**5
    assert 38880 == 10*3888 and all(t % 648 == 0 for t in large)
    print("12-term counterexample verified.")


if __name__ == "__main__":
    main()
