# Ten nonprimitive divisibility-minimal solutions in case 2389

[中文全文](mixed-2389.md) · [Main paper](README.en.md) · [Primitive solutions](../primitive-minima/README.en.md) · [Verification code](../primitive-minima/verify_2389.py)

This supplement applies coordinatewise divisibility to a mixed-exponent equation. The bases are positive integers and may repeat. Each exponent has a fixed position.

$$x^2+a^7+b^{12}+c^{24}+d^{36}=y^4.$$

**Result.** There are 20 solutions for $1\le y\le8500$. In the ten solutions below, the six bases have gcd 2. None admits a strict predecessor under coordinatewise divisibility. The remaining ten solutions are listed separately in the primitive tables.

| $x$ | $a$ | $b$ | $c$ | $d$ | $y$ | $y^4$ |
|---:|---:|---:|---:|---:|---:|---:|
| 79,620 | 32 | 6 | 2 | 2 | 578 | 111,612,119,056 |
| 179,200 | 32 | 8 | 2 | 2 | 672 | 203,928,109,056 |
| 2,960,384 | 48 | 6 | 2 | 2 | 1,752 | 9,421,854,806,016 |
| 3,332,080 | 24 | 10 | 2 | 2 | 1,868 | 12,176,079,851,776 |
| 2,451,712 | 24 | 12 | 2 | 2 | 1,968 | 15,000,314,904,576 |
| 2,998,272 | 32 | 12 | 4 | 2 | 4,160 | 299,483,791,360,000 |
| 4,157,440 | 48 | 8 | 4 | 2 | 4,160 | 299,483,791,360,000 |
| 31,997,952 | 64 | 8 | 4 | 2 | 6,016 | 1,309,879,394,369,536 |
| 27,898,128 | 124 | 14 | 4 | 2 | 6,292 | 1,567,309,824,061,696 |
| 26,876,528 | 144 | 2 | 4 | 2 | 6,916 | 2,287,809,918,075,136 |

### Proof of minimality

Replace each base by a positive divisor of that base. If at least one base decreases and the equation still holds, strict monotonicity forces the new right-hand base to be a proper divisor of $y$. This test must allow primitive predecessors as well.

Exhaustion gives the following complete set of right-hand bases in the interval.

`578, 672, 1237, 1752, 1868, 1968, 3691, 4097, 4160, 4695, 4741, 4982, 5537, 6016, 6089, 6292, 6916`.

No positive proper divisor of any $y$ in the table appears in this set. This proves divisibility-minimality for each row, even if the search interval is subsequently extended. The two rows at $y=4160$ have equal value, so neither is a strict predecessor of the other.

### Reproduction

Run `python verify_2389.py`. The program enumerates every positive tuple $a,b,c,d$ whose four powers sum to less than $8500^4$. For each $y$ it tests whether the positive remainder is a square. Square residues modulo 5040 reject impossible remainders. Each survivor is checked by integer square root and exact substitution. The count of 112,104,272 positive remainders includes those rejected by the filter. The program checks the complete list, the gcds and the divisibility relations.

### Record and related values

The independent enumeration of all positive solutions finished locally on 2027-01-01 at 19:04:01 (UTC+8). This timestamp records the computation. No priority claim is made.

The value $578^4$ also occurs in OEIS entries [A099767](https://oeis.org/A099767), [A239443](https://oeis.org/A239443), [A240932](https://oeis.org/A240932) and [A363861](https://oeis.org/A363861). The value $672^4$ occurs in [A352330](https://oeis.org/A352330). These entries share the numerical totals only. We found no matching pair of decompositions in the public sources checked.
