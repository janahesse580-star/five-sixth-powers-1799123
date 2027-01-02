# 整数幂和方程数据库 · Mixed Power Sums

给定等号两边每一项的指数，怎样找到使两边相等的正整数？这个数据库按方程收录 **21,165 种题型、76,229 组本原表示**，列出最小公共值、达到它的底数组合和已核验的后续解。

**[按方程检索](catalog/README.md)** · [本期 219 道题](papers/primitive-minima/batch-15.csv) · [中文论文](papers/primitive-minima/README.md) · [English paper](papers/primitive-minima/README.en.md) · [复算](#verification)

**Looking for a known solution?** Search 21,165 Diophantine equations by the exponents on each side. The catalogue gives primitive positive integer solutions, computational minima and ties. It covers sums of like and unlike powers, including equations with sums on both sides. [Browse equations](catalog/README.md) · [Data and code](papers/primitive-minima/) · [Worked examples](RECORDS.md#examples)

## 用方程查找记录 · Find an equation

例如，给定 $a^2+b^{12}+c^{23}=d^3+e^9$，要找满足条件的最小公共值。按指数 **`2,12,23 = 3,9`** 查到 [第 1879 题](catalog/018.md#1879)，它的最小解为

$$42678^2+4^{12}+3^{23}=4495^3+12^9=95\,981\,367\,727.$$

| 想查什么 · Example | 可复制的指数 · Exponents | 结果 · Record |
|---|---|---|
| 两边都是和 · Sums on both sides | `2,12,23 = 3,9` | [第 1879 题](catalog/018.md#1879) |
| 五个六次幂等于一个立方 · Five sixth powers equal a cube | `6,6,6,6,6 = 3` | [右底 96046694587](catalog/early.md#e2) |
| 五个六次幂等于一个四次方 · Five sixth powers equal a fourth power | `6,6,6,6,6 = 4` | [右底 1799123](catalog/early.md#e3) |
| 多个底数组合并列最小 · Seven ties | `2,4,6,15,18 = 26` | [第 24461 题 · 7 组](catalog/244.md#24461) |
| 连续七个不同公共值 · Seven successive values | `5,6,14,24 = 3,8,15,16` | [第 23754 题 · 7 个次序](catalog/237.md#23754) |

可以在 GitHub 代码搜索中用引号查找指数串、等式片段或完整公共值。直接浏览[按题号分卷的索引](catalog/README.md)不依赖搜索引擎是否收录。查不到一题只表示当前索引没有该记录。

In GitHub code search, try `"2,12,23 = 3,9"` or `"95981367727"`. Use the catalogue for direct lookup. The search is selective. Absence from the tables does not imply nonexistence.

## 论文和数据 · Papers and data

### 1. 混合幂和的最小公共值 · Least common values of mixed power sums

固定两列指数，比较 $\sum a_i^{p_i}=\sum b_j^{q_j}=N$ 的公共值 $N$。本篇覆盖 **21,072** 种各项指数互异的方程，其中 **1,791** 种有并列最小解。已知候选上界 $M$ 后，每个指数 $e$ 对应的底数都至多为 $\lfloor M^{1/e}\rfloor$。在这个有限范围内从 1 复算，即可排除更小值，并检查所有并列解。

For 21,072 fixed pairs of exponent lists, the paper determines the least common value under the conditions below. The verification enumerates every eligible representation through the last reported value of each case. A rank counts distinct values within one equation. All assignments at the same value share that rank.

| 资料 · Resource | 收录内容 · Contents |
|---|---|
| [中文全文](papers/primitive-minima/README.md) · [中文 PDF](papers/primitive-minima/primitive-minima.pdf) | 定义、有限枚举证明、实例和附表 |
| [English text](papers/primitive-minima/README.en.md) · [English PDF](papers/primitive-minima/primitive-minima-en.pdf) | Definitions, proof of the finite bounds, examples and tables |
| [minima.csv](papers/primitive-minima/minima.csv) | 23,658 组最小表示，含全部并列 · All minimizers |
| [followups.csv](papers/primitive-minima/followups.csv) | 12,625 题的 52,199 组后续表示 · Subsequent ranks |
| [早期方程](catalog/early.md) · [收录记录](RECORDS.md) | 另有 93 种题型、372 组本原表示 · Earlier cases and worked proofs |

### 2. 六次幂和等于五次幂 · Divisibility-minimal solutions

一个解有公因数，逐项取约数后却可能无法得到更小的正整数解。第二篇研究 $x_1^6+\cdots+x_k^6=y^5$。允许重复底数时，五项和十八项的最小右底分别是 3125 和 9。一个右底为 144 的十八项解有两个不同的约分终点，右底为 16 和 72。论文还给出无穷多组公因数为 2 的十八项整除极小解。

The second paper distinguishes a least value from a solution that cannot be reduced by taking divisors term by term. It gives an infinite family of divisibility-minimal solutions with gcd 2. Nonprimitive examples are counted separately.

[中文全文](papers/divisibility-minimal/README.md) · [中文 PDF](papers/divisibility-minimal/divisibility-minimal.pdf) · [English text](papers/divisibility-minimal/README.en.md) · [English PDF](papers/divisibility-minimal/divisibility-minimal-en.pdf) · [证明与程序](papers/divisibility-minimal/)

## Verification

将[第一篇的两张主表和验证脚本](papers/primitive-minima/)放在同一目录。用 Python 3.9 或更高版本，可单独复算一道题。第一个命令复核第 1879 题从 1 到所列最大公共值的全部解。

From `papers/primitive-minima/`, use Python 3.9+ to check one case, or compile the optional verifier with a compiler supporting 128-bit integers to check both tables.

```bash
python verify_followups.py --case 1879
```

```bash
g++ -O3 -std=c++17 verify_fast.cpp -o verify_fast
python verify_followups.py --native ./verify_fast
```

在 Windows 下把可执行文件名改为 `verify_fast.exe`。两种方法都不需要搜索程序或原数据库。[算法与边界](papers/primitive-minima/README.md) · [Verification methods](papers/primitive-minima/README.en.md)

## 计数与出处 · Scope and attribution

- 本原解要求全部正整数底数的最大公约数为 1，另要求两侧没有相等的非空真子和。允许 1 和重复底数。同侧同指数的项互换只计一次。
- 76,229 组表示按指数位置计数。把每一项实际算出、保留重复次数并合并左右换边后，共有 **71,389** 对不同的幂值多重集。
- [第十五批](papers/primitive-minima/batch-15.csv)新增 219 题、332 组表示，含 257 组最小表示和 75 组后续表示。[对照表](papers/primitive-minima/related-values-15.csv)逐条标明相同总值或相同一侧的公开记录。
- 时间均为本机记录时间（UTC+8）。公开检索有范围限制，本库不主张发现优先权。[历次记录与来源](RECORDS.md)

All bases are positive, with overall gcd 1 and no equal nonempty proper subsums. Repetitions are allowed. After evaluating the terms and identifying side reversals, the 76,229 representations give 71,389 distinct pairs of multisets. [Batch 15](papers/primitive-minima/batch-15.csv) includes [related records](papers/primitive-minima/related-values-15.csv). Timestamps document local computations in UTC+8. No claim of priority is made.

**检索词 · Keywords**　丢番图方程、整数幂和、异次幂和、等幂和、本原解、最小公共值、整除极小解 · Diophantine equations, equal sums of powers, mixed power sums, sums of unlike powers, primitive solutions, computational number theory, divisibility-minimal solutions.
