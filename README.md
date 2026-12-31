# A cube and a fourth power as sums of five sixth powers

下面分别给出立方与四次方的本原解。每组等式的左侧都是五个互异正整数的六次方之和。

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
