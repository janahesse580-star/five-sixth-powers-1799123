# Primitive equalities between sums of powers

这里记录七组正整数幂和等式。每组都给出本机记录时间、精确验算和计算最小值。搜索允许同侧底数重复，忽略同侧排列，要求全部底数的最大公约数为 1。唯一性只针对各项最小值和注明的有限搜索范围。

The timestamps below refer to local search records. Each minimum is computational. Repetitions within a side are allowed, and permutations within a side count as one solution.

| 左侧 / Left | 右侧 / Right | 公共值 / Common value |
|---|---|---:|
| 五个六次方 | 一个立方 | 886027639993911220596013112920003 |
| 五个六次方 | 一个四次方 | 10477156291011763401818641 |
| 三个六次方 | 两个立方 | 3064403666 |
| 四个五次方 | 一个四次方 | 1208453376249856 |
| 九个七次方 | 一个五次方 | 8680701550707 |
| 六个六次方 | 四个八次方 | 316038498 |
| 五个六次方 | 四个八次方 | 2297284834 |

## Cube / 立方

Local search record / 本机命中时间　2026-12-31 19:21:48 (UTC+8)

```text
5572^6 + 23226^6 + 145341^6 + 148071^6 + 308739^6 = 96046694587^3
```

Both sides equal **886027639993911220596013112920003**. The five bases on the left are distinct positive integers with greatest common divisor 1. This gives a primitive solution of $a^6+b^6+c^6+d^6+e^6=y^3$.

两边的值均为 **886027639993911220596013112920003**。左侧五个底数均为正整数，互不相同，最大公约数为 1。因此，五个正整数的六次方之和可以等于一个正整数的立方。

$$309914^2 < 96046694587 < 309915^2.$$

The cube root lies strictly between consecutive squares, so this common value cannot be a sixth power.

右侧的立方根介于两个相邻平方数之间，因此这个公共值不是完全六次方数。

### Exact check / 整数验算

```python
from math import gcd, isqrt

xs = (5572, 23226, 145341, 148071, 308739)
y = 96046694587
assert len(set(xs)) == 5 and min(xs) > 0 and gcd(*xs) == 1
assert sum(x**6 for x in xs) == y**3 == 886027639993911220596013112920003
assert isqrt(y)**2 < y < (isqrt(y) + 1)**2
```

### Computational minima for the cube / 立方的计算最小值

Let $E=\max_i x_i$. We searched $1\le E\le 323{,}000$ for positive integers satisfying $\sum_{i=1}^5 x_i^6=y^3$ and $\gcd(x_1,\ldots,x_5)=1$. Repetitions were allowed, and permutations counted as one solution. The search returned exactly the tuple above. It uniquely attains both minima up to permutation.

| Quantity / 比较量 | Minimum / 最小值 |
|---|---:|
| Right-hand base / 右侧底数 $y$ | **96,046,694,587** |
| Largest left-hand base / 左侧最大底数 $E$ | **308,739** |

记 $E$ 为左侧最大底数。我们穷举了 $1\le E\le 323{,}000$ 范围内的正整数本原解，允许底数重复，排列视为同一解。搜索只找到上面这一组。按计算结果，这组解唯一达到两个最小值，同时使公共值 $y^3$ 最小。

#### Why the search bound suffices / 为什么这个范围足够

Every term is positive, so $E^6 < y^3$ and hence $E^2 < y$. Any solution improving or tying the displayed value of $y$ therefore satisfies

$$E^2 < y \le 96{,}046{,}694{,}587 < 309{,}915^2,\qquad E\le 309{,}914.$$

The search covers this entire range as well as every possible improvement or tie for $E$. Further solutions at greater heights remain possible.

其余四项均为正，所以 $E^2<y$。任何能改进或追平表中 $y$ 的解都满足 $E\le 309{,}914$。搜索已覆盖这个范围，也覆盖所有能改进或追平 $E$ 的解。更高处是否还有其他本原解仍未确定。

#### Search and checks / 搜索与复核

A sixth power is 0 or 1 modulo 7 and modulo 9. Primitivity and the cubic residues force exactly one of the five bases to be a unit modulo 7 and exactly one to be a unit modulo 3. These positions can coincide. The search uses both cases, with exact integer checks of the equation and the gcd.

