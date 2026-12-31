"""Verify all distinct common values up to the last listed follow-up per case.

Run python verify_followups.py [path/to/minima.csv] [path/to/followups.csv].
Both tables and verify_minima.py may be placed beside this script.
This script checks the 115 follow-up cases. Run verify_minima.py separately
to check all 1692 cases in the minima table. Requires Python 3.9+.
"""
import csv
from pathlib import Path
import re
import sys
import time

from verify_minima import enumerate_solutions, read_cases

# Number of distinct common values (including the minimum) claimed per case.
RANKS = {
    141: 2, 142: 2, 143: 3, 172: 2, 190: 2, 191: 2, 224: 2,
    225: 2, 267: 2, 268: 2, 269: 2, 270: 2, 271: 3, 272: 2,
    335: 2, 336: 3, 383: 2, 384: 2, 385: 2, 386: 2, 387: 2,
    392: 2, 400: 2, 433: 2, 435: 2, 436: 2, 437: 2, 439: 2,
    444: 3, 462: 2, 463: 3, 471: 2, 472: 2, 485: 3, 489: 2,
    497: 2, 500: 2, 505: 2, 506: 2, 518: 2, 521: 2, 527: 2,
    529: 3, 534: 2, 547: 2, 558: 2, 576: 2, 579: 2, 604: 2,
    606: 2, 613: 2, 621: 2, 649: 2, 692: 2, 699: 2, 702: 3,
    717: 2, 719: 2, 737: 2, 743: 2, 757: 2, 761: 2, 775: 2,
    789: 2, 815: 2, 831: 2, 837: 2, 853: 2, 857: 2, 864: 2,
    871: 2, 876: 2, 903: 2, 907: 2, 919: 2, 954: 2, 971: 2,
    988: 2, 996: 2, 1047: 2, 1062: 2, 1064: 2, 1076: 2, 1087: 2,
    1104: 2, 1144: 2, 1181: 2, 1193: 2, 1233: 3, 1243: 2, 1326: 2,
    1358: 2, 1363: 2, 1374: 2, 1387: 2, 1394: 3, 1417: 2, 1428: 2,
    1431: 2, 1437: 2, 1650: 2, 1651: 2, 1652: 2, 1653: 2, 1655: 2,
    1656: 2, 1659: 2, 1660: 2, 1661: 2, 1662: 2, 1663: 2, 1674: 2,
    1675: 2, 1678: 2, 1679: 2,
}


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
    if row_count != 129:
        raise ValueError("Unexpected follow-up row count")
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
