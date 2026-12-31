"""Verify Theorem 3 by an exact enumeration of coordinatewise divisors.

Run "python verify_exact144.py" with Python 3.9 or later. No packages or
input files are required. The enumeration uses only the upper solution.
The two rows stated in the theorem are checked against its output.
"""

from collections import Counter
from math import comb, gcd, prod


X = (56, 52, 42, 40, 34, 20, 10, 8, 6, 6, 6, 12, 12, 12, 18, 18, 16, 16)
Y = 144


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def sixth_sum(row):
    return sum(a ** 6 for a in row)


def enumerate_below(x, y):
    """Count all labeled divisor vectors, grouped by their sorted entries."""
    require(sixth_sum(x) == y ** 5, "The given upper row is invalid")
    # Sort positions by capacity to reduce the number of distinct prefix
    # sums. Keep the original labels, including those on equal entries.
    order = sorted(range(len(x)), key=x.__getitem__)
    options = [divisors(x[j]) for j in order]
    split = 11
    # coeff[i][s] counts assignments of the first i positions with sum s.
    coeff = [{0: 1}]
    for ds in options[:split]:
        new = Counter()
        for d in ds:
            power = d ** 6
            for s, count in coeff[-1].items():
                new[s + power] += count
        coeff.append(new)
    require(sum(coeff[-1].values()) == prod(map(len, options[:split])),
            "The prefix counts do not sum to the number of assignments")

    row = [0] * len(x)
    upper = [0]
    for i in order:
        upper.append(upper[-1] + x[i] ** 6)

    def recover(i, s):
        """Backtrack through positive prefix coefficients."""
        if i == 0:
            require(s == 0, "Nonzero residual sum")
            yield tuple(row)
            return
        for d in options[i - 1]:
            rem = s - d ** 6
            if rem in coeff[i - 1]:
                row[order[i - 1]] = d
                yield from recover(i - 1, rem)

    def search(i, s):
        # The remaining i entries have sixth-power sum in [i, upper[i]].
        if s < i or s > upper[i]:
            return
        if i == split:
            if s in coeff[i]:
                matches = list(recover(i, s))
                require(len(matches) == coeff[i][s], "Prefix count mismatch")
                yield from matches
            return
        for d in options[i - 1]:
            row[order[i - 1]] = d
            yield from search(i - 1, s - d ** 6)

    for z in divisors(y)[:-1]:
        vectors = list(search(len(x), z ** 5))
        require(len(set(vectors)) == len(vectors), "Repeated labeled vector")
        counts = Counter()
        for ds in vectors:
            require(sixth_sum(ds) == z ** 5, "Incorrect sixth-power sum")
            require(all(a % d == 0 for a, d in zip(x, ds)), "Nondivisor")
            counts[tuple(sorted(ds))] += 1
        yield z, counts


def main():
    print(f"Upper solution: y={Y}, sum={sixth_sum(X)}, gcd={gcd(*X)}")
    require(len(X) == 18 and gcd(*X) == 2, "Incorrect length or gcd")
    observed = {}
    for z, counts in enumerate_below(X, Y):
        print(f"z={z:2d}  labeled={sum(counts.values()):2d}  multisets={len(counts)}")
        for ds, count in sorted(counts.items()):
            print(f"  {ds}  gcd={gcd(*ds)}  multiplicity={count}")
            observed[z, ds] = count

    # Check the displayed matchings and the hand counts only after enumeration.
    a = (8, 4, 6, 8, 2, 4, 2, 8, 6, 6, 6, 4, 4, 4, 6, 2, 4, 4)
    b = (2, 26, 6, 20, 34, 2, 2, 2, 6, 6, 6, 6, 6, 6, 6, 6, 16, 2)
    expected = {}
    for z, ds, n in [(16, a, comb(5, 3) * comb(6, 5)), (72, b, 2 * 2)]:
        require(len(ds) == len(X) and gcd(*ds) == 2, "Incorrect length or gcd")
        require(Y % z == 0 and z < Y and sixth_sum(ds) == z ** 5, "Invalid row")
        require(all(x % d == 0 for x, d in zip(X, ds)), "Invalid matching")
        expected[z, tuple(sorted(ds))] = n
    require(observed == expected, "The complete list differs from Theorem 3")
    require(72 % 16 != 0 and 16 % 72 != 0, "The right-hand bases are comparable")
    print("PASS: exactly two strict predecessors up to permutation, both of gcd 2.")
    print("Their right-hand bases are incomparable, so both are minimal.")


if __name__ == "__main__":
    main()

