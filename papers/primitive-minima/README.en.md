# Least Common Values for 20,763 Pairs of Mixed Power Sums

[English PDF](primitive-minima-en.pdf) · [中文全文](README.md) · [中文 PDF](primitive-minima.pdf) · 1 January 2027

**Abstract.** We determine the least common value of each of 20,763 pairs of mixed power sums over positive integers, subject to primitivity and indecomposability. There is a unique minimizer in 19,003 cases and a tie in 1,760. The two data tables contain all 23,300 minimizers and 52,102 further representations in 12,563 cases. The accompanying programs independently check the minima and ranks.

## 1. The problem

For two lists of exponents $p_1,\ldots,p_s$ and $q_1,\ldots,q_t$, consider

$$\sum_{i=1}^s a_i^{p_i}=\sum_{j=1}^t b_j^{q_j}=N.$$

The bases are positive integers. We allow 1 and repeated bases. A representation is **primitive** if the greatest common divisor of all its bases is 1. It is **indecomposable** if no nonempty proper subsum on one side equals such a subsum on the other. We test these conditions separately. We record each base with its exponent and identify permutations of terms with the same exponent on the same side. In each case studied here, all exponents are distinct.

For each fixed pair of exponent lists, we minimize $N$ over all admissible representations. When the right side has a single term, this also minimizes its base. We do not address the separate problem of minimizing the largest base on either side.

## 2. Minima and representation counts

We retain the dataset numbering for 20,763 selected cases with IDs from 90 to 25674. The right side is a single power in 5,799 cases. The other 14,964 have sums on both sides. The 13,418 distinct minima range from 515 (case 16010) to 7,450,580,596,923,828,125 (cases 2447, 6821, 13964 and others).

Several cases can share the same $N$. Cases 93, 94 and 114 all have minimum $5^{14}=6\,103\,515\,625$, with different bases and exponents on the left. Cases 90 and 117 both have minimum $4^{18}$.

A computational screen favored cases with solutions within a feasible search range. The success rate in this sample therefore cannot estimate the probability that an arbitrary equation of this kind has a solution.

## 3. Why case 107 has two minimizers

$$2304^3+62^6+2^7+3^{10}+7^{11}=148^5,$$

$$3844^3+48^6+2^7+3^{10}+7^{11}=148^5.$$

Since $2304=48^2$ and $3844=62^2$, the first two terms in each equation sum to $48^6+62^6$. The bases assigned to the exponents differ, so we count two solutions. If we instead record only the multiset of evaluated powers on each side, these two rows coincide. Cases 167 and 221 also coincide because $4^{12}=2^{24}$. The 23,300 minimal representations give 21,671 distinct pairs of multisets when swapping the two sides is also ignored.

## 4. A finite proof of global minimality

**Proposition.** Suppose a verified admissible representation has common value $M$. To prove minimality and find all ties, it suffices to enumerate the following range for each base $x$ with exponent $e$.

$$1\le x\le \left\lfloor M^{1/e}\right\rfloor.$$

**Proof.** All terms are positive, so each term in a representation with common value at most $M$ is itself at most $M$. The stated ranges thus contain every solution that improves on or ties the candidate. Binary search gives the exact integer roots.

Assign positive signs to the terms on the left and negative signs to those on the right. Split the positions into two groups. For the first group, store every tuple of bases under its signed sum. For each tuple in the second group, retrieve all entries with the opposite sum. Every solution gives a matching pair under this partition. Retaining all entries for each sum preserves ties.

For each match, recover the bases and check the bound on the common value, the greatest common divisor and the proper subsums. On each side, remove zero and the total from the set of subset sums. By positivity, the two remaining sets are disjoint exactly when the representation is indecomposable. Equality of the resulting solution set with the tabulated set proves the claim. $\square$

**Verification.** Run `python verify_minima.py` in the data directory with Python 3.9 or later. The script uses only the standard library and `minima.csv`. It regenerates all combinations from the candidate bound for each case, independently of the original search software and coverage logs. Timestamps serve only to document the records.

## 4.1. Large values and selection of records

For each case let $M$ be the last distinct value in the two tables. We check $1\le N\le M$ even if the search resumed partway through. Ties share a rank. Comparing complete tuples of bases rules out missing values and missing ties at every reported rank.

### Two ways to limit memory

**One square.** Fix all other bases and write $b^2=D$. A positive base exists exactly when $D>0$ and $\lfloor\sqrt D\rfloor^2=D$. It is then unique. Modular filters reject only nonsquare residues. An integer square root settles the equality. Positivity permits pruning a partial sum on either side once it exceeds $M$.

**Disjoint intervals.** Use opposite sign conventions for the two blocks so that matching sums have the same key. Split an oversized interval at its integer midpoint, keeping all tuples for every key. The two disjoint intervals cover the parent. The number of tuples visited in each block must equal the product of its base counts.

### Reproduction

Keep both CSVs, both Python scripts and the [C++17 source](verify_fast.cpp) together. These commands check both tables in one run. On Windows use `verify_fast.exe` for the output and executable path. Unsupported bounds cause an error. The Python-only method in Section 5 can take much longer.

`g++ -O3 -std=c++17 verify_fast.cpp -o verify_fast`

`python verify_followups.py --native ./verify_fast`

### Selection for batch 11

We used completed jobs as of 2027-01-01 13:11:18 (UTC+8). To compare with public tables and previous batches we sorted the evaluated terms on each side, allowing side reversal and preserving multiplicity. We dropped the first matching rank and all subsequent ranks in that case, retaining an unbroken list starting at the minimum. Public records and search indexes are incomplete.

## 4.2. How batch 11 was checked

The search yielded 64,394 admissible tuples in 15,367 additional cases. Independent enumeration reproduced every tuple through the last value tested for each case. We then screened the records for earlier occurrences.

| Stage | Cases | Representations |
|---|---:|---:|
| Independently checked | 15,367 | 64,394 |
| Retained through the last uninterrupted rank | 13,467 | 50,022 |
| Of which, at the minimum | 13,467 | 15,145 |

