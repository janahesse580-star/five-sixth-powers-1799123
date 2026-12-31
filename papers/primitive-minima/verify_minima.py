"""Reproduce the minima in minima.csv with Python 3.9+ (standard library).

Run python verify_minima.py [path/to/minima.csv]. The default is the CSV
beside this script. Dates identify records and play no role in the proof.
"""
import csv
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
import re
import sys
import time


def floor_root(n, exponent):
    """Largest b with b**exponent <= n, using only integers."""
    lo, hi = 0, n + 1
    while hi - lo > 1:
        b = (lo + hi) // 2
        if b**exponent <= n:
            lo = b
        else:
            hi = b
    return lo


def proper_sums(values):
    totals = {0}
    for v in values:
        totals |= {v + t for t in totals}
    return totals - {0, sum(values)}


def partition(bounds):
    """Minimize the two enumeration sizes with at most 650000 stored entries."""
    indices = tuple(range(len(bounds)))
    choices = []
    for size in range(1, len(indices)):
        for left in combinations(indices, size):
            count = prod(bounds[i] for i in left)
            if count <= 650_000:
                right = tuple(i for i in indices if i not in left)
                choices.append((count + prod(bounds[i] for i in right), count, left, right))
    if not choices:
        raise ValueError("No partition fits the table size limit")
    return min(choices)[2:]


def enumerate_solutions(p, q, limit):
    """All primitive, indecomposable representations with common value <= limit."""
    exponents = p + q
    m = len(p)
    bounds = tuple(floor_root(limit, e) for e in exponents)
    stored, scanned = partition(bounds)
    # For fixed slot i, the entry with index b-1 is the signed power of b.
    columns = [
        tuple((1 if i < m else -1) * b**e for b in range(1, bound + 1))
        for i, (e, bound) in enumerate(zip(exponents, bounds))
    ]
    table = {}
    for terms in product(*(columns[i] for i in stored)):
        # Keep every tuple, including all ties of partial sums.
        table.setdefault(sum(terms), []).append(terms)
    for other in product(*(columns[i] for i in scanned)):
        for terms in table.get(-sum(other), ()):
            values = [0] * len(bounds)
            for i, term in zip(stored + scanned, terms + other):
                values[i] = abs(term)
            n = sum(values[:m])
            if n > limit:
                continue
            bases = tuple(floor_root(v, e) for v, e in zip(values, exponents))
            if gcd(*bases) != 1 or proper_sums(values[:m]) & proper_sums(values[m:]):
                continue
            yield n, bases


CASE_INTERVALS = [[90, 413], [415, 1310], [1313, 1315], [1321, 1321], [1323, 1419], [1422, 1422], [1424, 1793]]


def read_cases(path):
    rows = {}
    seen_shapes = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            number = int(row["case"])
            p = tuple(map(int, row["left_exponents"].split()))
            q = tuple(map(int, row["right_exponents"].split()))
            if not p or not q or min(p + q) < 2 or len(set(p + q)) != len(p + q):
                raise ValueError(f"Case {number}: expected distinct exponents >= 2")
            parts = row["expression"].split(" = ")
            if len(parts) != 2:
                raise ValueError(f"Case {number}: invalid equality")
            bases = []
            sums = []
            for side, powers in zip(parts, (p, q)):
                words = side.split(" + ")
                if len(words) != len(powers):
                    raise ValueError(f"Case {number}: wrong term count")
                total = 0
                for word, e in zip(words, powers):
                    match = re.fullmatch(r"([1-9][0-9]*)\^([1-9][0-9]*)", word)
                    if not match or int(match[2]) != e:
                        raise ValueError(f"Case {number}: invalid term {word!r}")
                    b = int(match[1])
                    bases.append(b)
                    total += b**e
                sums.append(total)
            n = int(row["N"])
            if sums != [n, n]:
                raise ValueError(f"Case {number}: power sums disagree with N")
            if number not in rows:
                shape = tuple(sorted((tuple(sorted(p)), tuple(sorted(q)))))
                if shape in seen_shapes:
                    raise ValueError(f"Case {number}: duplicate shape")
                seen_shapes.add(shape)
                rows[number] = (p, q, n, set())
            old_p, old_q, old_n, claims = rows[number]
            if (p, q, n) != (old_p, old_q, old_n) or tuple(bases) in claims:
                raise ValueError(f"Case {number}: inconsistent claims or duplicate row")
            claims.add(tuple(bases))
    if set(rows) != {i for lo, hi in CASE_INTERVALS for i in range(lo, hi + 1)}:
        raise ValueError("The table must cover the case IDs in CASE_INTERVALS exactly")
    return rows


def main(path):
    start = time.perf_counter()
    rows = read_cases(path)
    all_powers, minima = set(), set()
    count = 0
    for i, (p, q, n, claims) in sorted(rows.items()):
        # Equality as sets excludes any smaller N and any omitted tie.
        wanted = {(n, bases) for bases in claims}
        found = set(enumerate_solutions(p, q, n))
        if found != wanted:
            raise ValueError(f"Case {i}: unexpected {found - wanted}, absent {wanted - found}")
        print(f"{i}: N={n}, representations={len(found)}", flush=True)
        count += len(found)
        minima.add(n)
        for _, bases in found:
            powers = [b**e for b, e in zip(bases, p + q)]
            all_powers.add((tuple(sorted(powers[:len(p)])), tuple(sorted(powers[len(p):]))))
    if count != 1751:
        raise ValueError("Unexpected total number of minimizing representations")
    print(f"Verified {len(rows)} cases, {count} rows, {len(all_powers)} distinct pairs "
          f"of power multisets, {len(minima)} distinct minimum values.")
    print(f"Elapsed: {time.perf_counter() - start:.3f} seconds.")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("minima.csv"))
