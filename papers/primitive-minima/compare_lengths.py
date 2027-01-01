"""Identify rows in which both sides use as few terms as possible for N.

Run with Python 3.9+ in the directory of the two numerical tables.
    python compare_lengths.py > lengths.csv

This independent calculation uses the one-power convention of Garista and
Zanoni, Armenian J. Math. 17 (2025), no. 3, pp. 2 and 9 (DOI
10.52737/18291163-2025.17.3-1-11). It does not infer which representations
the authors previously found. The minimum here concerns the number of
terms for fixed N, a separate question from minimizing N for fixed exponents.
"""
import csv
from collections import defaultdict
from itertools import count
from pathlib import Path
import re
import sys

CEILING = 14_000_000
FOLDER = Path(__file__).resolve().parent
MAX_EXP = CEILING.bit_length() - 1
BY_VALUE = defaultdict(list)
COLUMNS = {}
for exponent in range(2, MAX_EXP + 1):
    column = []
    for base in count(2):
        term = base ** exponent
        if term > CEILING:
            break
        BY_VALUE[term].append((base, exponent))
        column.append((term, base))
    COLUMNS[exponent] = column


def nonunits(n, size, upper):
    """All representations of n by size bases > 1 with exponents < upper."""
    if size == 0:
        if n == 0:
            yield ()
        return
    if size == 1:
        for b, e in BY_VALUE.get(n, ()):
            if e < upper:
                yield ((b, e),)
        return
    # The largest exponent of 'size' distinct exponents >= 2 is >= size+1.
    # Choosing it first leaves strictly smaller exponents for the other terms.
    for e in range(size + 1, upper):
        if 2 ** e >= n:
            break
        for term, b in COLUMNS[e]:
            if term >= n:
                break
            for smaller in nonunits(n - term, size - 1, e):
                yield smaller + ((b, e),)


def normalize(terms, ones):
    used = {e for b, e in terms}
    free = (e for e in count(2) if e not in used)
    units = [(1, next(free)) for _ in range(ones)]
    return tuple(sorted(list(terms) + units, key=lambda item: item[1]))


def minimum(n, maximum):
    for k in range(1, maximum + 1):
        ways = {normalize(terms, ones)
                for ones in range(k + 1)
                for terms in nonunits(n - ones, k - ones, MAX_EXP + 1)}
        if ways:
            return k, ways
    raise ValueError(f"The original row should supply a representation for {n}")


def valued(terms):
    return tuple(sorted(b ** e for b, e in terms))


def compare():
    selected = defaultdict(list)
    batch = {}
    ranks = defaultdict(set)
    for filename in ("minima.csv", "followups.csv"):
        with (FOLDER / filename).open(encoding="utf-8-sig", newline="") as source:
            for row in csv.DictReader(source):
                n = int(row["N"])
                if n > CEILING:
                    continue
                case = int(row["case"])
                # Provenance label for this edition only. No date enters the math.
                batch[case] = int(row["stamp_utc8"] > "2027-01-01 03:49:45")
                ranks[case].add(n)
                a, b = (len(row[field].split())
                        for field in ("left_exponents", "right_exponents"))
                if a == b and a <= 4:
                    selected[n].append((case, a, row["expression"]))
    ranks = {i: {v: j for j, v in enumerate(sorted(values), 1)}
             for i, values in ranks.items()}
    for n, group in sorted(selected.items()):
        k, solutions = minimum(n, min(row[1] for row in group))
        patterns = {valued(t) for t in solutions}
        for case, length, expression in sorted(group):
            if k != length:
                continue
            for side in expression.split(" = "):
                items = [(int(b), int(e))
                         for b, e in re.findall(r"(\d+)\^(\d+)", side)]
                rest = [pair for pair in items if pair[0] != 1]
                if normalize(rest, len(items) - len(rest)) not in solutions:
                    raise ValueError(f"Case {case}: missing side at {n}")
            yield (batch[case], case, ranks[case][n], n, k, len(solutions), len(patterns), expression)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("batch11", "case", "rank", "N", "minimum_terms", "ways_one_power_rule",
                     "distinct_value_multisets", "expression"))
    writer.writerows(compare())