We independently rechecked $E\le500$ by pairing sums. For $501\le E\le323{,}000$, all 149 completed intervals matched the log. We checked 49,152 packet identifiers and the restart records, independently recounted the outer candidates for $258{,}489\le E\le323{,}000$, and reproduced the hit with two solver versions. These checks do not constitute a second exhaustive search of the full range.

模 7 和模 9 下，六次幂只能取 0 或 1。由本原性和立方余数可知，五个底数中恰有一个不被 7 整除，恰有一个不被 3 整除。搜索覆盖两个位置重合与分离的情形，并以整数运算核验等式和最大公约数。

我们用配对求和独立复算了 $E\le500$ 的部分。其后直至 323,000 的 149 个完成区间均与日志一致。另核对了 49,152 个工作包编号及续算记录，独立重算了 $258{,}489\le E\le323{,}000$ 的外层候选次数，并用两个版本重现了命中。没有对全范围进行第二次独立穷举。

## Fourth power / 四次方

Local search record / 本机命中时间　2026-12-31 07:10:04 (UTC+8)

```text
914^6 + 2297^6 + 9944^6 + 12096^6 + 13618^6 = 1799123^4
```

The fourth power of the prime 1799123 is **10477156291011763401818641**. The identity above gives a primitive solution to the Diophantine equation $a^6+b^6+c^6+d^6+e^6=p^4$. The five positive integers on the left are distinct and have greatest common divisor 1.

素数 1799123 的四次方等于 **10477156291011763401818641**，也等于五个互异正整数的六次方之和。这五个底数的最大公约数为 1，因此上式是该丢番图方程的一组本原解。

### Computational minima for the fourth power / 四次方的计算最小值

Consider $x_1^6+x_2^6+x_3^6+x_4^6+x_5^6=y^4$ in **positive integers**, with $\gcd(x_1,x_2,x_3,x_4,x_5)=1$. Repeated bases are allowed, and permutations count as one solution. The search includes composite values of $y$.

An exhaustive search over $1\le y\le 2{,}376{,}361$ found exactly one primitive solution up to permutation, the one above. It uniquely attains both minima.

| Quantity / 比较量 | Minimum / 最小值 |
|---|---:|
| Right-hand base / 右侧底数 $y$ | **1,799,123** |
| Largest left-hand base / 左侧最大底数 $\max_i x_i$ | **13,618** |

在正整数范围内，要求左侧五数的最大公约数为 1，允许重复，排列视为同一解。右侧底数 $y$ 可以是合数。对 $1\le y\le 2{,}376{,}361$ 的穷举只找到上方这一组本原解。因此它使 $y$ 及公共值 $y^4$ 最小，也唯一达到左侧最大底数的最小值。

#### Why the search bound suffices / 为什么这个范围足够

If every left-hand base is at most 13,618, then

$$y^4 \le 5\cdot 13618^6 < 2376362^4.$$

Thus $y\le 2{,}376{,}361$. The search therefore includes every possible improvement **and every tie** for the largest left-hand base. The result leaves open whether further primitive solutions exist at greater heights.

只要左侧五个底数都不超过 13,618，上式就给出 $y\le 2{,}376{,}361$。所以即使某组解的 $y$ 更大，只要它能改进或追平左侧最小纪录，也已包含在搜索范围内。更高处是否还有其他本原解仍未确定。

#### Search and checks / 搜索与复核

1. Sixth powers modulo 8, 9 and 7 are each 0 or 1. If 2, 3 or 7 divides $y$, all five bases must share that factor, contradicting primitivity. For odd $y$, reduction modulo 8 forces exactly one odd left-hand base $u$. Enumerate all such $u$ with $u^6<y^4$ and $u^6\equiv y^4\pmod{64}$.
2. Represent $(y^4-u^6)/64$ as a sum of four positive sixth powers in nondecreasing order. For a residual sum $R$ of $k$ terms, enumerate the largest remaining base $z$ subject to $\lceil R/k\rceil\le z^6\le R-(k-1)$ and the preceding upper bound. Modular tests discard impossible remainders. Verify the last term, the original equation and the gcd by exact integer arithmetic.
3. The original search covered the entire interval. The audit independently recomputed $1\le y\le 1000$ using pair sums. From 1,001 through the block ending at 2,376,364, all 179,578 consecutive blocks matched the stored records. Recomputing the number of candidate pairs $(y,u)$ after the initial filters, including $y^4\bmod 9\le 5$, gave 302,268,510 in total and matched each block. A separate verifier was tested on selected intervals, including the solution and the upper boundary.