**Comparison across tables.** We compared both sides with [Sum of unlike powers](https://sum-of-unlike-powers.jimdosite.com/). Nine rows in eight cases had both sides listed there. We also checked the evaluated terms against [Equal Sums of Powers](https://powersums.jorisperrenet.com/), consulted [OEIS](https://oeis.org/) for related sequences, and searched indexed pages for expressions and combinations of values.

**One side in common.** In case 16010 the value is $515$. The first table above already lists $12^2+3^5+2^7$. We credit this representation to that table. The other side uses four terms, $2^9+1^{13}+1^{17}+1^{24}$. Our computation concerns the minimum with the two specified exponent lists. A common value or one representation alone does not identify the pair.

**What the totals count.** The selection rule in Section 4.1 also removes subsequent ranks after a match. Of the 14,372 omitted rows, many are later ranks or matches to earlier work in this project. The 50,022 retained tuples give 46,499 distinct unordered pairs of multisets of evaluated powers.

The tables report reproducible numerical results. A publication may contain an equivalent expression in a form that the searches missed. No claim of priority is made.

## 4.3. Two different minima

[Garista and Zanoni (2025), p. 9](https://armjmath.sci.am/index.php/ajm/article/download/1347/261#page=9) fix an integer $N$ and minimize the number of summands with distinct exponents. We fix both exponent lists and minimize $N$ subject to the restrictions of Section 1. A result on the first question need not settle the second.

The authors report tests with up to four terms for all positive integers through 14,000,000. Their [public tables](https://sum-of-unlike-powers.jimdosite.com/) list representations through 40,000. The paper does not specify whether they recorded all shortest representations throughout the larger range.

| Selection within batch 11 | Rows | Distinct values |
|---|---:|---:|
| Common value at most 14,000,000 | 3,516 | 2,566 |
| Both sides have minimum length | 434 | 358 |

**An example.** Case 14092 has minimum $40,961$. Both sides below have three terms.

$$39^2+14^4+2^{10}=2^{13}+2^{15}+1^{26}=40,961.$$

There are 22 shortest representations under the authors' convention. For instance $192^2+1^3+2^{12}$ gives the same number. Among the 358 values, only $88,211$ has exactly two shortest representations. It is the second value in case 21841.

**Reproduction.** For each term count from one to four, enumerate the bases greater than one in order of increasing exponents. Assign each base equal to one the lowest available exponent. Stop at the first length with a representation, keeping all ties. The [comparison table](lengths.csv) flags 675 rows in this edition, of which 434 have `batch11` equal to 1. It includes counts by exponent and by multiset of values. Use the [script](compare_lengths.py) beside the two data files to regenerate the table. These counts are our own computations.

`python compare_lengths.py`

## 4.4. Batch 12 and related records

The cutoff was 2027-01-01 18:52:21 (UTC+8). The completed extensions yielded 456 representations in 284 cases. Independent enumeration from 1 reproduced the tuples and ranks. At the minimum of nine cases, both sides already occurred in our earlier data after evaluating the powers. We omitted those cases in full.

| Included rows | Cases | Representations |
|---|---:|---:|
| Minimum, including ties | 275 | 338 |
| Successive values, including ties | 66 | 109 |

The [batch extract](batch-12.csv) is a subset of the two main tables. Its 447 rows give 313 values and 432 unordered pairs of multisets of evaluated powers. The least value, 103,833,529,551, exceeds the range of the experiment in Section 4.3.

### Reading the comparisons

**One side in common.** Case 5443 has $5^{24}=125^8$ on the right. An [eighth-power identity in Perrenet’s collection](https://powersums.jorisperrenet.com/research/seventh-and-eighth-powers/) reaches this value with eleven eighth powers. The seven terms on our left side give a different multiset.

**Only the total in common.** [OEIS A003392](https://oeis.org/A003392) concerns sums of three positive ninth powers. We have $27^9+27^9+27^9=9^{14}$. Cases 7267 and 8422 use $9^{14}$ on the right. Neither side of either case has those three summands.

The [cross-reference](related-values.csv) gives 78 references for 63 values in 129 cases. We computed the integer witnesses. The label `one_side` means that the witness matches the evaluated terms on one side. For `value_only` only the total matches. A source may list just the value. The identifiers refer to OEIS sequences or downloadable database records. We checked [OEIS](https://oeis.org/), two editions of the [power-sum database](https://powersums.jorisperrenet.com/) and indexed expressions and combinations of bases. We found no earlier public occurrence of a retained pair in these checks. They cannot establish priority.

## 4.5  Case 2389. How the minimum depends on the allowed bases

Consider the equation

$$x^2+a^7+b^{12}+c^{24}+d^{36}=y^4.$$

All bases are positive. The right side has just one term, so no proper subsum can cancel. Primitivity means that the six bases have gcd one. Since $y^4$ is strictly increasing, it is enough to minimize $y$.

**Three minima.** Each row minimizes the common value under the indicated restrictions. The minimizer is unique in each row.

| Allowed bases | Least $y$ | Common value |
|---|---:|---:|
| Positive | 1,237 | 2,341,417,168,561 |
| All greater than one | 3,691 | 185,599,234,557,361 |
| All greater than one and pairwise distinct | 4,982 | 616,048,483,464,976 |

$$1525634^2+3^7+7^{12}+2^{24}+1^{36}=1237^4.$$

In the second row, the minimizing tuple has $c=d=2$. The third has six distinct bases. Their witnesses are

$13584199^2+12^7+10^{12}+2^{24}+2^{36}=3691^4,$

$24421808^2+79^7+8^{12}+3^{24}+2^{36}=4982^4.$

**Exhaustion.** For each $1\le y\le8500$, enumerate the four powers other than the square whose sum is less than $y^4$. There are 112,104,272 positive remainders across the interval. Discard nonsquare residues modulo 5040 and test every remaining difference by integer square root. The [standalone verifier](verify_2389.py) reproduces all 20 solutions. The first two have $y=578$ and $y=672$ and gcd 2. Table B gives the ten primitive solutions in order. The ten nonprimitive solutions are treated separately.

**Related value.** [OEIS A256763](https://oeis.org/A256763) also contains $3691^4$ in an array count. We found no earlier record of the same decomposition in the sources checked. This independent enumeration is separate from batch 12.

## 4.6  Case 9185. One above the search limit

For $x^2+a^4+b^{20}+c^{21}=p^{10}+q^{14}$, the least common value is $8^{14}+1$. Only one positive tuple attains it. The computation was recorded on 1 January 2027 (UTC+8).

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 9185 / 1 | `2097151^2 + 32^4 + 2^20 + 2^21 = 1^10 + 8^14` | 4,398,046,511,105 | 19:27:58 |

**Verification of the equality.** Put $u=2^{21}$. The terms after the square are $u/2,u/2,u$. The right side is $1+u^2$. The equation follows from

$$(u-1)^2+u/2+u/2+u=1+u^2.$$

The tuple is primitive because $p=1$. A proper equality would require a nonempty left subsum of 1, possibly after taking complements. Every left term is greater than 1.

**Proof of minimality.** With both sides containing sums, the search coordinate here is $B=\lceil N^{1/14}\rceil$. The completed interval $B\le8$ ends at $N=8^{14}$. The displayed solution belongs to the next interval, even though $q=8$.

The [independent check](verify_9185.py) takes all positive $p,q$ with $N=p^{10}+q^{14}\le8^{14}+1$ and all positive $a,b,c$ with $a^4+b^{20}+c^{21}<N$. Exactly one of the 682,597 positive remainders is a square. This proves the minimum and uniqueness for this exponent list, even before the gcd and subsum tests.

**Earlier occurrences.** [OEIS A062395](https://oeis.org/A062395) and [A228081](https://oeis.org/A228081) give the same value as $8^{14}+1$ and $64^7+1$. Cases 6242, 8523, 13471 and 25232 in our tables also have the right-hand terms $1,2^{42}$. Their left-hand multisets differ. We found no earlier matching pair in the sources checked. The identity itself is elementary.

## 4.7  Batch 13. How a shared value differs from a shared identity

The 34 cases in this batch give 38 minimizers. Cases 15024 and 15434 each have two minimizers, and case 15732 has three. Eight cases also give a second value and three of those give a third. We checked the 49 representations by enumerating all admissible solutions from the first positive value through the last value reported for each case. Table B gives the entire batch.

**The comparison.** We evaluated each power, kept multiplicities, sorted each side and allowed the sides to be interchanged. This test identified one additional case that repeated an earlier pair even though some exponents differed. We omitted that case. In the 34 retained cases the 49 pairs are distinct and give 44 different common values.

**Case 14550.** The [Perrenet catalogue](https://powersums.jorisperrenet.com/) records a signed sum attributed to Eugene Go. Moving terms across the equality gives

$$256^5=253^5+138^5+101^5+75^5+739.$$

Our right side, $32^8$, is also $256^5$. The five terms on the other side differ. Four more entries in that catalogue share one side with a row in this batch.

**Case 14961.** Entry 4716 in [OEIS A003392](https://oeis.org/A003392/b003392.txt) gives the value $9^{14}$ as a sum of three positive ninth powers. Indeed $9^{14}=3\cdot27^9$. Our left side has six terms. The two representations share the total.

The source table gives 20 comparisons for 15 values in 16 cases. We also checked the [unlike-powers tables](https://sum-of-unlike-powers.jimdosite.com/), indexed web pages and GitHub. We found no earlier complete match in the material searched. This does not establish priority. Timestamps refer to the local computation on 1 January 2027 (UTC+8).

[All 49 rows and ranks](batch-13.csv) · [Related values and sources](related-values-13.csv)

## Table A. Minimal representations, cases 90–109

Each equation specifies the exponents and a minimal representation. The suffixes a and b indicate a tie. Times for cases 90–387 are local records for 1 January 2027, Beijing time (UTC+8).

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 90 | `344^4 + 29^5 + 33^7 + 5^8 + 9^10 + 8^11 + 2^12 = 4^18` | 68,719,476,736 | 00:02:13 |
| 91 | `797^3 + 11^6 + 16^7 + 6^9 + 5^12 + 2^13 + 3^16 = 4^15` | 1,073,741,824 | 00:02:13 |
| 92 | `140^4 + 235^5 + 59^6 + 22^7 + 6^10 + 4^15 + 3^16 = 5^17` | 762,939,453,125 | 00:02:13 |
| 93 | `1050^3 + 264^4 + 13^6 + 7^9 + 3^16 + 2^17 = 5^14` | 6,103,515,625 | 00:02:14 |
| 94 | `1493^3 + 107^4 + 15^7 + 7^10 + 6^12 + 3^15 = 5^14` | 6,103,515,625 | 00:02:14 |
| 95 | `1036^3 + 335^4 + 42^5 + 4^11 + 2^14 = 7^12` | 13,841,287,201 | 00:02:14 |
| 96 | `4091^3 + 28^5 + 30^7 + 12^8 + 3^11 + 5^14 = 7^13` | 96,889,010,407 | 00:02:15 |
| 97 | `70661^2 + 2096^3 + 2^15 + 4^17 = 9^11` | 31,381,059,609 | 00:02:15 |
| 98 | `23531^2 + 71^5 + 3^7 + 2^13 = 11^9` | 2,357,947,691 | 00:02:16 |
| 99 | `7155^3 + 485^4 + 3^7 + 9^11 + 2^12 + 4^17 = 6^15` | 470,184,984,576 | 00:02:17 |
| 100 | `1784^3 + 116^4 + 6^6 + 8^10 + 3^16 = 17^8` | 6,975,757,441 | 00:02:18 |
| 101 | `27152^2 + 15^6 + 2^7 + 4^13 = 13^8` | 815,730,721 | 00:02:19 |
| 102 | `1971^3 + 79^4 + 7^8 + 3^13 + 4^17 = 120^5` | 24,883,200,000 | 00:02:20 |
| 103 | `56^4 + 4^7 + 20^8 + 7^9 + 5^12 + 2^15 + 3^16 = 121^5` | 25,937,424,601 | 00:02:22 |
| 104 | `44296^2 + 18^8 + 12^9 + 7^10 = 113^5` | 18,424,351,793 | 00:02:23 |
| 105 | `1469^3 + 155^4 + 29^6 + 5^12 + 2^18 = 24^7` | 4,586,471,424 | 00:02:25 |
| 106 | `814^3 + 26^5 + 6^7 + 4^9 + 3^16 = 29^6` | 594,823,321 | 00:02:26 |
| 107a | `2304^3 + 62^6 + 2^7 + 3^10 + 7^11 = 148^5` | 71,008,211,968 | 00:02:30 |
| 107b | `3844^3 + 48^6 + 2^7 + 3^10 + 7^11 = 148^5` | 71,008,211,968 | 00:02:30 |
| 108 | `24^4 + 11^7 + 4^11 + 2^17 = 31^3 + 5^10 + 3^15` | 24,144,323 | 00:02:31 |
| 109 | `263^4 + 14^8 + 2^17 = 1148^3 + 86^5 + 3^16` | 6,260,270,689 | 00:02:31 |

## Table A. Minimal representations, cases 110–130

Case 114 shares its minimum with cases 93 and 94 in the preceding table. The three left sides have different multisets of evaluated powers.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 110 | `2522^3 + 259^4 + 9^7 + 5^12 + 2^18 = 14^9 + 3^17` | 20,790,186,947 | 00:02:32 |
| 111 | `512^3 + 152^4 + 3^17 = 60^5 + 11^7 + 2^16` | 797,152,707 | 00:02:32 |
| 112 | `3321^3 + 51^5 + 14^9 + 2^10 + 3^18 = 62^6 + 5^13` | 58,020,938,709 | 00:02:32 |
| 113 | `17^8 + 6^10 + 3^13 + 5^15 = 315^3 + 129^5 + 21^7` | 37,555,396,065 | 00:02:34 |
| 114 | `1547^3 + 48^4 + 29^6 + 21^7 + 2^10 = 5^14` | 6,103,515,625 | 00:26:40 |
| 115 | `1395^2 + 7^5 + 11^6 + 4^10 = 3^14` | 4,782,969 | 00:26:40 |
| 116 | `462^3 + 42^4 + 33^5 + 7^11 + 6^12 = 4^16` | 4,294,967,296 | 00:26:41 |
| 117 | `3816^3 + 26^4 + 39^5 + 3^10 + 6^13 = 4^18` | 68,719,476,736 | 00:26:41 |
| 118 | `83697^2 + 1757^3 + 5^12 + 3^18 = 6^13` | 13,060,694,016 | 00:26:42 |
| 119 | `31^3 + 94^4 + 13^8 + 5^13 + 3^19 = 80^5` | 3,276,800,000 | 00:26:42 |
| 120 | `746^3 + 582^4 + 7^7 + 2^15 + 3^20 = 164^5` | 118,636,749,824 | 00:26:44 |
| 121 | `839^3 + 538^4 + 6^12 + 4^13 + 3^14 = 154^5` | 86,617,093,024 | 00:26:46 |
| 122 | `473^3 + 20^6 + 23^7 + 6^11 + 3^13 = 83^5` | 3,939,040,643 | 00:26:46 |
| 123 | `246^4 + 15^7 + 6^10 + 7^11 = 1131^3 + 4^16 + 3^17` | 5,870,838,550 | 00:26:47 |
| 124 | `35496^2 + 20^5 + 2^20 = 10^8 + 5^9 + 3^19` | 1,264,214,592 | 00:26:48 |
| 125 | `1281^2 + 7^5 + 5^10 = 15^6 + 2^15` | 11,423,393 | 00:26:48 |
| 126 | `252^3 + 10^7 + 5^12 = 13^4 + 6^8 + 4^14` | 270,143,633 | 00:26:48 |
| 127 | `69^4 + 10^9 + 6^10 = 209^3 + 8^6 + 4^15` | 1,083,133,297 | 00:26:49 |
| 128 | `684^3 + 31^5 + 29^6 + 12^9 + 3^12 = 5^14 + 2^18` | 6,103,777,769 | 00:26:49 |
| 129 | `305^4 + 16^5 + 7^6 + 14^9 + 9^11 + 5^13 = 12^10 + 2^18` | 61,917,626,368 | 00:26:49 |
| 130 | `780^4 + 11^11 + 4^13 + 3^20 = 811798^2 + 2^17` | 659,016,123,876 | 00:26:50 |

## Table A. Minimal representations, cases 131–151

Cases 141–143 also admit larger common values. Table B lists their representations in increasing order of value within each case.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 131 | `24326^2 + 16^6 + 2^9 = 6^11 + 5^12 + 3^13` | 608,532,004 | 00:26:50 |
| 132 | `80^5 + 14^7 + 7^9 + 3^11 + 2^15 = 1301^3 + 5^13` | 3,422,777,026 | 00:26:50 |
| 133 | `2191^3 + 48^5 + 37^6 + 2^11 + 3^14 = 7^10 + 6^13` | 13,343,169,265 | 00:26:51 |
| 134 | `88^5 + 16^9 + 6^12 + 4^14 = 2216^3 + 35^7 + 5^13` | 76,442,013,696 | 00:26:51 |
| 135 | `1370^3 + 18^6 + 4^9 = 140^4 + 7^11 + 5^12` | 2,605,627,368 | 00:26:52 |
| 136 | `2460^3 + 193^4 + 13^7 + 3^17 = 10^10 + 6^11 + 5^14` | 16,466,312,681 | 00:26:53 |
| 137 | `181^4 + 4^6 + 5^8 + 2^20 = 11^5 + 7^7 + 8^10` | 1,074,726,418 | 00:26:53 |
| 138 | `23991^2 + 38^6 + 6^7 = 10^8 + 9^10` | 3,586,784,401 | 00:26:54 |
| 139 | `540^4 + 136^5 + 24^6 + 30^7 + 3^16 + 2^20 = 25^8 + 4^15` | 153,661,632,449 | 00:26:54 |
| 140 | `373715^2 + 2^9 + 4^14 = 168^5 + 25^7` | 139,931,337,193 | 00:26:56 |
| 141 | `2150^3 + 95^5 + 13^10 + 4^11 = 628^4 + 2^17` | 155,538,870,528 | 00:26:57 |
| 142 | `42^4 + 5^7 + 4^13 + 3^17 = 584^3 + 8^6` | 199,438,848 | 00:26:59 |
| 143 | `21^5 + 16^6 + 19^7 + 7^10 + 2^16 = 186^4 + 5^8` | 1,197,273,841 | 00:27:03 |
| 144 | `448^3 + 8^6 + 24^7 + 3^12 + 2^18 = 10^8 + 7^10 + 4^16` | 4,677,442,545 | 00:27:04 |
| 145 | `7^6 + 12^8 + 10^9 + 5^12 + 2^20 = 201^4 + 4^5 + 3^16` | 1,675,288,546 | 00:27:04 |
| 146 | `104^4 + 42^5 + 5^10 + 2^20 = 7^7 + 11^8 + 4^9 + 3^16` | 258,491,289 | 00:27:05 |
| 147 | `335^4 + 78^5 + 71^6 + 8^8 + 6^11 + 2^19 = 13^10 + 5^14` | 143,962,007,474 | 00:27:05 |
| 148 | `130476^2 + 6^6 + 14^7 + 5^11 + 3^13 = 4^17` | 17,179,869,184 | 00:38:36 |
| 149 | `141605^2 + 31^4 + 4^11 + 2^17 + 3^21 = 5^15` | 30,517,578,125 | 00:38:37 |
| 150 | `2831^2 + 73^6 + 15^7 + 8^10 + 2^20 = 5^16` | 152,587,890,625 | 00:38:37 |
| 151 | `127028^2 + 1718^3 + 10^11 + 3^22 = 5^16` | 152,587,890,625 | 00:38:37 |

## Table A. Minimal representations, cases 152–171

For a single term on the right, the least common value also gives the least possible right-hand base. When both sides have several terms, we compare only their common sum.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 152 | `653585^2 + 331^4 + 19^9 + 4^15 + 2^20 = 5^17` | 762,939,453,125 | 00:38:38 |
| 153 | `83025^2 + 97^4 + 5^13 + 2^17 + 3^18 = 8^11` | 8,589,934,592 | 00:38:38 |
| 154 | `14172^2 + 1933^3 + 3^19 + 2^22 = 8^11` | 8,589,934,592 | 00:38:39 |
| 155 | `1686^3 + 330^4 + 32^7 + 14^8 + 4^18 + 3^22 = 5^16` | 152,587,890,625 | 00:38:39 |
| 156 | `218486^2 + 31^6 + 17^7 + 6^14 + 3^21 = 13^10` | 137,858,491,849 | 00:38:40 |
| 157 | `1578^3 + 35^6 + 20^8 + 6^10 + 4^16 = 129^5` | 35,723,051,649 | 00:38:41 |
| 158 | `740^3 + 39^6 + 9^7 + 5^10 + 2^19 = 83^5` | 3,939,040,643 | 00:38:42 |
| 159 | `3988^3 + 407^4 + 11^8 + 3^15 + 4^16 = 157^5` | 95,388,992,557 | 00:38:43 |
| 160 | `320^4 + 96^5 + 4^13 + 5^15 + 2^18 + 3^21 = 3908^3` | 59,684,789,312 | 00:38:45 |
| 161 | `605^3 + 122^4 + 18^7 + 3^15 + 2^22 = 64^5` | 1,073,741,824 | 00:38:46 |
| 162 | `1212^3 + 107^4 + 5^11 + 4^15 + 3^16 = 79^5` | 3,077,056,399 | 00:38:47 |
| 163 | `229^3 + 109^4 + 12^8 + 3^15 + 2^22 = 57^5` | 601,692,057 | 00:38:48 |
| 164 | `3705^3 + 99^5 + 13^8 + 3^9 + 2^14 + 4^17 = 36^7` | 78,364,164,096 | 00:38:51 |
| 165 | `5531^3 + 197^4 + 48^7 + 12^9 + 3^12 + 2^19 = 5^17` | 762,939,453,125 | 00:38:52 |
| 166 | `242^4 + 30^6 + 41^7 + 21^8 + 4^16 + 3^17 + 2^21 = 189^5` | 241,162,079,949 | 00:38:54 |
| 167 | `371^3 + 109^5 + 15^7 + 3^10 + 4^12 = 50^6` | 15,625,000,000 | 00:38:56 |
| 168 | `1399^3 + 67^5 + 7^8 + 5^9 + 2^15 = 40^6` | 4,096,000,000 | 00:38:59 |
| 169 | `99164^2 + 263^4 + 6^13 + 2^21 = 55^6` | 27,680,640,625 | 00:39:04 |
| 170 | `2896^3 + 179^4 + 9^9 + 7^11 + 2^20 = 55^6` | 27,680,640,625 | 00:39:07 |
| 171 | `464^3 + 70^4 + 6^9 + 4^13 + 3^16 = 25^6` | 244,140,625 | 00:39:10 |

## Table A. Minimal representations, cases 172–191

The least right-hand base in case 172 is 55. Table B gives one further representation for each of cases 172, 190 and 191.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 172 | `789^3 + 49^4 + 3^10 + 4^11 + 2^21 = 55^5` | 503,284,375 | 00:39:14 |
| 173 | `27474^2 + 116^4 + 5^10 + 3^17 = 4^15 + 2^20` | 1,074,790,400 | 00:39:15 |
| 174 | `14^5 + 13^7 + 3^9 + 4^15 = 890^3 + 12^8 + 2^21` | 1,137,047,848 | 00:39:15 |
| 175 | `177811^2 + 15^7 + 4^15 = 56^6 + 7^11 + 3^16` | 32,861,352,920 | 00:39:16 |
| 176 | `768^3 + 10^8 + 4^18 = 143^5 + 46^6 + 3^12 + 2^19` | 69,272,461,568 | 00:39:16 |
| 177 | `39421^2 + 26^6 + 4^9 + 2^14 = 14^8 + 3^18` | 1,863,209,545 | 00:39:17 |
| 178 | `1502^3 + 5^8 + 8^9 + 3^12 = 39^6 + 9^7 + 2^17` | 3,523,657,802 | 00:39:17 |
| 179 | `6^7 + 8^9 + 3^12 = 5913^2 + 10^8 + 2^16` | 135,029,105 | 00:39:17 |
| 180 | `32480^2 + 1081^3 + 7^11 = 4^16 + 2^19` | 4,295,491,584 | 00:39:18 |
| 181 | `120^3 + 42^5 + 6^9 + 4^13 + 2^22 = 12^7 + 5^11 + 3^17` | 213,800,096 | 00:39:18 |
| 182 | `734^3 + 21^4 + 19^7 + 4^15 = 11^9 + 3^14 + 2^19` | 2,363,254,948 | 00:39:18 |
| 183 | `4963^2 + 4^4 + 6^11 = 9^9 + 2^13` | 387,428,681 | 00:39:19 |
| 184 | `350662^2 + 5^16 + 3^19 = 6508^3 + 4^15` | 276,713,990,336 | 00:39:19 |
| 185 | `149^4 + 17^5 + 3^15 = 725^3 + 6^10 + 4^13` | 508,653,165 | 00:39:19 |
| 186 | `251^4 + 7^9 + 3^13 + 2^20 = 1363^3 + 14^8 + 4^11` | 4,012,122,507 | 00:39:20 |
| 187 | `34^3 + 7^8 + 3^16 + 2^18 = 77^4 + 5^10 + 4^11` | 49,112,970 | 00:39:20 |
| 188 | `1161^3 + 115^5 + 4^11 + 7^12 = 266^4 + 5^15` | 35,523,989,661 | 00:39:21 |
| 189 | `71691^2 + 48^6 + 3^12 + 2^18 = 19^8 + 9^9` | 17,370,983,530 | 00:39:22 |
| 190 | `1386^2 + 28^5 + 2^9 = 9^7 + 3^15` | 19,131,876 | 00:39:22 |
| 191 | `10472^2 + 4^11 + 2^18 = 20^6 + 7^9 + 5^10` | 114,119,232 | 00:39:22 |

## Table A. Minimal representations, cases 192–211

Cases 192 and 193 give two more pairs of exponent lists with least common value $4^{18}$.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 192 | `3793^3 + 49^5 + 40^6 + 11^7 + 8^11 + 3^19 = 4^18` | 68,719,476,736 | 00:53:56 |
| 193 | `256562^2 + 199^4 + 44^5 + 3^19 = 4^18` | 68,719,476,736 | 00:53:56 |
| 194 | `360^4 + 78^5 + 46^6 + 12^7 + 5^10 + 6^12 + 2^20 = 3^22` | 31,381,059,609 | 00:53:56 |
| 195 | `410350^2 + 530^4 + 24^7 + 5^15 + 2^25 = 3^24` | 282,429,536,481 | 00:53:56 |
| 196 | `80^4 + 59^5 + 50^6 + 17^7 + 9^9 + 3^11 + 2^20 = 4^17` | 17,179,869,184 | 00:53:57 |
| 197 | `140047^2 + 76^5 + 18^9 + 12^10 + 4^11 = 3^24` | 282,429,536,481 | 00:53:57 |
| 198 | `63609^2 + 495^3 + 6^10 + 2^26 = 4^16` | 4,294,967,296 | 00:53:57 |
| 199 | `48755^2 + 1034^3 + 4^11 + 2^15 = 3^20` | 3,486,784,401 | 00:53:57 |
| 200 | `990^2 + 31^4 + 4^7 + 3^11 = 2^21` | 2,097,152 | 00:53:57 |
| 201 | `1220^3 + 72^4 + 16^7 + 3^9 + 5^11 + 2^24 = 6^12` | 2,176,782,336 | 00:53:58 |
| 202 | `35984^2 + 51^4 + 36^6 + 2^23 = 9^10` | 3,486,784,401 | 00:53:58 |
| 203 | `207^3 + 17^4 + 7^5 + 3^10 + 2^20 = 6^9` | 10,077,696 | 00:53:58 |
| 204 | `3561^3 + 110^4 + 12^10 + 6^11 + 4^14 + 2^26 = 69^6` | 107,918,163,081 | 00:53:59 |
| 205 | `8200^2 + 14^7 + 7^10 + 2^13 + 4^16 = 41^6` | 4,750,104,241 | 00:54:01 |
| 206 | `44251^2 + 21^7 + 5^10 + 2^19 + 3^20 = 44^6` | 7,256,313,856 | 00:54:02 |
| 207 | `77487^2 + 3^8 + 9^10 + 4^12 + 2^21 = 99^5` | 9,509,900,499 | 00:54:03 |
| 208 | `63552^2 + 47^5 + 9^10 + 4^14 + 2^23 = 26^7` | 8,031,810,176 | 00:54:04 |
| 209 | `58806^2 + 7^8 + 10^10 + 3^19 + 2^26 = 108^5` | 14,693,280,768 | 00:54:05 |
| 210 | `12641^2 + 6^8 + 4^10 + 2^19 = 113^4` | 163,047,361 | 00:54:06 |
| 211 | `222286^2 + 21^8 + 6^13 + 4^17 + 3^19 = 164^5` | 118,636,749,824 | 00:54:08 |

## Table A. Minimal representations, cases 212–231

Case 221 replaces $4^{12}$ in case 167 by $2^{24}$. The exponent lists differ, but the evaluated terms agree.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 212 | `207722^2 + 6^10 + 10^11 + 5^15 + 2^17 = 177^5` | 173,726,604,657 | 00:54:10 |
| 213 | `1304^3 + 404^4 + 15^8 + 4^16 + 2^23 = 129^5` | 35,723,051,649 | 00:54:10 |
| 214 | `749^3 + 6^5 + 4^10 + 5^12 + 3^19 + 2^23 = 207^4` | 1,836,036,801 | 00:54:11 |
| 215 | `4338^2 + 9^7 + 6^9 + 3^17 + 2^21 = 44^5` | 164,916,224 | 00:54:13 |
| 216 | `167678^2 + 20^8 + 7^12 + 2^14 + 3^19 = 64^6` | 68,719,476,736 | 00:54:14 |
| 217 | `86488^2 + 18^8 + 2^10 + 3^16 + 4^17 = 129^5` | 35,723,051,649 | 00:54:16 |
| 218 | `740^3 + 462^4 + 6^6 + 4^17 + 3^19 + 2^25 = 35^7` | 64,339,296,875 | 00:54:18 |
| 219 | `33205^2 + 15^7 + 11^8 + 4^15 + 2^22 = 37^6` | 2,565,726,409 | 00:54:19 |
| 220 | `8094^2 + 40^5 + 5^10 + 3^17 + 2^21 = 26^6` | 308,915,776 | 00:54:20 |
| 221 | `371^3 + 109^5 + 15^7 + 3^10 + 2^24 = 50^6` | 15,625,000,000 | 00:54:23 |
| 222 | `533^3 + 175^4 + 12^7 + 3^13 + 2^25 = 65^5` | 1,160,290,625 | 00:54:25 |
| 223 | `591^3 + 58^4 + 7^9 + 4^10 + 5^12 = 55^5` | 503,284,375 | 00:54:30 |
| 224 | `13124^2 + 3^7 + 5^9 + 4^12 + 2^17 = 24^6` | 191,102,976 | 00:54:35 |
| 225 | `22204^2 + 7^9 + 3^10 + 4^12 + 2^19 = 56^5` | 550,731,776 | 00:54:38 |
| 226 | `255^3 + 65^4 + 5^13 + 3^15 = 16^7 + 10^9 + 2^20` | 1,269,484,032 | 00:54:43 |
| 227 | `14^6 + 8^7 + 5^9 + 3^15 = 4988^2 + 2^20` | 25,928,720 | 00:54:43 |
| 228 | `9^10 + 6^12 + 2^25 = 831^3 + 261^4 + 11^8 + 4^14` | 5,697,121,169 | 00:54:43 |
| 229 | `13^7 + 7^11 + 4^16 = 9719^2 + 91^5 + 2^18` | 6,335,042,556 | 00:54:44 |
| 230 | `291^4 + 12^9 + 5^10 + 4^15 + 2^26 = 663^3 + 6^13 + 3^17` | 13,481,268,426 | 00:54:44 |
| 231 | `87^3 + 172^4 + 2^25 = 19^7 + 5^10 + 4^11 + 3^13` | 909,425,991 | 00:54:44 |

## Table A. Minimal representations, cases 232–252

Bases appear in exponent order on each side. Timestamps do not affect the ordering by common value.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 232 | `83^4 + 7^7 + 4^8 + 3^18 = 576^3 + 5^12 + 2^19` | 435,767,889 | 00:54:45 |
| 233 | `20845^2 + 4^7 + 2^22 = 19^5 + 5^11 + 3^18` | 438,724,713 | 00:54:45 |
| 234 | `19144^2 + 19^5 + 7^6 + 2^22 = 5^12 + 3^17` | 373,280,788 | 00:54:45 |
| 235 | `36^5 + 11^9 + 5^12 + 2^18 = 38737^2 + 3^19` | 2,662,816,636 | 00:54:45 |
| 236 | `554^3 + 21^7 + 3^19 = 215^4 + 63^5 + 2^22` | 3,133,381,472 | 00:54:46 |
| 237 | `13098^2 + 29^5 + 15^7 = 6^11 + 2^17` | 362,928,128 | 00:54:46 |
| 238 | `93895^2 + 15^7 + 6^10 = 98^5 + 2^23` | 9,047,596,576 | 00:54:46 |
| 239 | `764^3 + 70^4 + 11^8 + 5^12 + 2^21 = 31^6 + 3^16` | 930,550,402 | 00:54:46 |
| 240 | `1796^2 + 9^5 + 14^6 = 5^10 + 2^20` | 10,814,201 | 00:54:47 |
| 241 | `1546^2 + 1625^3 + 3^13 = 2^15 + 4^16` | 4,295,000,064 | 00:54:47 |
| 242 | `93^5 + 26^7 + 6^11 + 2^23 = 122362^2 + 3^18` | 15,359,879,533 | 00:54:47 |
| 243 | `575^3 + 40^5 + 13^7 + 3^16 = 5^9 + 6^11 + 2^25` | 398,304,613 | 00:54:47 |
| 244 | `6164^2 + 44^5 + 6^7 + 3^16 = 5^12 + 2^21` | 246,237,777 | 00:54:47 |
| 245 | `44^5 + 8^8 + 7^11 + 3^15 = 1265^3 + 23^6 + 2^20` | 2,173,369,090 | 00:54:48 |
| 246 | `5711^2 + 4^11 + 2^23 = 18^5 + 8^6 + 3^16` | 45,198,433 | 00:54:48 |
| 247 | `238233^2 + 10^8 + 5^14 + 4^15 = 12^10 + 7^11 + 3^17 + 2^23` | 64,032,219,738 | 00:54:48 |
| 248 | `433^3 + 38^7 + 15^8 + 4^17 = 70^6 + 9^10 + 6^13 + 3^16` | 134,239,525,138 | 00:54:49 |
| 249 | `19508^2 + 13^6 + 2^21 = 16^4 + 3^18` | 387,486,025 | 00:54:49 |
| 250 | `297^3 + 26^4 + 8^7 + 4^8 + 6^11 = 3^18 + 2^22` | 391,614,793 | 00:54:49 |
| 251 | `2637^3 + 13^7 + 2^20 = 333^4 + 10^6 + 5^14` | 18,400,885,946 | 00:54:49 |
| 252 | `922^3 + 345^4 + 10^9 + 4^17 = 122^5 + 5^14` | 33,130,597,257 | 00:54:49 |

## Table A. Minimal representations, cases 253–272

Case 272 has minimum 286,497 and two representations at the next common value, both listed in Table B.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 253 | `642^3 + 7^6 + 3^19 = 67^5 + 9^8 + 4^9 + 2^25` | 1,426,988,404 | 00:54:50 |
| 254 | `1504^3 + 95^5 + 11^9 = 7^6 + 28^7 + 3^14` | 13,497,829,130 | 00:54:50 |
| 255 | `191^4 + 11^9 + 4^16 = 89351^2 + 3^11` | 7,983,778,348 | 00:54:51 |
| 256 | `2533^3 + 39^4 + 60^5 + 2^19 = 19^8 + 5^11` | 17,032,391,166 | 00:54:51 |
| 257 | `55^5 + 4^8 + 3^15 = 15337^2 + 7^10` | 517,698,818 | 00:54:52 |
| 258 | `36120^2 + 8^6 + 18^7 + 3^20 = 12^9 + 5^12` | 5,403,920,977 | 00:54:52 |
| 259 | `433^3 + 79^5 + 6^11 + 3^12 + 2^20 = 12^7 + 9^10` | 3,522,616,209 | 00:54:53 |
| 260 | `60052^2 + 33^6 + 2^22 = 16^8 + 6^11 + 5^12` | 4,901,904,977 | 00:54:53 |
| 261 | `29110^2 + 3^7 + 5^12 + 2^18 = 30^6 + 6^11` | 1,091,797,056 | 00:54:54 |
| 262 | `53929^2 + 6^12 + 4^14 + 2^24 = 269^4 + 8^9` | 5,370,332,049 | 00:54:54 |
| 263 | `100^5 + 19^8 + 4^12 + 2^21 = 1850^3 + 14^9 + 5^10` | 27,002,437,409 | 00:54:55 |
| 264 | `1147^3 + 26^7 + 3^14 = 291^4 + 8^8 + 11^9` | 9,545,596,668 | 00:54:56 |
| 265 | `3111^3 + 11^10 + 3^12 + 4^18 + 2^22 = 319^4 + 38^7` | 124,770,883,713 | 00:54:57 |
| 266 | `3824^2 + 2^23 = 281^3 + 7^7` | 23,011,584 | 00:54:58 |
| 267 | `92^5 + 14^8 + 6^9 = 1990^3 + 13^7 + 4^11 + 3^17` | 8,076,681,984 | 00:55:00 |
| 268 | `439^4 + 65^6 + 14^8 + 5^13 + 3^18 = 4872^3 + 2^19` | 115,644,187,136 | 00:55:00 |
| 269 | `924^3 + 40^6 + 7^7 + 4^11 + 3^18 = 88^5 + 2^13` | 5,277,327,360 | 00:55:00 |
| 270 | `90433^2 + 28^7 + 2^24 = 86^5 + 19^8` | 21,687,833,217 | 00:55:01 |
| 271 | `5622^2 + 5^11 + 4^13 = 40^5 + 9^8 + 2^21` | 147,543,873 | 00:55:02 |
| 272 | `28^3 + 7^4 + 8^6 = 6^7 + 3^8` | 286,497 | 00:55:02 |

## Table A. Minimal representations, cases 273–292

Cases 273–387 add 115 equations. In 64 the right side is a single power. The other 51 have sums on both sides.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 273 | `70817^2 + 45^6 + 8^8 + 3^13 + 4^17 + 2^19 = 5^15` | 30,517,578,125 | 01:04:37 |
| 274 | `524265^2 + 27^5 + 3^7 + 5^10 = 4^19` | 274,877,906,944 | 01:04:37 |
| 275 | `26253^2 + 373^4 + 6^9 + 4^10 + 3^21 = 5^15` | 30,517,578,125 | 01:04:38 |
| 276 | `881^2 + 105^4 + 7^8 + 4^10 = 3^17` | 129,140,163 | 01:04:38 |
| 277 | `92897^2 + 2034^3 + 7^7 + 2^27 = 4^17` | 17,179,869,184 | 01:04:38 |
| 278 | `2425^2 + 30^4 + 12^7 + 2^19 = 3^16` | 43,046,721 | 01:04:38 |
| 279 | `162513^2 + 1441^3 + 4^10 + 7^11 = 3^22` | 31,381,059,609 | 01:04:39 |
| 280 | `33713^2 + 61^4 + 11^6 + 6^9 = 3^19` | 1,162,261,467 | 01:04:39 |
| 281 | `554^3 + 26^4 + 7^7 + 10^8 + 9^10 + 2^29 = 4^16` | 4,294,967,296 | 01:04:39 |
| 282 | `933^3 + 63^4 + 17^5 + 5^12 + 2^18 = 4^15` | 1,073,741,824 | 01:04:39 |
| 283 | `34625^2 + 97^5 + 25^6 + 12^8 = 3^21` | 10,460,353,203 | 01:04:40 |
| 284 | `9011^2 + 18^5 + 12^7 + 4^14 + 2^16 = 3^18` | 387,420,489 | 01:04:40 |
| 285 | `384747^2 + 79^5 + 14^8 + 2^13 + 3^14 = 5^16` | 152,587,890,625 | 01:04:40 |
| 286 | `8493^2 + 116^4 + 6^5 + 2^27 = 3^18` | 387,420,489 | 01:04:40 |
| 287 | `116780^2 + 1053^3 + 11^9 + 2^24 = 4^17` | 17,179,869,184 | 01:04:41 |
| 288 | `74445^2 + 14^6 + 6^7 + 8^8 + 2^29 = 5^14` | 6,103,515,625 | 01:04:41 |
| 289 | `1153^2 + 125^4 + 11^8 + 10^10 + 2^19 = 3^21` | 10,460,353,203 | 01:04:41 |
| 290 | `49358^2 + 98^4 + 9^7 + 3^21 + 2^26 = 6^13` | 13,060,694,016 | 01:04:41 |
| 291 | `285^4 + 13^5 + 26^6 + 3^10 + 4^12 + 5^14 + 2^25 = 6^13` | 13,060,694,016 | 01:04:42 |
| 292 | `1847^3 + 52^5 + 38^7 + 9^8 + 4^13 + 2^14 + 3^22 = 5^16` | 152,587,890,625 | 01:04:42 |

## Table A. Minimal representations, cases 293–312

The minimum $3^{25}$ in case 293 exceeds $5^{17}$ in cases 92, 152 and 165.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 293 | `915941^2 + 67^4 + 45^6 + 2^24 = 3^25` | 847,288,609,443 | 01:04:42 |
| 294 | `138846^2 + 2216^3 + 5^13 + 2^17 = 9^11` | 31,381,059,609 | 01:04:43 |
| 295 | `10249^2 + 61^5 + 21^6 + 3^14 + 2^25 = 8^10` | 1,073,741,824 | 01:04:43 |
| 296 | `3926^3 + 13^5 + 25^7 + 7^9 + 6^11 + 3^19 + 2^29 = 8^12` | 68,719,476,736 | 01:04:44 |
| 297 | `1559^3 + 263^4 + 66^5 + 31^7 + 3^22 = 4^18` | 68,719,476,736 | 01:04:44 |
| 298 | `735^3 + 26^4 + 25^6 + 12^8 + 2^21 = 8^10` | 1,073,741,824 | 01:04:45 |
| 299 | `146437^2 + 1644^3 + 4^12 + 2^25 = 11^10` | 25,937,424,601 | 01:04:45 |
| 300 | `17283^2 + 18^6 + 12^7 + 4^12 + 2^21 = 9^9` | 387,420,489 | 01:04:45 |
| 301 | `15336^2 + 238^4 + 2^11 + 3^16 = 9^10` | 3,486,784,401 | 01:04:46 |
| 302 | `9707^2 + 85^4 + 7^7 + 2^26 = 11^8` | 214,358,881 | 01:04:46 |
| 303 | `14847^2 + 6^7 + 10^9 + 8^10 + 4^14 = 15^8` | 2,562,890,625 | 01:04:47 |
| 304 | `2930^2 + 75^3 + 3^18 + 2^25 = 12^8` | 429,981,696 | 01:04:48 |
| 305 | `254244^2 + 21^7 + 10^8 + 6^12 + 3^13 = 16^9` | 68,719,476,736 | 01:04:49 |
| 306 | `1408^3 + 56^5 + 15^9 + 8^11 + 3^12 + 2^31 = 34^7` | 52,523,350,144 | 01:04:49 |
| 307 | `4574^2 + 510^4 + 13^9 + 2^25 = 23^8` | 78,310,985,281 | 01:04:51 |
| 308 | `20859^2 + 16^7 + 6^10 + 4^15 + 2^19 = 35^6` | 1,838,265,625 | 01:04:51 |
| 309 | `3800^3 + 28^4 + 13^9 + 2^15 + 3^21 = 150^5` | 75,937,500,000 | 01:04:52 |
| 310 | `119960^2 + 52^5 + 4^15 + 3^22 + 2^32 = 61^6` | 51,520,374,361 | 01:04:53 |
| 311 | `1234^3 + 15^6 + 14^7 + 6^9 + 2^26 = 73^5` | 2,073,071,593 | 01:04:54 |
| 312 | `583^3 + 68^4 + 2^10 + 4^15 + 3^18 = 70^5` | 1,680,700,000 | 01:04:54 |

## Table A. Minimal representations, cases 313–331

Case 327 contains a 32nd power. Its minimum common value is $130^5$.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 313 | `17166^2 + 10^8 + 4^10 + 7^11 = 75^5` | 2,373,046,875 | 01:04:56 |
| 314 | `48550^2 + 114^5 + 5^12 + 3^15 + 2^18 = 30^7` | 21,870,000,000 | 01:04:56 |
| 315 | `944^3 + 20^5 + 4^7 + 2^13 + 3^16 = 31^6` | 887,503,681 | 01:04:57 |
| 316 | `525^3 + 126^4 + 6^12 + 4^16 + 3^19 + 2^20 = 26^7` | 8,031,810,176 | 01:04:58 |
| 317 | `2864^3 + 92^4 + 5^9 + 4^13 + 3^19 = 54^6` | 24,794,911,296 | 01:04:59 |
| 318 | `52534^2 + 14^9 + 11^10 + 3^17 + 2^32 = 140^5` | 53,782,400,000 | 01:05:00 |
| 319 | `100507^2 + 23^7 + 18^8 + 4^14 + 2^15 = 54^6` | 24,794,911,296 | 01:05:01 |
| 320 | `37466^2 + 10^9 + 9^10 + 3^15 + 2^16 = 90^5` | 5,904,900,000 | 01:05:03 |
| 321 | `6308^2 + 14^5 + 6^10 + 3^16 + 2^22 = 23^6` | 148,035,889 | 01:05:04 |
| 322 | `3044^3 + 6^5 + 28^6 + 3^20 + 2^32 = 437^4` | 36,469,158,961 | 01:05:05 |
| 323 | `376^2 + 6^8 + 3^10 + 4^13 + 2^24 = 21^6` | 85,766,121 | 01:05:07 |
| 324 | `116968^2 + 5^8 + 8^9 + 4^12 + 2^23 = 49^6` | 13,841,287,201 | 01:05:08 |
| 325 | `136^3 + 66^4 + 7^9 + 3^10 + 2^21 = 20^6` | 64,000,000 | 01:05:10 |
| 326 | `2878^2 + 51^4 + 4^10 + 3^15 + 2^25 = 20^6` | 64,000,000 | 01:05:12 |
| 327 | `1323^3 + 12^4 + 4^10 + 5^15 + 2^32 = 130^5` | 37,129,300,000 | 01:05:14 |
| 328 | `101112^2 + 14^8 + 7^10 + 4^16 + 2^31 = 113^5` | 18,424,351,793 | 01:05:16 |
| 329 | `28411^2 + 7^8 + 5^11 + 3^18 = 188^4` | 1,249,198,336 | 01:05:20 |
| 330 | `81853^2 + 17^8 + 4^9 + 7^10 + 2^26 = 107^5` | 14,025,517,307 | 01:05:24 |
| 331 | `2039^3 + 48^4 + 6^9 + 5^10 + 2^29 = 98^5` | 9,039,207,968 | 01:05:28 |

## Table A. Minimal representations, cases 332–348

Cases 332, 333 and 334 each have two minimizers. In each pair the multisets of evaluated powers on the left differ.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 332a | `102971^2 + 104^4 + 2^7 + 14^9 = 3^22` | 31,381,059,609 | 01:05:33 |
| 332b | `93885^2 + 154^4 + 30^7 + 8^9 = 3^22` | 31,381,059,609 | 01:05:33 |
| 333a | `1603^3 + 12^4 + 47^5 + 25^7 + 2^23 = 3^21` | 10,460,353,203 | 01:05:34 |
| 333b | `1799^3 + 81^4 + 11^5 + 24^7 + 2^23 = 3^21` | 10,460,353,203 | 01:05:34 |
| 334a | `143102^2 + 710^4 + 7^10 + 3^11 + 2^18 = 4^19` | 274,877,906,944 | 01:05:34 |
| 334b | `461370^2 + 417^4 + 5^10 + 9^11 + 3^18 = 4^19` | 274,877,906,944 | 01:05:34 |
| 335 | `537^3 + 112^4 + 7^7 + 4^13 + 2^16 = 52^5` | 380,204,032 | 01:05:34 |
| 336 | `327^3 + 5^6 + 4^8 + 7^9 + 3^10 + 2^24 = 98^4` | 92,236,816 | 01:05:37 |
| 337 | `49^5 + 17^7 + 4^8 + 5^9 + 3^18 = 54^4 + 8^10 + 2^13` | 1,082,253,072 | 01:05:38 |
| 338 | `8^11 + 6^12 + 4^13 + 2^20 = 435^3 + 243^4 + 5^14 + 3^19` | 10,834,874,368 | 01:05:38 |
| 339 | `534^3 + 304^4 + 11^9 + 2^19 = 9^10 + 5^14 + 4^15 + 3^18` | 11,051,462,339 | 01:05:38 |
| 340 | `2623^2 + 356^3 + 2^20 = 10^7 + 3^16` | 53,046,721 | 01:05:39 |
| 341 | `1038^3 + 30^6 + 15^8 = 14^7 + 5^10 + 4^16 + 2^17` | 4,410,277,497 | 01:05:39 |
| 342 | `4370^2 + 14^5 + 3^16 = 5^9 + 6^10 + 2^18` | 62,681,445 | 01:05:39 |
| 343 | `14219^2 + 6^9 = 592^3 + 3^14` | 212,257,657 | 01:05:39 |
| 344 | `174^3 + 86^4 + 20^5 + 2^13 = 5^11 + 3^15` | 63,177,032 | 01:05:40 |
| 345 | `5572^2 + 30^6 + 7^10 + 2^19 = 10^9 + 3^16` | 1,043,046,721 | 01:05:40 |
| 346 | `9^9 + 2^12 + 3^20 = 546^3 + 93^4 + 15^8 + 4^15` | 3,874,208,986 | 01:05:40 |
| 347 | `132^3 + 4^9 + 5^12 = 109^4 + 14^7 + 2^17` | 246,702,737 | 01:05:41 |
| 348 | `18318^2 + 12^6 + 11^7 + 3^14 = 6^11 + 2^13` | 362,805,248 | 01:05:41 |

## Table A. Minimal representations, cases 349–368

Case 360 has three terms on the left and four on the right. Indecomposability excludes a split into two smaller equalities.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 349 | `33392^2 + 1141^3 + 3^21 = 6^13 + 2^17` | 13,060,825,088 | 01:05:41 |
| 350 | `123^5 + 5^12 + 2^24 = 166084^2 + 13^8 + 3^15` | 28,413,974,684 | 01:05:41 |
| 351 | `17962^2 + 53^5 + 10^6 + 2^23 = 6^11 + 3^18` | 750,217,545 | 01:05:42 |
| 352 | `19^6 + 18^7 + 9^11 + 3^16 = 35^4 + 69^5 + 5^15 + 2^18` | 32,083,372,243 | 01:05:42 |
| 353 | `1062^2 + 6^5 + 2^30 = 181^4 + 3^13` | 1,074,877,444 | 01:05:42 |
| 354 | `10592^2 + 4^14 + 3^17 = 28^6 + 11^7 + 2^23` | 509,766,083 | 01:05:42 |
| 355 | `11^5 + 10^8 + 4^16 = 56856^2 + 2^18 + 3^19` | 4,395,128,347 | 01:05:43 |
| 356 | `89^4 + 5^11 + 2^28 = 322^3 + 51^5 + 3^13` | 380,005,822 | 01:05:43 |
| 357 | `639^3 + 10^8 + 3^16 = 51^5 + 6^9 + 5^11 + 2^15` | 403,963,840 | 01:05:43 |
| 358 | `17579^2 + 4^13 + 3^17 = 55^5 + 5^9 + 2^15` | 505,270,268 | 01:05:43 |
| 359 | `53668^2 + 18^7 + 9^8 = 39^6 + 2^24` | 3,535,520,977 | 01:05:44 |
| 360 | `4^9 + 5^12 + 3^13 = 584^3 + 57^4 + 11^7 + 2^24` | 245,997,092 | 01:05:44 |
| 361 | `6^10 + 5^13 + 2^27 = 32166^2 + 52^5 + 3^12` | 1,415,387,029 | 01:05:44 |
| 362 | `20^7 + 3^16 + 2^27 = 37503^2 + 18^6 + 4^12` | 1,457,264,449 | 01:05:45 |
| 363 | `12^8 + 4^12 + 5^14 = 357^3 + 83^5 + 37^6 + 2^13` | 6,550,274,537 | 01:05:45 |
| 364 | `951^3 + 4^14 + 2^27 = 36^4 + 3^7 + 7^9 + 5^13` | 1,262,738,535 | 01:05:45 |
| 365 | `76^5 + 10^7 + 3^20 + 2^23 = 77289^2 + 4^13` | 6,040,698,385 | 01:05:46 |
| 366 | `6^6 + 10^9 + 7^12 + 2^23 = 120753^2 + 4^14` | 14,849,722,465 | 01:05:46 |
| 367 | `146^3 + 91^4 + 3^15 + 2^22 = 7^9 + 4^10 + 5^11` | 90,230,308 | 01:05:46 |
| 368 | `105^4 + 9^6 + 2^27 = 3487^2 + 5^12` | 256,299,794 | 01:05:47 |

## Table A. Minimal representations, cases 369–387

Table B gives the second distinct value for each of cases 383–387.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 369 | `12077^2 + 146^4 + 2^24 = 18^7 + 3^14` | 617,003,001 | 01:05:47 |
| 370 | `66^4 + 14^6 + 10^8 + 2^27 = 255^3 + 5^12` | 260,722,000 | 01:05:48 |
| 371 | `71129^2 + 26^6 + 2^32 = 181^4 + 8^11` | 9,663,217,713 | 01:05:48 |
| 372 | `47180^2 + 15^9 + 6^13 + 4^17 + 3^24 = 204^5 + 2^25` | 353,339,411,456 | 01:05:48 |
| 373 | `17^7 + 7^8 + 5^9 + 2^21 = 711^3 + 8^6 + 6^10` | 420,153,751 | 01:05:49 |
| 374 | `10^9 + 8^12 + 3^19 = 1233^3 + 52^5 + 63^6 + 5^14` | 70,881,738,203 | 01:05:49 |
| 375 | `93202^2 + 22^6 + 2^27 = 93^5 + 7^11` | 8,934,210,436 | 01:05:50 |
| 376 | `88^4 + 111^5 + 21^7 + 11^8 + 4^14 = 13^9 + 8^11` | 19,194,433,965 | 01:05:50 |
| 377 | `215^4 + 77^6 + 3^23 + 2^29 = 6717^3 + 4^11 + 6^12` | 305,239,180,453 | 01:05:51 |
| 378 | `10534^2 + 9^6 + 3^15 + 2^23 = 4^7 + 8^9` | 134,234,112 | 01:05:51 |
| 379 | `10^7 + 7^10 + 5^11 + 3^13 + 2^25 = 101^4 + 47^5 + 9^8` | 376,452,129 | 01:05:52 |
| 380 | `483^4 + 6^11 + 2^31 = 45367^2 + 22^8` | 56,934,038,225 | 01:05:53 |
| 381 | `70685^2 + 2^12 + 4^17 = 26^5 + 53^6` | 22,176,242,505 | 01:05:53 |
| 382 | `88^5 + 9^9 + 2^28 = 77027^2 + 4^7` | 5,933,175,113 | 01:05:54 |
| 383 | `2479^2 + 69^3 + 2^18 = 5^9 + 3^14` | 6,736,094 | 01:05:55 |
| 384 | `3376^2 + 12^5 + 3^8 = 15^6 + 2^18` | 11,652,769 | 01:05:55 |
| 385 | `4072^2 + 8^8 + 4^12 = 7^9 + 5^10 + 2^14` | 50,135,616 | 01:05:56 |
| 386 | `127^2 + 8^8 + 2^13 = 63^4 + 4^10` | 16,801,537 | 01:05:56 |
| 387 | `25^6 + 5^7 + 2^8 + 3^16 = 319^3 + 48^5` | 287,265,727 | 01:05:57 |

## Table A. Batch 8 by number of terms

Batch 8 covers 1,394 selected cases with IDs from 388 to 1793. Each row below groups equations by the total number of powers on both sides. The final two columns count representations, including ties.

| Terms | Cases | Single power on right | Tied minima¹ | Minimizers | Further rows |
|---:|---:|---:|---:|---:|---:|
| 4 | 96 | 59 | 11 | 114 | 10 |
| 5 | 583 | 230 | 18 | 604 | 58 |
| 6 | 475 | 138 | 13 | 490 | 27 |
| 7 | 176 | 39 | 0 | 176 | 9 |
| 8 | 64 | 19 | 1 | 65 | 0 |
| Total | 1394 | 485 | 43 | 1449 | 104 |

¹ A case with several minimizers counts once in this column. Of the 1,394 cases in this batch, 43 have tied minima.

The minima for this batch range from 16,384 (cases 1313, 1680) to 847,288,609,443 (case 873). The number of terms alone does not determine the minimum.

We retained the original case numbers. Twelve cases in batch 8 were omitted because a minimizing equality was already listed, sometimes with the same powers written differently. This check does not establish priority.

### Reading the complete tables

The printed tables retain cases 90–387 and give selected results from batches 8 through 11. The CSV files contain every row in both parts of the study. Group rows by case and order the distinct values of N from least to greatest. Each row gives the exponent lists, equality, common value and local timestamp. Local records for 2027-01-01.

[minima.csv](minima.csv) · [followups.csv](followups.csv)

## Table A. Batch 8 minimizers

All minimizers are shown for each selected case. Letter suffixes distinguish tied representations. Local records for 2027-01-01.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 388 | `52^4 + 4^16 = 62443^2 + 7^9 + 6^11` | 4,302,278,912 | 01:30:27 |
| 389 | `4102^2 + 3^9 + 5^10 + 2^18 = 72^4` | 26,873,856 | 01:30:27 |
| 390 | `13^9 + 3^17 = 51703^2 + 31^5 + 26^7` | 10,733,639,536 | 01:30:28 |
| 391 | `59^2 + 50^3 + 2^18 = 5^8` | 390,625 | 01:30:28 |
| 392 | `91^4 + 40^5 = 284^3 + 23^6 + 2^15` | 170,974,961 | 01:30:29 |
| 393 | `281^3 + 2^9 = 4172^2 + 3^14` | 22,188,553 | 01:30:30 |
| 394 | `61995^2 + 33^5 + 7^9 + 6^13 = 19^8` | 16,983,563,041 | 01:30:30 |
| 395 | `118^4 + 3^9 = 546^3 + 27^5 + 8^8` | 193,897,459 | 01:30:30 |
| 399 | `1169^3 + 115^4 + 55^5 + 5^11 + 3^19 = 9^10` | 3,486,784,401 | 01:30:31 |
| 434 | `735^3 + 21^7 + 4^16 = 106^4 + 8^9 + 5^14 + 3^17` | 6,493,121,212 | 01:30:49 |
| 510 | `146^3 + 16^7 + 7^9 + 3^12 + 4^13 + 2^15 = 8^8 + 6^11` | 379,574,272 | 01:31:38 |
| 852a | `11424^2 + 1460^3 + 5^12 = 3^20` | 3,486,784,401 | 01:34:13 |
| 852b | `47883^2 + 983^3 + 5^12 = 3^20` | 3,486,784,401 | 01:34:13 |
| 852c | `53095^2 + 751^3 + 5^12 = 3^20` | 3,486,784,401 | 01:34:13 |
| 873 | `9339^3 + 10^6 + 20^7 + 7^9 + 9^11 + 4^13 + 2^18 = 3^25` | 847,288,609,443 | 01:34:20 |
| 1313 | `11^2 + 23^3 + 4^6 = 2^14` | 16,384 | 01:37:23 |
| 1793 | `8124^2 + 28^4 + 4^9 + 3^16 + 2^27 = 5^12` | 244,140,625 | 01:42:32 |

## Table A. Batch 9 by number of terms

Batch 9 covers 3,731 selected cases with IDs from 1795 to 6485. Each row groups equations by the total number of powers on both sides. The last two columns count representations, including ties.

| Terms | Cases | Single power on right | Tied minima¹ | Minimizers | Further rows |
|---:|---:|---:|---:|---:|---:|
| 5 | 76 | 11 | 6 | 85 | 322 |
| 6 | 811 | 230 | 96 | 970 | 3173 |
| 7 | 1450 | 476 | 155 | 1678 | 4603 |
| 8 | 1180 | 345 | 111 | 1319 | 3555 |
| 9 | 214 | 66 | 26 | 243 | 609 |
| Total | 3731 | 1128 | 394 | 4295 | 12262 |

¹ Each case with several minimizers counts once in this column. Of the 3,731 cases in this batch, 394 have tied minima.

The minima in this batch range from 8,321 (case 2218) to 10,000,000,000,000 (case 2523).

Of the 4,295 minimizers, 3,455 contain a base equal to 1. The corresponding power contributes 1 at its assigned exponent. Requiring every base to exceed 1 would change the problem.

### Scope of the tables

Case numbers follow the search dataset. A missing number carries no implication about solvability. The data files record 4,295 minimizers and 12,262 further representations in this batch. For each case, the last recorded value is the limit of our ranking claim. Local records for 2027-01-01.

[minima.csv](minima.csv) · [followups.csv](followups.csv)

## Table A. Selected minimizers in batch 9

All minimizers are shown for each selected case. Letter suffixes distinguish tied representations. Local records for 2027-01-01.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 1795 | `1946^2 + 1^11 + 3^13 + 2^15 + 1^19 + 2^20 = 6^8 + 3^14` | 6,462,585 | 01:43:06 |
| 1796a | `5575^2 + 619^3 + 2^10 + 3^11 + 1^28 = 4^14` | 268,435,456 | 01:43:07 |
| 1796b | `9006^2 + 572^3 + 2^10 + 3^11 + 1^28 = 4^14` | 268,435,456 | 01:43:07 |
| 1797 | `34^5 + 12^6 + 10^8 + 6^11 + 2^14 + 2^18 + 2^23 + 1^26 = 151^4` | 519,885,601 | 01:43:07 |
| 1798 | `8^5 + 4^13 + 1^16 + 1^20 + 1^21 + 1^25 = 8190^2 + 4^8` | 67,141,636 | 01:43:09 |
| 1799 | `6184^2 + 44^4 + 4^10 + 2^13 + 1^28 = 9^8` | 43,046,721 | 01:43:13 |
| 1800 | `36^6 + 9^8 + 6^13 + 2^22 = 119201^2 + 4^15 + 2^21` | 15,284,717,377 | 01:43:15 |
| 1802 | `350^4 + 69^5 + 92^6 + 5^9 + 11^10 + 3^12 + 1^22 + 3^23 = 12^11` | 743,008,370,688 | 01:43:17 |
| 1804 | `2^13 + 2^19 + 2^22 + 1^26 = 1625^2 + 38^4 + 2^10` | 4,726,785 | 01:43:17 |
| 1805 | `1034^2 + 9^8 + 4^10 + 3^13 + 1^18 = 3^14 + 2^15 + 2^23 + 2^25` | 46,758,777 | 01:43:19 |
| 1807a | `33954^2 + 99^5 + 15^7 + 1^27 = 5^12 + 3^17 + 3^21` | 10,833,633,991 | 01:43:20 |
| 1807b | `69645^2 + 84^5 + 21^7 + 1^27 = 5^12 + 3^17 + 3^21` | 10,833,633,991 | 01:43:20 |
| 1819 | `162^3 + 1^22 + 2^27 = 11331^2 + 6^9` | 138,469,257 | 01:43:28 |
| 2218 | `17^2 + 6^5 + 2^8 = 2^7 + 2^13 + 1^23` | 8,321 | 01:49:45 |
| 2523a | `2914175^2 + 253^5 + 7^10 + 6^15 + 2^18 + 1^26 + 2^29 = 10^13` | 10,000,000,000,000 | 01:54:51 |
| 2523b | `680803^2 + 393^5 + 12^10 + 5^15 + 4^18 + 1^26 + 2^29 = 10^13` | 10,000,000,000,000 | 01:54:51 |
| 6485 | `186^3 + 5^4 + 5^9 + 1^11 + 1^15 + 2^23 = 16^6` | 16,777,216 | 03:10:05 |

## Table A. Batch 10 by number of terms

Batch 10 covers 1,562 selected cases with IDs from 6486 to 8666. Each row groups equations by the total number of powers on both sides. The last two columns count representations, including ties.

| Terms | Cases | Single power on right | Tied minima¹ | Minimizers | Further rows |
|---:|---:|---:|---:|---:|---:|
| 5 | 22 | 3 | 3 | 25 | 74 |
| 6 | 320 | 94 | 25 | 364 | 1117 |
| 7 | 590 | 160 | 40 | 636 | 1763 |
| 8 | 525 | 136 | 49 | 592 | 1414 |
| 9 | 105 | 18 | 7 | 114 | 337 |
| Total | 1562 | 411 | 124 | 1731 | 4705 |

¹ Each case with several minimizers counts once in this column. Of the 1,562 cases in this batch, 124 have tied minima.

The minima in this batch range from 4,097 (case 7947) to 7,625,597,484,987 (cases 7262, 7342).

Of the 1,731 minimizers, 1,350 contain a base equal to 1. The minimum can change if every base must exceed 1.

### Scope of the tables

Case numbers follow the search dataset. A missing number carries no implication about solvability. The data files record 1,731 minimizers and 4,705 further representations in this batch. For each case, the last recorded value is the limit of our ranking claim. Local records for 2027-01-01.

We compared the evaluated powers on each side with published tables. In 58 rows both sides use the minimum number of distinct-exponent terms within the range studied by [Garista and Zanoni](https://armjmath.sci.am/index.php/ajm/article/download/1347/261). We did not locate those specific pairs in the public table.

[minima.csv](minima.csv) · [followups.csv](followups.csv)

## Table A. Selected minimizers in batch 10

All minimizers are shown for each selected case. Letter suffixes distinguish tied representations. Local records for 2027-01-01.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 6486 | `45^4 + 2^17 + 2^18 + 2^25 = 6167^2 + 4^7` | 38,048,273 | 03:10:08 |
| 6487 | `29288^2 + 3^7 + 11^8 + 3^13 + 1^26 = 2^9 + 4^15` | 1,073,742,336 | 03:10:11 |
| 6488 | `728053^2 + 3082^3 + 2^16 + 2^27 + 2^34 = 15^10` | 576,650,390,625 | 03:10:13 |
| 6489 | `66^3 + 3^7 + 2^10 = 13^4 + 4^9 + 1^22 + 1^23` | 290,707 | 03:10:15 |
| 6490 | `23^5 + 3^12 + 2^15 + 2^16 + 1^21 + 1^25 = 1511^2 + 3^14` | 7,066,090 | 03:10:16 |
| 6493 | `10820^2 + 1^17 + 1^20 + 1^22 = 22^6 + 2^10 + 3^13 + 2^21` | 117,072,403 | 03:10:17 |
| 6507 | `19^4 + 2^7 + 2^13 = 87^2 + 2^17` | 138,641 | 03:10:30 |
| 6516 | `1867^3 + 1302^4 + 13^10 + 1^15 + 4^16 + 3^24 = 9^13 + 5^17 + 2^21` | 3,304,807,378,606 | 03:10:44 |
| 6890a | `127^2 + 4^7 + 2^8 = 1^5 + 2^15` | 32,769 | 03:17:19 |
| 6890b | `127^2 + 4^7 + 2^8 = 8^5 + 1^15` | 32,769 | 03:17:19 |
| 7262 | `2732611^2 + 5^8 + 11^9 + 9^10 + 3^13 + 5^16 + 1^19 = 3^27` | 7,625,597,484,987 | 03:24:11 |
| 7947a | `25^2 + 6^4 + 2^7 + 2^11 = 2^12 + 1^24` | 4,097 | 03:36:16 |
| 7947b | `36^2 + 5^4 + 2^7 + 2^11 = 2^12 + 1^24` | 4,097 | 03:36:16 |
| 8666 | `87^4 + 6^9 + 3^15 + 1^23 = 433^3 + 3^7 + 3^12` | 81,716,365 | 03:49:45 |

## Table A. Batch 11 by number of terms

Batch 11 covers 13,467 selected cases with IDs from 1794 to 25674. Each row groups equations by the total number of powers on both sides. The last two columns count representations, including ties.

| Terms | Cases | Single power on right | Tied minima¹ | Minimizers | Further rows |
|---:|---:|---:|---:|---:|---:|
| 5 | 245 | 44 | 33 | 288 | 696 |
| 6 | 2543 | 725 | 230 | 2905 | 6769 |
| 7 | 5113 | 1350 | 435 | 5747 | 13199 |
| 8 | 4722 | 1138 | 376 | 5264 | 11964 |
| 9 | 844 | 241 | 79 | 941 | 2249 |
| Total | 13467 | 3498 | 1153 | 15145 | 34877 |

¹ Each case with several minimizers counts once in this column. Of the 13,467 cases in this batch, 1,153 have tied minima.

The minima in this batch range from 515 (case 16010) to 7,450,580,596,923,828,125 (case 2447).

Of the 15,145 minimizers, 11,059 contain a base equal to 1. The minimum can change if every base must exceed 1.

### Scope of the tables

Case numbers follow the search dataset. A missing number carries no implication about solvability. The data files record 15,145 minimizers and 34,877 further representations in this batch. For each case, the last recorded value is the limit of our ranking claim. Local records for 2027-01-01.

We compared the evaluated powers on each side with published tables. In 434 rows both sides use the minimum number of distinct-exponent terms within the range studied by [Garista and Zanoni](https://armjmath.sci.am/index.php/ajm/article/download/1347/261). Their published list extends to 40,000. We have not located these specific pairs in a public table.

[minima.csv](minima.csv) · [followups.csv](followups.csv)

## Table A. Selected minimizers in batch 11

All minimizers are shown for each selected case. Letter suffixes distinguish tied representations. Local records for 2027-01-01.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 1794 | `749^3 + 142^4 + 7^6 + 4^13 + 4^14 = 3^11 + 3^19` | 1,162,438,614 | 09:32:18 |
| 1801 | `220707^2 + 93^6 + 2^12 + 5^16 = 10^9 + 2^20 + 3^25` | 848,289,658,019 | 09:32:21 |
| 1803a | `11879^3 + 66^6 + 42^7 + 69^8 + 20^11 + 8^15 + 7^18 = 5^22` | 2,384,185,791,015,625 | 11:28:08 |
| 1803b | `127455^3 + 217^6 + 14^7 + 26^8 + 20^11 + 6^15 + 5^18 = 5^22` | 2,384,185,791,015,625 | 11:28:08 |
| 1803c | `75042^3 + 141^6 + 50^7 + 25^8 + 23^11 + 10^15 + 2^18 = 5^22` | 2,384,185,791,015,625 | 11:28:08 |
| 1806 | `51^6 + 12^13 + 3^20 = 9848029^2 + 72^7 + 2^18 + 1^23` | 107,014,288,451,274 | 11:28:17 |
| 1831 | `38^6 + 11^13 + 8^15 = 8029^3 + 390^5 + 93^7 + 1^27` | 69,710,095,169,147 | 09:32:35 |
| 1868 | `585^4 + 11^9 + 5^12 + 5^14 + 3^22 + 1^24 = 130^5 + 24^8 + 10^10` | 157,204,614,176 | 11:28:37 |
| 1941 | `50924^2 + 31^6 + 7^8 + 4^9 = 1^16 + 3^20` | 3,486,784,402 | 09:33:02 |
| 2072a | `4676^2 + 2127^3 + 1^12 + 4^18 = 6^14` | 78,364,164,096 | 09:33:43 |
| 2072b | `4676^2 + 2127^3 + 8^12 + 1^18 = 6^14` | 78,364,164,096 | 09:33:43 |
| 2447 | `2518322644^2 + 2811^5 + 369^7 + 24^11 + 5^20 = 5^27` | 7,450,580,596,923,828,125 | 11:52:57 |
| 16010 | `12^2 + 3^5 + 2^7 = 2^9 + 1^13 + 1^17 + 1^24` | 515 | 06:08:26 |
| 25674 | `147^4 + 3^13 + 2^14 + 3^19 + 2^24 = 831^3 + 2^8 + 4^15` | 1,647,598,271 | 09:32:17 |

## Table A. Batch 12 by number of terms

Batch 12 covers 275 selected cases with IDs from 4344 to 14383. Each row groups equations by the total number of powers on both sides. The last two columns count representations, including ties.

| Terms | Cases | Single power on right | Tied minima¹ | Minimizers | Further rows |
|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 1 | 1 | 4 | 0 |
| 6 | 47 | 29 | 10 | 64 | 10 |
| 7 | 102 | 40 | 10 | 118 | 34 |
| 8 | 107 | 35 | 15 | 131 | 55 |
| 9 | 17 | 5 | 3 | 21 | 10 |
| Total | 275 | 110 | 39 | 338 | 109 |

¹ Each case with several minimizers counts once in this column. Of the 275 cases in this batch, 39 have tied minima.

The minima in this batch range from 103,833,529,551 (case 8715) to 7,450,580,596,923,828,125 (cases 6821, 13964).

Of the 338 minimizers, 146 contain a base equal to 1. The minimum can change if every base must exceed 1.

### Scope of the tables

Case numbers follow the search dataset. A missing number carries no implication about solvability. The data files record 338 minimizers and 109 further representations in this batch. For each case, the last recorded value is the limit of our ranking claim. Local records for 2027-01-01.

[Related public records](related-values.csv) · [All 447 rows in this batch](batch-12.csv)

[minima.csv](minima.csv) · [followups.csv](followups.csv)

## Table A. Selected minimizers in batch 12

All minimizers are shown for each selected case. Letter suffixes distinguish tied representations. Local records for 2027-01-01.

| Case | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 4344 | `210380732^2 + 860^4 + 34^9 + 7^18 + 2^21 = 11^16 + 2^27` | 45,949,729,997,789,889 | 13:26:01 |
| 4352 | `18^11 + 5^14 + 4^16 + 1^20 = 7856129^2 + 10^9 + 9^13 + 4^17` | 64,278,808,562,154 | 13:30:17 |
| 4455 | `16762815^2 + 101^6 + 99^7 + 36^9 + 4^17 = 5^21` | 476,837,158,203,125 | 13:34:42 |
| 5443 | `131998144^2 + 522^6 + 12^10 + 23^12 + 8^15 + 2^16 + 2^17 = 5^24` | 59,604,644,775,390,625 | 13:58:05 |
| 6089 | `1341075^2 + 3934^3 + 6^16 = 9^12 + 4^21` | 4,680,476,047,585 | 14:24:04 |
| 6821 | `1880778781^2 + 5225^5 + 42^10 + 2^14 + 9^16 + 3^18 + 1^25 = 5^27` | 7,450,580,596,923,828,125 | 14:52:52 |
| 7267 | `2147^4 + 88^6 + 7^7 + 32^8 + 15^9 + 11^10 + 1^19 = 9^14` | 22,876,792,454,961 | 15:24:51 |
| 7720a | `1682604^2 + 122^6 + 12^10 + 5^20 + 2^31 = 1^9 + 6^18` | 101,559,956,668,417 | 15:44:35 |
| 7720b | `1682604^2 + 122^6 + 12^10 + 5^20 + 2^31 = 36^9 + 1^18` | 101,559,956,668,417 | 15:44:35 |
| 8715 | `312618^2 + 5^14 + 1^16 + 1^34 = 62^6 + 15^9 + 8^11` | 103,833,529,551 | 16:25:16 |
| 10863 | `2475788^2 + 34^6 + 2^21 + 2^25 = 7^9 + 19^10 + 2^16` | 6,131,106,676,944 | 16:55:13 |
| 14383 | `17588^3 + 154^6 + 7^7 + 9^12 + 5^18 + 2^19 = 4^9 + 9^14` | 22,876,792,717,105 | 18:51:23 |

## Table B. Successive values, cases 141–225

We repeat each minimum for comparison. Each rank refers to a distinct common value within the same case. Ties share a rank. Timestamps do not affect this ordering.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 141 / 1 | `2150^3 + 95^5 + 13^10 + 4^11 = 628^4 + 2^17` | 155,538,870,528 | 00:26:57 |
| 141 / 2 | `2631^3 + 176^5 + 5^10 + 8^11 = 650^4 + 4^17` | 195,686,119,184 | 00:26:57 |
| 142 / 1 | `42^4 + 5^7 + 4^13 + 3^17 = 584^3 + 8^6` | 199,438,848 | 00:26:59 |
| 142 / 2 | `318^4 + 9^7 + 4^13 + 2^17 = 2148^3 + 27^6` | 10,298,086,281 | 00:27:01 |
| 143 / 1 | `21^5 + 16^6 + 19^7 + 7^10 + 2^16 = 186^4 + 5^8` | 1,197,273,841 | 00:27:03 |
| 143 / 2 | `62^5 + 23^6 + 15^7 + 7^10 + 2^16 = 190^4 + 11^8` | 1,517,568,881 | 00:27:03 |
| 143 / 3 | `96^5 + 50^6 + 20^7 + 8^10 + 3^16 = 392^4 + 15^8` | 26,175,515,521 | 00:27:04 |
| 172 / 1 | `789^3 + 49^4 + 3^10 + 4^11 + 2^21 = 55^5` | 503,284,375 | 00:39:14 |
| 172 / 2 | `957^3 + 300^4 + 6^10 + 3^11 + 2^21 = 98^5` | 9,039,207,968 | 00:39:14 |
| 190 / 1 | `1386^2 + 28^5 + 2^9 = 9^7 + 3^15` | 19,131,876 | 00:39:22 |
| 190 / 2 | `112974^2 + 81^5 + 10^9 = 29^7 + 2^15` | 17,249,909,077 | 00:39:22 |
| 191 / 1 | `10472^2 + 4^11 + 2^18 = 20^6 + 7^9 + 5^10` | 114,119,232 | 00:39:22 |
| 191 / 2 | `145108^2 + 8^11 + 3^18 = 40^6 + 4^9 + 11^10` | 30,033,686,745 | 00:39:23 |
| 224 / 1 | `13124^2 + 3^7 + 5^9 + 4^12 + 2^17 = 24^6` | 191,102,976 | 00:54:35 |
| 224 / 2 | `25119^2 + 14^7 + 8^9 + 4^12 + 2^17 = 31^6` | 887,503,681 | 00:54:35 |
| 225 / 1 | `22204^2 + 7^9 + 3^10 + 4^12 + 2^19 = 56^5` | 550,731,776 | 00:54:38 |
| 225 / 2 | `29584^2 + 7^9 + 3^10 + 5^12 + 2^19 = 65^5` | 1,160,290,625 | 00:54:39 |

## Table B. Successive values, cases 267–272

Case 272 has two representations at its second distinct common value. Both have rank 2. The third value is not determined here.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 267 / 1 | `92^5 + 14^8 + 6^9 = 1990^3 + 13^7 + 4^11 + 3^17` | 8,076,681,984 | 00:55:00 |
| 267 / 2 | `83^5 + 18^8 + 6^9 = 1417^3 + 23^7 + 8^11 + 3^17` | 14,969,078,915 | 00:55:00 |
| 268 / 1 | `439^4 + 65^6 + 14^8 + 5^13 + 3^18 = 4872^3 + 2^19` | 115,644,187,136 | 00:55:00 |
| 268 / 2 | `406^4 + 67^6 + 24^8 + 5^13 + 2^18 = 6107^3 + 3^19` | 228,925,568,510 | 00:55:00 |
| 269 / 1 | `924^3 + 40^6 + 7^7 + 4^11 + 3^18 = 88^5 + 2^13` | 5,277,327,360 | 00:55:00 |
| 269 / 2 | `3376^3 + 53^6 + 24^7 + 9^11 + 2^18 = 157^5 + 5^13` | 96,609,695,682 | 00:55:00 |
| 270 / 1 | `90433^2 + 28^7 + 2^24 = 86^5 + 19^8` | 21,687,833,217 | 00:55:01 |
| 270 / 2 | `319461^2 + 25^7 + 2^24 = 161^5 + 3^8` | 108,175,623,362 | 00:55:01 |
| 271 / 1 | `5622^2 + 5^11 + 4^13 = 40^5 + 9^8 + 2^21` | 147,543,873 | 00:55:02 |
| 271 / 2 | `51105^2 + 4^11 + 3^13 = 35^5 + 15^8 + 2^21` | 2,617,509,652 | 00:55:02 |
| 271 / 3 | `26398^2 + 7^11 + 5^13 = 79^5 + 13^8 + 2^21` | 3,894,884,272 | 00:55:02 |
| 272 / 1 | `28^3 + 7^4 + 8^6 = 6^7 + 3^8` | 286,497 | 00:55:02 |
| 272 / 2 | `1368^3 + 47^4 + 2^6 = 8^7 + 15^8` | 2,564,987,777 | 00:55:03 |
| 272 / 2 | `868^3 + 209^4 + 12^6 = 8^7 + 15^8` | 2,564,987,777 | 00:55:03 |

## Table B. Successive values, cases 335–387

In case 336 all three values are fourth powers. Ordering the right-hand bases orders their common values.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 335 / 1 | `537^3 + 112^4 + 7^7 + 4^13 + 2^16 = 52^5` | 380,204,032 | 01:05:34 |
| 335 / 2 | `133^3 + 43^4 + 17^7 + 2^13 + 3^16 = 54^5` | 459,165,024 | 01:05:34 |
| 336 / 1 | `327^3 + 5^6 + 4^8 + 7^9 + 3^10 + 2^24 = 98^4` | 92,236,816 | 01:05:37 |
| 336 / 2 | `330^3 + 24^6 + 5^8 + 7^9 + 4^10 + 2^24 = 130^4` | 285,610,000 | 01:05:37 |
| 336 / 3 | `415^3 + 26^6 + 5^8 + 8^9 + 6^10 + 2^24 = 156^4` | 592,240,896 | 01:05:37 |
| 383 / 1 | `2479^2 + 69^3 + 2^18 = 5^9 + 3^14` | 6,736,094 | 01:05:55 |
| 383 / 2 | `1057^2 + 238^3 + 2^18 = 6^9 + 3^14` | 14,860,665 | 01:05:55 |
| 384 / 1 | `3376^2 + 12^5 + 3^8 = 15^6 + 2^18` | 11,652,769 | 01:05:55 |
| 384 / 2 | `15188^2 + 24^5 + 7^8 = 25^6 + 2^18` | 244,402,769 | 01:05:55 |
| 385 / 1 | `4072^2 + 8^8 + 4^12 = 7^9 + 5^10 + 2^14` | 50,135,616 | 01:05:56 |
| 385 / 2 | `6037^2 + 6^8 + 4^12 = 7^9 + 5^10 + 3^14` | 54,902,201 | 01:05:56 |
| 386 / 1 | `127^2 + 8^8 + 2^13 = 63^4 + 4^10` | 16,801,537 | 01:05:56 |
| 386 / 2 | `4753^2 + 10^8 + 2^13 = 105^4 + 4^10` | 122,599,201 | 01:05:56 |
| 387 / 1 | `25^6 + 5^7 + 2^8 + 3^16 = 319^3 + 48^5` | 287,265,727 | 01:05:57 |
| 387 / 2 | `10^6 + 20^7 + 13^8 + 2^16 = 545^3 + 72^5` | 2,096,796,257 | 01:05:59 |

## Table B. Successive values in batch 8

Each block starts with its minimum and includes all rows through its last listed value. Ties share a rank. Local records for 2027-01-01.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 444 / 1 | `35205^2 + 7^9 + 2^18 = 6^5 + 20^7` | 1,280,007,776 | 01:30:54 |
| 444 / 2 | `41469^2 + 9^9 + 3^18 = 11^5 + 22^7` | 2,494,518,939 | 01:30:54 |
| 444 / 3 | `54750^2 + 7^9 + 3^18 = 29^5 + 23^7` | 3,425,336,596 | 01:30:55 |
| 463 / 1 | `48^6 + 3^20 = 13764^2 + 353^4 + 2^19` | 15,717,374,865 | 01:31:02 |
| 463 / 2 | `57^6 + 3^20 = 129271^2 + 381^4 + 2^19` | 37,783,231,650 | 01:31:02 |
| 463 / 3 | `62^6 + 3^20 = 239561^2 + 232^4 + 2^19` | 60,287,019,985 | 01:31:02 |
| 485 / 1 | `17^6 + 2^33 = 72369^2 + 80^5 + 10^8` | 8,614,072,161 | 01:31:17 |
| 485 / 2 | `21^6 + 2^33 = 81491^2 + 72^5 + 10^8` | 8,675,700,713 | 01:31:17 |
| 485 / 3 | `27^6 + 2^33 = 94241^2 + 39^5 + 7^8` | 8,977,355,081 | 01:31:17 |
| 529 / 1 | `159^3 + 13^5 = 21^4 + 3^7 + 4^11` | 4,390,972 | 01:31:48 |
| 529 / 2 | `163^3 + 10^5 = 22^4 + 3^7 + 4^11` | 4,430,747 | 01:31:48 |
| 529 / 3 | `255^3 + 24^5 = 47^4 + 11^7 + 3^11` | 24,543,999 | 01:31:48 |
| 1394 / 1 | `651^2 + 14^6 + 2^27 = 516^3 + 3^14` | 142,171,065 | 01:38:10 |
| 1394 / 2 | `3060^2 + 10^6 + 2^27 = 519^3 + 3^14` | 144,581,328 | 01:38:10 |
| 1394 / 2 | `3212^2 + 6^6 + 2^27 = 519^3 + 3^14` | 144,581,328 | 01:38:10 |
| 1394 / 3 | `279^2 + 19^6 + 2^27 = 561^3 + 3^14` | 181,341,450 | 01:38:10 |

## Table B. Successive values in batch 9

Each block starts with its minimum and includes all rows through its last listed value. Ties share a rank. Local records for 2027-01-01.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 1797 / 1 | `34^5 + 12^6 + 10^8 + 6^11 + 2^14 + 2^18 + 2^23 + 1^26 = 151^4` | 519,885,601 | 01:43:07 |
| 1797 / 2 | `56^5 + 11^6 + 8^8 + 3^11 + 6^14 + 1^18 + 3^23 + 1^26 = 645^4` | 173,076,800,625 | 01:43:08 |
| 1805 / 1 | `1034^2 + 9^8 + 4^10 + 3^13 + 1^18 = 3^14 + 2^15 + 2^23 + 2^25` | 46,758,777 | 01:43:19 |
| 1805 / 2 | `117883^2 + 15^8 + 12^10 + 3^13 + 2^18 = 6^14 + 3^15 + 1^23 + 1^25` | 78,378,513,005 | 01:43:19 |
| 1805 / 3 | `329242^2 + 3^8 + 6^10 + 4^13 + 3^18 = 6^14 + 5^15 + 1^23 + 2^25` | 108,915,296,654 | 01:43:19 |
| 1805 / 4 | `301027^2 + 27^8 + 7^10 + 7^13 + 2^18 = 1^14 + 6^15 + 1^23 + 2^25` | 470,218,539,010 | 01:43:19 |
| 1805 / 5 | `358421^2 + 3^8 + 5^10 + 8^13 + 2^18 = 7^14 + 1^15 + 2^23 + 1^25` | 678,231,461,459 | 01:43:19 |
| 1808 / 1 | `11^7 + 3^12 + 1^31 = 4230^2 + 13^4 + 2^21` | 20,018,613 | 01:43:20 |
| 1808 / 2 | `16^7 + 5^12 + 2^31 = 51551^2 + 26^4 + 2^21` | 2,660,059,729 | 01:43:20 |
| 1808 / 3 | `18^7 + 7^12 + 2^31 = 13228^2 + 358^4 + 1^21` | 16,600,990,881 | 01:43:20 |
| 1808 / 4 | `25^7 + 9^12 + 2^31 = 484179^2 + 487^4 + 2^21` | 290,680,535,754 | 01:43:20 |
| 1808 / 5 | `16^7 + 11^12 + 1^31 = 1755951^2 + 485^4 + 2^21` | 3,138,696,812,178 | 01:43:20 |
| 1811 / 1 | `76^4 + 5^7 + 3^12 = 321^3 + 13^5 + 2^19` | 33,971,742 | 01:43:21 |
| 1811 / 2 | `72^4 + 12^7 + 2^12 = 213^3 + 35^5 + 2^19` | 62,709,760 | 01:43:21 |
| 1811 / 3 | `95^4 + 14^7 + 2^12 = 280^3 + 44^5 + 1^19` | 186,868,225 | 01:43:21 |
| 1811 / 4 | `74^4 + 12^7 + 5^12 = 668^3 + 26^5 + 1^19` | 309,959,009 | 01:43:21 |
| 1811 / 5 | `161^4 + 15^7 + 5^12 = 1028^3 + 1^5 + 2^19` | 1,086,898,241 | 01:43:21 |

## Table B. Successive values in batch 10

Each block starts with its minimum and includes all rows through its last listed value. Ties share a rank. Local records for 2027-01-01.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 6493 / 1 | `10820^2 + 1^17 + 1^20 + 1^22 = 22^6 + 2^10 + 3^13 + 2^21` | 117,072,403 | 03:10:17 |
| 6493 / 2 | `32801^2 + 2^17 + 2^20 + 2^22 = 14^6 + 8^10 + 2^13 + 1^21` | 1,081,279,553 | 03:10:17 |
| 6493 / 3 | `10325^2 + 2^17 + 3^20 + 2^22 = 39^6 + 5^10 + 4^13 + 2^21` | 3,597,715,402 | 03:10:17 |
| 6493 / 4 | `15082^2 + 5^17 + 3^20 + 1^22 = 66^6 + 15^10 + 7^13 + 3^21` | 766,653,704,251 | 03:10:17 |
| 6493 / 5 | `238391^2 + 5^17 + 3^20 + 3^22 = 50^6 + 14^10 + 8^13 + 2^21` | 854,637,566,016 | 03:10:17 |
| 6503 / 1 | `9697^2 + 117^4 + 2^11 + 2^12 + 2^20 = 7^10 + 1^17` | 282,475,250 | 03:10:27 |
| 6503 / 2 | `33962^2 + 18^4 + 5^11 + 3^12 + 1^20 = 8^10 + 3^17` | 1,202,881,987 | 03:10:27 |
| 6503 / 3 | `54201^2 + 153^4 + 2^11 + 2^12 + 2^20 = 9^10 + 1^17` | 3,486,784,402 | 03:10:27 |
| 6503 / 4 | `53640^2 + 36^4 + 6^11 + 5^12 + 2^20 = 9^10 + 2^17` | 3,486,915,473 | 03:10:27 |
| 6503 / 5 | `54055^2 + 290^4 + 4^11 + 2^12 + 2^20 = 10^10 + 1^17` | 10,000,000,001 | 03:10:27 |
| 6504 / 1 | `27749^2 + 11^8 + 7^10 + 3^13 + 1^18 + 1^22 = 10^9 + 4^14` | 1,268,435,456 | 03:10:28 |
| 6504 / 2 | `43852^2 + 15^8 + 5^10 + 5^13 + 3^18 + 1^22 = 4^9 + 5^14` | 6,103,777,769 | 03:10:28 |
| 6504 / 3 | `60237^2 + 17^8 + 1^10 + 1^13 + 2^18 + 1^22 = 13^9 + 2^14` | 10,604,515,757 | 03:10:28 |
| 6504 / 4 | `76458^2 + 16^8 + 5^10 + 4^13 + 3^18 + 2^22 = 13^9 + 3^14` | 10,609,282,342 | 03:10:28 |
| 6504 / 5 | `541941^2 + 17^8 + 9^10 + 7^13 + 2^18 + 1^22 = 19^9 + 6^14` | 401,051,861,875 | 03:10:28 |

## Table B. Successive values in batch 11

Each block starts with its minimum and includes all rows through its last listed value. Ties share a rank. Local records for 2027-01-01.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 2089 / 1 | `137091^2 + 4^9 + 2^12 + 1^13 + 4^16 = 19^8 + 5^14 + 2^21` | 23,089,175,818 | 09:33:45 |
| 2089 / 2 | `273360^2 + 11^9 + 4^12 + 5^13 + 3^16 = 2^8 + 6^14 + 1^21` | 78,364,164,353 | 09:33:45 |
| 2089 / 3 | `317165^2 + 17^9 + 3^12 + 4^13 + 3^16 = 26^8 + 3^14 + 3^21` | 219,292,200,748 | 09:33:45 |
| 2089 / 4 | `319959^2 + 16^9 + 9^12 + 6^13 + 3^16 = 28^8 + 6^14 + 3^21` | 466,626,515,635 | 09:33:45 |
| 2089 / 5 | `786593^2 + 9^9 + 2^12 + 7^13 + 3^16 = 21^8 + 7^14 + 2^21` | 716,048,029,362 | 09:33:45 |
| 2576 / 1 | `31571^2 + 10^7 + 7^11 + 6^12 = 12^9 + 2^13 + 2^20` | 5,160,837,120 | 09:36:18 |
| 2576 / 2 | `61599^2 + 26^7 + 1^11 + 2^12 = 13^9 + 5^13 + 2^20` | 11,826,251,074 | 09:36:18 |
| 2576 / 3 | `115256^2 + 15^7 + 6^11 + 5^12 = 10^9 + 6^13 + 2^20` | 14,061,742,592 | 09:36:18 |
| 2576 / 4 | `28841^2 + 22^7 + 8^11 + 6^12 = 13^9 + 3^13 + 3^20` | 14,092,878,097 | 09:36:18 |
| 2576 / 5 | `344254^2 + 13^7 + 3^11 + 4^12 = 17^9 + 3^13 + 2^20` | 118,590,519,396 | 09:36:18 |
| 2872 / 1 | `1767^3 + 73^5 + 40^6 + 26^8 + 12^10 + 1^19 = 2^20 + 3^24` | 282,430,585,057 | 09:37:32 |
| 2872 / 2 | `3709^3 + 116^5 + 77^6 + 16^8 + 5^10 + 3^19 = 3^20 + 3^24` | 285,916,320,882 | 09:37:32 |
| 2872 / 3 | `335^3 + 233^5 + 10^6 + 8^8 + 13^10 + 4^19 = 4^20 + 1^24` | 1,099,511,627,777 | 09:37:32 |
| 2872 / 4 | `8622^3 + 42^5 + 78^6 + 28^8 + 13^10 + 2^19 = 4^20 + 3^24` | 1,381,941,164,257 | 09:37:32 |
| 2872 / 5 | `33668^3 + 426^5 + 187^6 + 6^8 + 13^10 + 4^19 = 5^20 + 1^24` | 95,367,431,640,626 | 09:37:31 |

## Table B. Successive values in batch 12

Each block starts with its minimum and includes all rows through its last listed value. Ties share a rank. Local records for 2027-01-01.

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 4352 / 1 | `18^11 + 5^14 + 4^16 + 1^20 = 7856129^2 + 10^9 + 9^13 + 4^17` | 64,278,808,562,154 | 13:30:17 |
| 4352 / 2 | `7^11 + 9^14 + 7^16 + 5^20 = 3049845^2 + 32^9 + 12^13 + 1^17` | 151,479,131,991,930 | 13:30:17 |
| 9502 / 1 | `14244317^2 + 48^8 + 19^9 + 3^11 + 8^13 + 7^14 = 7^17 + 1^22` | 232,630,513,987,208 | 16:35:12 |
| 9502 / 2 | `6733630^2 + 15^8 + 1^9 + 20^11 + 1^13 + 6^14 = 7^17 + 4^22` | 250,222,700,031,623 | 16:35:13 |
| 9502 / 3 | `14012545^2 + 82^8 + 22^9 + 10^11 + 10^13 + 4^14 = 8^17 + 1^22` | 2,251,799,813,685,249 | 16:35:12 |
| 9502 / 3 | `28144637^2 + 11^8 + 48^9 + 7^11 + 12^13 + 6^14 = 8^17 + 1^22` | 2,251,799,813,685,249 | 16:35:12 |
| 9502 / 4 | `36770691^2 + 74^8 + 10^9 + 7^11 + 8^13 + 3^14 = 8^17 + 3^22` | 2,251,831,194,744,857 | 16:35:12 |
| 13927 / 1 | `120^7 + 30^10 + 5^14 + 4^20 = 27147053^2 + 12^13 + 6^18 + 4^21` | 949,913,695,143,401 | 17:58:21 |
| 13927 / 2 | `103^7 + 33^10 + 11^14 + 3^20 = 10150418^2 + 13^13 + 7^18 + 2^21` | 2,034,319,692,174,578 | 17:58:21 |
| 13927 / 3 | `28^7 + 35^10 + 3^14 + 4^20 = 51424259^2 + 12^13 + 5^18 + 4^21` | 2,759,660,362,854,882 | 17:58:23 |
| 13927 / 4 | `57^7 + 12^10 + 5^14 + 6^20 = 45052799^2 + 6^13 + 7^18 + 2^21` | 3,658,181,358,436,018 | 17:58:22 |
| 13927 / 5 | `215^7 + 29^10 + 7^14 + 4^20 = 146442353^2 + 12^13 + 6^18 + 4^21` | 21,658,313,960,735,201 | 17:58:19 |

## Table B. All primitive solutions in case 2389 through $y=8500$

The ten exponent assignments give eight distinct common values. Three representations share rank 7. All rows were recorded on 1 January 2027 (UTC+8).

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 2389 / 1 | `1525634^2 + 3^7 + 7^12 + 2^24 + 1^36 = 1237^4` | 2,341,417,168,561 | 19:02:40 |
| 2389 / 2 | `13584199^2 + 12^7 + 10^12 + 2^24 + 2^36 = 3691^4` | 185,599,234,557,361 | 19:02:40 |
| 2389 / 3 | `16785408^2 + 4^7 + 4^12 + 2^24 + 1^36 = 4097^4` | 281,749,955,297,281 | 19:02:40 |
| 2389 / 4 | `7484945^2 + 117^7 + 15^12 + 1^24 + 1^36 = 4695^4` | 485,894,951,150,625 | 19:02:40 |
| 2389 / 5 | `14656899^2 + 23^7 + 12^12 + 4^24 + 1^36 = 4741^4` | 505,219,170,280,561 | 19:02:40 |
| 2389 / 6 | `24421808^2 + 79^7 + 8^12 + 3^24 + 2^36 = 4982^4` | 616,048,483,464,976 | 19:02:40 |
| 2389 / 7 | `30621216^2 + 58^7 + 1^12 + 2^24 + 2^36 = 5537^4` | 939,935,589,740,161 | 19:02:40 |
| 2389 / 7 | `30621216^2 + 58^7 + 4^12 + 1^24 + 2^36 = 5537^4` | 939,935,589,740,161 | 19:02:40 |
| 2389 / 7 | `30621216^2 + 58^7 + 8^12 + 2^24 + 1^36 = 5537^4` | 939,935,589,740,161 | 19:02:40 |
| 2389 / 8 | `9354052^2 + 144^7 + 11^12 + 2^24 + 2^36 = 6089^4` | 1,374,623,917,998,241 | 19:02:40 |

At $y=5537$, the powers with exponents 12, 24 and 36 give $1,2^{24},2^{36}$ in three different orders. All three rows therefore count as a single pair of multisets of evaluated powers.

## Table B. Batch 13, cases 14443–14679

Each rank refers to a distinct common value within a case. Ties share a rank. Recorded on 1 January 2027 (UTC+8).

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 14443 / 1 | `2032947088^2 + 850^6 + 227^7 + 17^15 + 11^16 + 4^25 = 5^27` | 7,450,580,596,923,828,125 | 18:53:19 |
| 14487 / 1 | `114752^2 + 44^6 + 7^12 + 7^14 + 5^15 + 2^21 + 1^23 = 12^11` | 743,008,370,688 | 18:58:19 |
| 14504 / 1 | `4003751^2 + 96^6 + 19^8 + 7^13 + 2^24 = 5^10 + 6^17` | 16,926,669,210,361 | 18:58:21 |
| 14504 / 2 | `5137889^2 + 75^6 + 4^8 + 5^13 + 1^24 = 22^10 + 4^17` | 26,577,102,660,608 | 18:58:21 |
| 14504 / 3 | `2588523^2 + 173^6 + 12^8 + 7^13 + 2^24 = 21^10 + 6^17` | 33,606,540,422,937 | 18:58:21 |
| 14550 / 1 | `572958^2 + 686^4 + 8^13 + 3^15 + 1^30 = 32^8` | 1,099,511,627,776 | 18:58:26 |
| 14607 / 1 | `147157678^2 + 27^9 + 15^13 + 9^14 + 1^19 = 24^11 + 20^12 + 4^27` | 23,632,079,652,651,008 | 19:10:31 |
| 14607 / 2 | `1092724735^2 + 48^9 + 6^13 + 12^14 + 2^19 = 44^11 + 6^12 + 1^27` | 1,196,683,883,467,182,081 | 19:05:08 |
| 14607 / 3 | `2452987670^2 + 36^9 + 7^13 + 16^14 + 1^19 = 51^11 + 15^12 + 4^27` | 6,089,307,760,055,635,660 | 18:59:50 |
| 14608 / 1 | `14766^3 + 5555^4 + 288^6 + 24^10 + 10^12 + 14^13 = 5^22` | 2,384,185,791,015,625 | 19:12:26 |
| 14640 / 1 | `3534^3 + 55^7 + 14^9 + 1^18 + 2^22 = 108^6 + 6^11 + 2^15` | 1,587,237,152,768 | 19:12:27 |
| 14654 / 1 | `3732^3 + 18^7 + 2^10 + 10^11 + 2^14 + 1^18 = 12^6 + 5^16` | 152,590,876,609 | 19:12:27 |
| 14679 / 1 | `472370058^2 + 376^6 + 39^8 + 2^13 + 16^14 + 4^20 = 5^25` | 298,023,223,876,953,125 | 19:13:45 |

## Table B. Batch 13, cases 14705–14965

Each rank refers to a distinct common value within a case. Ties share a rank. Recorded on 1 January 2027 (UTC+8).

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 14705 / 1 | `1434396^2 + 100^6 + 15^8 + 6^14 + 2^20 + 2^23 = 11^12` | 3,138,428,376,721 | 19:14:27 |
| 14755 / 1 | `3841^4 + 41^7 + 8^12 + 6^15 + 4^19 + 1^31 = 60246^3 + 3^17` | 218,667,836,907,099 | 19:14:45 |
| 14780 / 1 | `11443240^2 + 13^10 + 1^14 + 2^24 + 2^25 = 54^7 + 15^12 + 3^18` | 131,085,650,521,098 | 19:14:50 |
| 14780 / 2 | `17347231^2 + 14^10 + 4^14 + 4^24 + 2^25 = 4^7 + 17^12 + 4^18` | 582,690,956,722,881 | 19:14:50 |
| 14797 / 1 | `2968694^2 + 22^9 + 8^16 + 6^18 + 5^20 = 410^5 + 5^21` | 488,422,778,303,125 | 19:15:06 |
| 14855 / 1 | `3581861^2 + 1192^4 + 9^10 + 13^11 + 3^24 = 6^17` | 16,926,659,444,736 | 19:15:55 |
| 14868 / 1 | `40041273^2 + 1114^5 + 17^11 + 13^13 + 4^18 + 1^23 = 6^20` | 3,656,158,440,062,976 | 19:16:01 |
| 14937 / 1 | `800692^2 + 18^9 + 13^12 + 2^17 + 2^24 = 170^6 + 1^18` | 24,137,569,000,001 | 19:30:54 |
| 14941 / 1 | `763773^2 + 4^6 + 1^13 + 2^16 + 5^18 = 3^9 + 4^21` | 4,398,046,530,787 | 19:30:56 |
| 14941 / 2 | `1589865^2 + 111^6 + 3^13 + 1^16 + 1^18 = 7^9 + 4^21` | 4,398,086,864,711 | 19:30:56 |
| 14961 / 1 | `1719073^2 + 96^6 + 22^8 + 2^17 + 5^19 + 3^21 = 9^14` | 22,876,792,454,961 | 19:31:04 |
| 14965 / 1 | `1626456^2 + 24^10 + 1^11 + 4^14 + 2^17 + 4^21 = 23^8 + 4^23` | 70,447,055,162,945 | 19:31:16 |
| 14965 / 2 | `7898112^2 + 20^10 + 5^11 + 4^14 + 3^17 + 1^21 = 35^8 + 4^23` | 72,620,619,568,289 | 19:31:16 |

## Table B. Batch 13, cases 15024–15434

Each rank refers to a distinct common value within a case. Ties share a rank. Recorded on 1 January 2027 (UTC+8).

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 15024 / 1 | `16530600^2 + 67^5 + 3^12 + 8^14 + 3^17 + 5^18 + 2^24 = 8^16` | 281,474,976,710,656 | 19:31:37 |
| 15024 / 1 | `6207864^2 + 365^5 + 7^12 + 1^14 + 7^17 + 5^18 + 1^24 = 8^16` | 281,474,976,710,656 | 19:31:37 |
| 15073 / 1 | `5102^4 + 30^6 + 27^10 + 12^13 + 6^18 = 102978^3 + 1^22` | 1,092,026,955,545,353 | 19:31:46 |
| 15171 / 1 | `3345^3 + 6^5 + 30^9 + 6^14 + 4^19 + 2^23 = 8^11 + 11^12 + 6^17` | 20,073,677,756,049 | 19:31:53 |
| 15300 / 1 | `2133963^2 + 77^6 + 4^15 + 2^33 = 249^5 + 5^18` | 4,771,884,141,874 | 19:32:19 |
| 15300 / 2 | `4798268^2 + 149^6 + 6^15 + 2^33 = 498^5 + 5^18` | 34,444,677,305,593 | 19:32:19 |
| 15395 / 1 | `20291911^2 + 2896^4 + 6^10 + 6^16 + 4^22 + 4^25 = 7^18` | 1,628,413,597,910,449 | 19:37:25 |
| 15401 / 1 | `8432274^2 + 1405^4 + 22^10 + 2^14 + 3^15 = 6^18` | 101,559,956,668,416 | 19:39:24 |
| 15434 / 1 | `408955^2 + 411^5 + 13^10 + 9^14 + 4^19 + 1^20 + 1^30 = 8^15` | 35,184,372,088,832 | 19:39:32 |
| 15434 / 1 | `5508590^2 + 327^5 + 5^10 + 4^14 + 3^19 + 4^20 + 1^30 = 8^15` | 35,184,372,088,832 | 19:39:32 |

## Table B. Batch 13, cases 15479–15732

Each rank refers to a distinct common value within a case. Ties share a rank. Recorded on 1 January 2027 (UTC+8).

| Case / Rank | Equation | Common value N | UTC+8 |
|---|---|---:|---:|
| 15479 / 1 | `5498574^2 + 118^6 + 4^13 + 5^14 + 3^21 + 3^24 = 7^16 + 2^17` | 33,232,930,700,673 | 19:39:42 |
| 15539 / 1 | `1029030^2 + 281^5 + 4^10 + 1^11 + 3^21 = 5^12 + 6^16` | 2,821,354,048,081 | 19:39:50 |
| 15539 / 2 | `1701065^2 + 188^5 + 10^10 + 2^11 + 1^21 = 11^12 + 3^16` | 3,138,471,423,442 | 19:39:50 |
| 15539 / 3 | `2640416^2 + 412^5 + 11^10 + 9^11 + 4^21 = 13^12 + 3^16` | 23,298,128,169,202 | 19:39:50 |
| 15577 / 1 | `71390592^2 + 7^11 + 3^14 + 8^16 = 5438^4 + 4^26` | 5,378,093,584,930,832 | 19:43:02 |
| 15577 / 2 | `130014077^2 + 34^11 + 14^14 + 13^16 = 29561^4 + 3^26` | 763,621,119,864,932,170 | 19:42:49 |
| 15589 / 1 | `97618839^2 + 437^5 + 29^8 + 3^32 = 2^16 + 7^19 + 1^21` | 11,398,895,185,438,680 | 19:43:19 |
| 15703 / 1 | `2372822^2 + 7^7 + 18^9 + 3^13 + 6^16 + 1^30 = 15^11` | 8,649,755,859,375 | 19:43:54 |
| 15706 / 1 | `3370478^2 + 1479^4 + 51^7 + 8^13 = 2^19 + 4^22` | 17,592,186,568,704 | 19:44:18 |
| 15730 / 1 | `14846822^2 + 46^7 + 43^8 + 1^13 + 6^14 + 1^22 + 2^23 = 7^17` | 232,630,513,987,207 | 19:44:39 |
| 15732 / 1 | `21585840^2 + 97604^3 + 5^14 + 7^17 + 2^21 + 1^32 = 7^18` | 1,628,413,597,910,449 | 19:44:44 |
| 15732 / 1 | `3969834^2 + 117143^3 + 4^14 + 5^17 + 4^21 + 1^32 = 7^18` | 1,628,413,597,910,449 | 19:44:44 |
| 15732 / 1 | `40295166^2 + 6760^3 + 5^14 + 3^17 + 4^21 + 1^32 = 7^18` | 1,628,413,597,910,449 | 19:44:45 |

## Table C. Ranks 4–19 across all cases

The final section gives ranks 1–3. Each row counts only cases for which that rank is listed. The last column counts cases with more than one representation at the indicated value.

| Rank | Cases | Representations | Cases with ties |
|---:|---:|---:|---:|
| 4 | 6,141 | 6,469 | 281 |
| 5 | 4,629 | 4,821 | 178 |
| 6 | 3,549 | 3,722 | 155 |
| 7 | 2,768 | 2,876 | 100 |
| 8 | 2,190 | 2,269 | 75 |
| 9 | 1,759 | 1,818 | 57 |
| 10 | 1,422 | 1,460 | 38 |
| 11 | 1,121 | 1,158 | 36 |
| 12 | 899 | 937 | 29 |
| 13 | 714 | 733 | 19 |
| 14 | 566 | 580 | 14 |
| 15 | 436 | 455 | 17 |
| 16 | 367 | 375 | 8 |
| 17 | 297 | 305 | 8 |
| 18 | 253 | 257 | 4 |
| 19 | 204 | 213 | 9 |

## Table C. Ranks 20–35 across all cases

The final section gives ranks 1–3. Each row counts only cases for which that rank is listed. The last column counts cases with more than one representation at the indicated value.

| Rank | Cases | Representations | Cases with ties |
|---:|---:|---:|---:|
| 20 | 161 | 161 | 0 |
| 21 | 127 | 131 | 4 |
| 22 | 104 | 108 | 2 |
| 23 | 81 | 84 | 2 |
| 24 | 64 | 65 | 1 |
| 25 | 49 | 49 | 0 |
| 26 | 36 | 38 | 2 |
| 27 | 30 | 30 | 0 |
| 28 | 19 | 20 | 1 |
| 29 | 15 | 15 | 0 |
| 30 | 14 | 14 | 0 |
| 31 | 12 | 14 | 2 |
| 32 | 8 | 8 | 0 |
| 33 | 5 | 5 | 0 |
| 34 | 4 | 4 | 0 |
| 35 | 3 | 3 | 0 |

## Table C. Ranks 36–51 across all cases

The final section gives ranks 1–3. Each row counts only cases for which that rank is listed. The last column counts cases with more than one representation at the indicated value.

| Rank | Cases | Representations | Cases with ties |
|---:|---:|---:|---:|
| 36 | 3 | 3 | 0 |
| 37 | 3 | 3 | 0 |
| 38 | 2 | 2 | 0 |
| 39 | 2 | 2 | 0 |
| 40 | 1 | 1 | 0 |
| 41 | 1 | 1 | 0 |
| 42 | 1 | 1 | 0 |
| 43 | 1 | 1 | 0 |
| 44 | 1 | 1 | 0 |
| 45 | 1 | 1 | 0 |
| 46 | 1 | 1 | 0 |
| 47 | 1 | 1 | 0 |
| 48 | 1 | 1 | 0 |
| 49 | 1 | 1 | 0 |
| 50 | 1 | 1 | 0 |
| 51 | 1 | 1 | 0 |

## Table C. Ranks 52–66 across all cases

The final section gives ranks 1–3. Each row counts only cases for which that rank is listed. The last column counts cases with more than one representation at the indicated value.

| Rank | Cases | Representations | Cases with ties |
|---:|---:|---:|---:|
| 52 | 1 | 1 | 0 |
| 53 | 1 | 1 | 0 |
| 54 | 1 | 1 | 0 |
| 55 | 1 | 1 | 0 |
| 56 | 1 | 1 | 0 |
| 57 | 1 | 1 | 0 |
| 58 | 1 | 1 | 0 |
| 59 | 1 | 1 | 0 |
| 60 | 1 | 1 | 0 |
| 61 | 1 | 1 | 0 |
| 62 | 1 | 1 | 0 |
| 63 | 1 | 1 | 0 |
| 64 | 1 | 1 | 0 |
| 65 | 1 | 1 | 0 |
| 66 | 1 | 1 | 0 |

## 5. Checking the order of successive values

For the 12,563 cases with further representations, repeat the exhaustive check in Section 4 up to the last listed value in each case. Sort the distinct common values in increasing order, starting at rank 1. Rows at the same value share a rank. The comparison includes all ties and rules out missing intermediate values.

Ranks 4 and above appear in Table C.

| Rank | Cases | Representations | Cases with ties |
|---:|---:|---:|---:|
| 1 | 20,763 | 23,300 | 1,760 |
| 2 | 12,563 | 13,868 | 950 |
| 3 | 8,462 | 9,000 | 435 |

The two CSV files contain 75,402 representations, 53,391 distinct common values and 70,572 distinct unordered pairs of multisets of evaluated powers. The minimum repeated in each comparison in Table B is counted only once.

### Data and independent checks

For Python alone, keep both tables and both scripts together. Run `python verify_minima.py` and `python verify_followups.py`. The optional C++17 program checks both tables in one pass as described in Section 4.1.

[Minima](minima.csv) · [Other rows](followups.csv) · [Minima check](verify_minima.py) · [Ranks](verify_followups.py) · [C++17](verify_fast.cpp)

### Related collections

[Sum of unlike powers](https://sum-of-unlike-powers.jimdosite.com/) organizes examples by the fewest summands. [Equal Sums of Like Powers](https://powersums.jorisperrenet.com/) collects equalities with a common exponent. Our timestamps describe local computations in UTC+8. We make no claim of priority.
