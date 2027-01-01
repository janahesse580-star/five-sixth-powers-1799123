"""Reproduce case 2389 over all positive integers with y <= 8500.

Run python verify_2389.py with a standard Python 3.9+ installation.
The row order is (x, a, b, c, d, y, gcd), with powers (2, 7, 12, 24, 36, 4).
All rows and all comparisons are recomputed. There is no file or network input.
"""
from bisect import bisect_left
from collections import defaultdict
from itertools import product
from math import gcd, isqrt

LIMIT = 8500
EXPECTED = [
    (79620, 32, 6, 2, 2, 578, 2),
    (179200, 32, 8, 2, 2, 672, 2),
    (1525634, 3, 7, 2, 1, 1237, 1),
    (2960384, 48, 6, 2, 2, 1752, 2),
    (3332080, 24, 10, 2, 2, 1868, 2),
    (2451712, 24, 12, 2, 2, 1968, 2),
    (13584199, 12, 10, 2, 2, 3691, 1),
    (16785408, 4, 4, 2, 1, 4097, 1),
    (2998272, 32, 12, 4, 2, 4160, 2),
    (4157440, 48, 8, 4, 2, 4160, 2),
    (7484945, 117, 15, 1, 1, 4695, 1),
    (14656899, 23, 12, 4, 1, 4741, 1),
    (24421808, 79, 8, 3, 2, 4982, 1),
    (30621216, 58, 1, 2, 2, 5537, 1),
    (30621216, 58, 4, 1, 2, 5537, 1),
    (30621216, 58, 8, 2, 1, 5537, 1),
    (31997952, 64, 8, 4, 2, 6016, 2),
    (9354052, 144, 11, 2, 2, 6089, 1),
    (27898128, 124, 14, 4, 2, 6292, 2),
    (26876528, 144, 2, 4, 2, 6916, 2),
]


def factors(e):
    b = 1
    while b**e < LIMIT**4:
        yield b, b**e
        b += 1


def enumerate_rows():
    # A square must be a square residue modulo 5040. This filter cannot
    # certify equality. The final test below always uses an exact square root.
    modulus = 16 * 9 * 5 * 7
    square = {z*z % modulus for z in range(modulus)}
    buckets = defaultdict(list)
    sums = []
    for block in product(*(factors(k) for k in (7, 12, 24, 36))):
        total = sum(u for _, u in block)
        if total < LIMIT**4:
            sums.append(total)
            buckets[total % modulus].append((total, *(v for v, _ in block)))
    sums.sort()
    for rows in buckets.values():
        rows.sort()
    compatible = {}
    results = []
    count = 0
    for y in range(1, LIMIT+1):
        v = y**4
        count += bisect_left(sums, v)
        rem = v % modulus
        if rem not in compatible:
            compatible[rem] = [entries for r, entries in buckets.items()
                               if (rem-r) % modulus in square]
        for entries in compatible[rem]:
            for total, a, b, c, d in entries:
                if total >= v:
                    break
                n = v-total
                x = isqrt(n)
                if x*x == n:
                    results.append((x, a, b, c, d, y, gcd(x, a, b, c, d, y)))
    if count != 112104272:
        raise ValueError(f"Unexpected number of positive remainders: {count}")
    return sorted(results, key=lambda v: (v[5], v))


def check():
    rows = enumerate_rows()
    if rows != sorted(EXPECTED, key=lambda v: (v[5], v)):
        raise ValueError("The complete solution list differs from the table")
    primitive = [r for r in rows if r[-1] == 1]
    other = [r for r in rows if r[-1] != 1]
    if len(primitive) != 10 or len(other) != 10:
        raise ValueError("Unexpected gcd classification")
    for x, a, b, c, d, y, g in rows:
        if x**2 + a**7 + b**12 + c**24 + d**36 != y**4:
            raise ValueError("Invalid equality")
        if g > 1 and (g != 2 or any(t[5] < y and y % t[5] == 0 for t in rows)):
            raise ValueError("Gcd or strict-divisor check failed")
        print(x, a, b, c, d, y, g, y**4)
    no_unit = [t for t in primitive if 1 not in t[:6]]
    distinct = [t for t in no_unit if len(set(t[:6])) == 6]
    for sample, y in zip([primitive, no_unit, distinct], (1237, 3691, 4982)):
        if min(t[5] for t in sample) != y or sum(t[5] == y for t in sample) != 1:
            raise ValueError("Unexpected minimum or tie")
    print("Verified 20 tuples. Least primitive y by convention: 1237, 3691, 4982.")
    print("Each of the 10 nonprimitive tuples is divisibility-minimal.")


if __name__ == "__main__":
    check()