模 8、9、7 的六次幂余数都只能为 0 或 1。由本原性可知 $y$ 与 42 互素，且左侧恰有一个奇数 $u$。其余四项的六次幂均可被 64 整除。枚举满足上述同余的 $u$，将其余四个底数各除以 2，按非降序穷举四项表示。每一步都保留相等项，最后用整数回代并检查最大公约数。

原搜索覆盖全段。复核时独立重算了前 1,000 个底数。其后的 179,578 个连续分块截至 2,376,364，原始日志与存档逐块吻合。独立重算初筛后的候选对 $(y,u)$ 共 302,268,510 个，各块计数均吻合。另一套验证程序仅对命中附近、上界等选定区间做了抽查。

## Three sixth powers equal two cubes / 三个六次方之和等于两个立方之和

Local search record / 本机结果记录时间　2026-12-31 20:07:26 (UTC+8)

```text
7^6 + 31^6 + 36^6 = 793^3 + 1369^3 = 3064403666
```

The common integer **3,064,403,666** has both representations. The bases on each side have gcd 1. No individual term cancels across the equality.

同一个整数 **3,064,403,666** 既是三个正整数的六次方之和，也是两个正整数的立方之和。左侧三个底数的最大公约数为 1，右侧两个底数的最大公约数也为 1。两边没有可约去的相等项。

