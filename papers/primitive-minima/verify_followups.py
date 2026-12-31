"""Verify all distinct common values up to the last listed follow-up per case.

Run python verify_followups.py [path/to/minima.csv] [path/to/followups.csv].
Both tables and verify_minima.py may be placed beside this script.
This script checks the 21 follow-up cases. Run verify_minima.py separately
to check all 298 cases in the minima table. Requires Python 3.9+.
"""
import csv
from pathlib import Path
import re
import sys
import time

from verify_minima import enumerate_solutions, read_cases

# Number of distinct common values (including the minimum) claimed per case.
RANKS = {141: 2,
 142: 2,
 143: 3,
 172: 2,
 190: 2,
 191: 2,
 224: 2,
 225: 2,
 267: 2,
 268: 2,
 269: 2,
 270: 2,
 271: 3,
 272: 2,
 335: 2,
 336: 3,
 383: 2,
 384: 2,
 385: 2,
 386: 2,
 387: 2}


def verify(minima_path, followups_path):
    start = time.perf_counter()
    minima = read_cases(minima_path)
    by_case = {}
    for i in RANKS:
        _, _, n, bases = minima[i]
        by_case[i] = {n: set(bases)}
    row_count = 0
    with followups_path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            i, n = int(row["case"]), int(row["N"])
            if i not in RANKS:
                raise ValueError(f"Unlisted follow-up case: {i}")
            p, q, lowest, _ = minima[i]
            if n <= lowest:
                raise ValueError(f"Case {i}: expected a value above the minimum")
            if (tuple(map(int, row["left_exponents"].split())) != p or
                    tuple(map(int, row["right_exponents"].split())) != q):
                raise ValueError(f"Case {i}: exponent mismatch")
            pieces = row["expression"].split(" = ")
            if len(pieces) != 2:
                raise ValueError(f"Case {i}: invalid equality")
            bases = []
            for part, exponents in zip(pieces, (p, q)):
                words = part.split(" + ")
                if len(words) != len(exponents):
                    raise ValueError(f"Case {i}: wrong term count")
                total = 0
                for word, e in zip(words, exponents):
                    match = re.fullmatch(r"([1-9][0-9]*)\^([1-9][0-9]*)", word)
                    if not match or int(match[2]) != e:
                        raise ValueError(f"Case {i}: invalid term {word!r}")
                    b = int(match[1])
                    bases.append(b)
                    total += b**e
                if total != n:
                    raise ValueError(f"Case {i}: sum differs from N")
            claims = by_case[i].setdefault(n, set())
            if tuple(bases) in claims:
                raise ValueError(f"Case {i}: duplicate follow-up")
            claims.add(tuple(bases))
            row_count += 1
    for i, ranks in by_case.items():
        if len(ranks) != RANKS[i]:
            raise ValueError(f"Case {i}: expected {RANKS[i]} distinct N values")
        p, q, _, _ = minima[i]
        # The complete interval starts at 1, regardless of the previous rank.
        expected = {(n, t) for n, claims in ranks.items() for t in claims}
        found = set(enumerate_solutions(p, q, max(ranks)))
        if found != expected:
            raise ValueError(f"Case {i}: unexpected {found-expected}, absent {expected-found}")
        for rank, n in enumerate(sorted(ranks), 1):
            print(f"{i}: rank={rank}, N={n}, representations={len(ranks[n])}")
    print(f"Verified {row_count} follow-up rows in {len(RANKS)} cases, including all ties.")
    print(f"Elapsed: {time.perf_counter() - start:.3f} seconds.")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    verify(Path(sys.argv[1]) if len(sys.argv) > 1 else here / "minima.csv",
           Path(sys.argv[2]) if len(sys.argv) > 2 else here / "followups.csv")