Leon J. Lander listed (6.3.3.2) among the cases for which his 1990 paper did not give a numerical solution. See [Equal Sums of Unlike Powers, §6, p. 145](https://www.fq.math.ca/Scanned/28-2/lander.pdf#page=5). The four parameters denote the two exponents followed by the two term counts.

### Computational minima / 计算最小值

| Quantity / 比较量 | Minimum / 最小值 |
|---|---:|
| Common value / 公共值 | 3,064,403,666 |
| Largest sixth-power base / 六次方底数的最大值 | 36 |
| Largest cube base / 立方底数的最大值 | 1,369 |

Let $N$ denote the common value. Any improvement or tie for at least one of the three quantities satisfies

$$N \le \max(3064403666, 3\cdot36^6, 2\cdot1369^3)=6530347008.$$

An independent check enumerated all nondecreasing triples up to 43 and pairs up to 1,869, matching complete sums up to this bound. It retained all representations of the same sum. With overall gcd 1 and no equal terms across the two sides, only the displayed solution remained. It uniquely attains all three minima up to the stated permutations.

若左侧最大底数不超过 36，则公共值至多为 $3\cdot36^6$。若右侧最大底数不超过 1,369，则公共值至多为 $2\cdot1369^3$。因此上界已包括能改进或追平任一指标的全部解。独立复核枚举了底数至多为 43 的非降三元组和底数至多为 1,869 的非降二元组，保留同一公共值的全部表示。按整体本原、两侧无相等项的条件筛选，界内仅有上面这一组。

## A fourth power as a sum of four fifth powers / 一个四次方等于四个五次方之和

Local batch record / 本机批次写入时间　2026-12-31 19:55:32 (UTC+8)

```text
370^5 + 409^5 + 455^5 + 1032^5 = 5896^4 = 1208453376249856
```

The fourth power of 5,896 is the sum of the fifth powers of four distinct positive integers with gcd 1.

**5,896 的四次方**等于四个互异正整数的五次方之和。左侧四个底数的最大公约数为 1，公共值为 **1,208,453,376,249,856**。

### Computational minima / 计算最小值

| Quantity / 比较量 | Minimum / 最小值 |
|---|---:|
| Fourth-power base / 右侧四次方的底数 | 5,896 |
| Largest fifth-power base / 左侧最大底数 | 1,032 |
| Common value / 公共值 | 1,208,453,376,249,856 |

Write $E$ for the largest base on the left and $y$ for the base on the right. Positivity gives $E^5 < y^4 \le 4E^5$. Thus $y \le 5896$ implies $E \le 1038$, while $E \le 1032$ implies $y \le 8272$. The rectangle $E \le 1038$, $y \le 8272$ covers every improvement or tie. An independent pair-sum search in this rectangle found exactly one primitive solution up to permutation, attaining all three minima.

记左侧最大底数为 $E$，右侧底数为 $y$。由于各项均为正，若 $y\le5896$，则 $E\le1038$。若 $E\le1032$，则 $y\le8272$。这两种情形均落在上述矩形内。独立程序按两项五次方之和配对，保留所有同值组合，以完整整数核验等式和最大公约数。矩形内仅有这一组本原解，唯一达到表中三项最小值。

### Exact checks for the two preceding identities / 上述两组等式的整数验算

```python
from math import gcd

a, b = (7, 31, 36), (793, 1369)
assert gcd(*a) == gcd(*b) == 1
assert sum(x**6 for x in a) == sum(y**3 for y in b) == 3064403666
assert not {x**6 for x in a}.intersection(y**3 for y in b)
assert max(3064403666, 3*36**6, 2*1369**3) == 6530347008
assert 43**6 < 6530347008 < 44**6
assert 1869**3 < 6530347008 < 1870**3

xs = (370, 409, 455, 1032)
assert gcd(*xs) == 1
assert sum(x**5 for x in xs) == 5896**4 == 1208453376249856
assert 1038**5 < 5896**4 < 1039**5
assert 8272**4 <= 4*1032**5 < 8273**4
```

## Three mixed-power minima / 三组混合幂和的计算最小值

All times below are on **2026-12-31 (UTC+8)**. The columns give the earliest retained local search hit and the later entry in the desktop application's main results database.

以下均为 **2026 年 12 月 31 日的北京时间**。两列时间分别取自本机现存的命中记录和桌面程序正式结果库。

| Case / 题型 | Earliest local record / 最早可核实命中 | Main database / 正式入库 |
|---|---|---|
| A · 九个七次方之和等于一个五次方 | 20:23:15 | 20:31:40 |
| B · 六个六次方之和等于四个八次方之和 | 20:30:03 | 20:31:41 |
| C · 五个六次方之和等于四个八次方之和 | 20:30:03 | 20:31:41 |

### A · Nine seventh powers equal a fifth power / 九个七次方之和等于一个五次方

```text
13^7 + 21^7 + 28^7 + 43^7 + 49^7 + 51^7 + 51^7 + 55^7 + 64^7 = 387^5 = 8680701550707
```

The base 51 occurs twice. The smaller right base 232 admits a representation whose ten bases have gcd 4.

底数 51 出现两次。本题的最小值针对本原解。右侧底数为 232 时也有一种表示，但它的十个底数的最大公约数为 4。

### B · Six sixth powers equal four eighth powers / 六个六次方之和等于四个八次方之和

```text
2^6 + 8^6 + 8^6 + 11^6 + 13^6 + 26^6 = 1^8 + 6^8 + 10^8 + 11^8 = 316038498
```

The base 8 occurs twice on the left. The two occurrences of 11 have different exponents. 左侧的底数 8 出现两次。两侧的底数 11 分别取六次方和八次方。

### C · Five sixth powers equal four eighth powers / 五个六次方之和等于四个八次方之和

```text
12^6 + 17^6 + 26^6 + 31^6 + 32^6 = 2^8 + 7^8 + 13^8 + 14^8 = 2297284834
```

All nine bases are distinct. The search also included repeated bases. 这组解的九个底数互不相同，搜索范围也包含底数重复的情况。

### Minima and bounds / 最小值与复核范围

For each equation let $N$ be the common value, $X$ the largest base on the left and $Y$ the largest base on the right. With positive bases, overall gcd 1 and permutations within each side ignored, the displayed solution uniquely attains **each** minimum in its row.

记 $N$ 为公共值，$X$、$Y$ 分别为左侧和右侧的最大底数。要求底数均为正整数，全部底数的最大公约数为 1，忽略同侧排列。每行的三个最小值都由对应等式唯一取得。这里的唯一性仅针对最小值。

| Case | Minimum $N$ | Minimum $X$ | Minimum $Y$ | Search bound $M$ / 公共值上界 | Base bounds / 底数上界 |
|---|---:|---:|---:|---:|---:|
| A | 8,680,701,550,707 | 64 | 387 | 39,582,418,599,936 | 87 / 524 |
| B | 316,038,498 | 26 | 11 | 1,853,494,656 | 35 / 14 |
| C | 2,297,284,834 | 32 | 14 | 5,903,156,224 | 42 / 16 |

For $m$ terms of exponent $p$ on the left and $k$ terms of exponent $q$ on the right, denote the proposed minima by $N_0,X_0,Y_0$. Any improvement or tie in at least one column has $N\le M=\max(mX_0^p,kY_0^q)$. If $N>N_0$ and $Y>Y_0$, only $X\le X_0$ can still qualify. The check below retains all representations of each partial sum. It finds exactly one primitive candidate per row even without filtering out equal proper subsums.

设左侧为 $m$ 个 $p$ 次方，右侧为 $k$ 个 $q$ 次方，候选最小值为 $N_0,X_0,Y_0$。若 $X\le X_0$，则 $N\le mX_0^p$。若 $Y\le Y_0$，则 $N\le kY_0^q$。这两个上界也都覆盖 $N_0$。因此表中的 $M$ 足以包含能改进或追平任一指标的全部解。若公共值和右侧最大底数都已超过候选值，只需检查左侧最大底数不超过 $X_0$ 的情况。下方程序保留同一部分和的全部表示。即使不剔除两侧有相等真子和的等式，每题也只有所列这一组本原解能达到上述比较条件。

The right-hand values also occur in the OEIS tables for [fifth powers, index 387](https://oeis.org/A000584/b000584.txt) and [sums of four positive eighth powers, indices 891 and 2180](https://oeis.org/A003382/b003382.txt). These tables list the values without the left-hand representations.

右侧对应的两个 OEIS 数表已收录这些公共值，表内未列出这里的左侧表示。

<details>
<summary>Reproduce the three minimum checks with Python 3.9+ / 用 Python 3.9 及以上版本复核三组最小值</summary>

```python
from bisect import bisect_left, bisect_right
from collections import defaultdict
from itertools import combinations_with_replacement as tuples
from math import gcd

def verify(a, p, b, q, n, limit, u, v):
    m, k = len(a), len(b)
    A, B = max(a), max(b)
    assert sum(x**p for x in a) == n == sum(y**q for y in b)
    assert gcd(*a, *b) == 1
    assert limit == max(m*A**p, k*B**q)
    assert u**p <= limit < (u+1)**p and v**q <= limit < (v+1)**q
    P = [x**p for x in range(u+1)]
    # Index the smallest d bases. The final m-d+1 bases are all >= x_d.
    d = 4 if m == 9 else 3
    h = bisect_right(P, (limit-d+1)//(m-d+1))
    table = defaultdict(list)
    for t in tuples(range(1, h), d):
        table[sum(P[i] for i in t)].append(t)

    def match(r, z, cap):
        if r == d:
            for t in table.get(z, ()):
                if t[-1] <= cap:
                    yield t
            return
        lo = bisect_left(P, (z+r-1)//r, 1, cap+1)
        hi = bisect_right(P, z-r+1, 1, cap+1)
        for x in range(lo, hi):
            for t in match(r-1, z-P[x], x):
                yield t+(x,)

    rivals = []
    for t in tuples(range(1, v+1), k):
        N = sum(y**q for y in t)
        if N > limit:
            continue
        cap = u if N <= n or t[-1] <= B else A
        for s in match(m, N, cap):
            if gcd(*s, *t) == 1:
                rivals.append((s, t))
    assert rivals == [(a, b)]

verify((13,21,28,43,49,51,51,55,64), 7, (387,), 5,
       8680701550707, 39582418599936, 87, 524)
verify((2,8,8,11,13,26), 6, (1,6,10,11), 8,
       316038498, 1853494656, 35, 14)
verify((12,17,26,31,32), 6, (2,7,13,14), 8,
       2297284834, 5903156224, 42, 16)
```

</details>
