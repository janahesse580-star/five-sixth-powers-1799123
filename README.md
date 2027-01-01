# 整数幂和方程 · 本原解与整除极小解

这份研究从一个四次方的表示开始。

$$914^6+2297^6+9944^6+12096^6+13618^6=1799123^4.$$

后来，研究范围扩展到两侧各有若干项、各项指数可以不同的幂和方程。这里把两个问题分开研究。第一篇问公共值最小能到多少，第二篇问含有公因数的解在什么条件下还能继续约分。

## 研究稿 · Research papers

| 题目 | 中文 | English |
|---|---|---|
| 20,853 类混合幂和的最小公共值 · Least Common Values for 20,853 Pairs of Mixed Power Sums | [全文](papers/primitive-minima/README.md) · [PDF](papers/primitive-minima/primitive-minima.pdf) | [Text](papers/primitive-minima/README.en.md) · [PDF](papers/primitive-minima/primitive-minima-en.pdf) |
| 六次幂和等于五次幂的整除极小解 · Divisibility-Minimal Solutions for Sums of Sixth Powers Equal to a Fifth Power | [全文](papers/divisibility-minimal/README.md) · [PDF](papers/divisibility-minimal/divisibility-minimal.pdf) | [Text](papers/divisibility-minimal/README.en.md) · [PDF](papers/divisibility-minimal/divisibility-minimal-en.pdf) |

**[本原解数表与复算程序](papers/primitive-minima/)**　第一篇收录 20,853 题（原编号 90 至 25674），给出 23,401 组最小表示，另列出 12,580 道题中紧随其后的 52,124 组表示。共有 1,766 题的最小值有并列解。第 107、332、333、334 题各有两组并列最小表示，第 272 题第二小值也有两组并列。

**[整除极小解的证明与程序](papers/divisibility-minimal/)**　第二篇确定五项与十八项情形的最小右端底数，证明有一组十八项解的右底数为 144，逐项取约数恰能得到两个更小的解，右底数分别为 16 和 72，三组解的最大公约数均为 2，并构造公因数为 2 的十八项整除极小解无穷族。这些非本原解单独收录。

This collection began with a fourth power written as a sum of five sixth powers. The first paper determines the least common values in 20,853 mixed power-sum equations, under primitivity and indecomposability. Its [data and code](papers/primitive-minima/) cover 23,401 minimizing representations and 52,124 subsequent representations in 12,580 cases.

The second paper studies sums of positive sixth powers equal to a fifth power. It determines the least right-hand bases for five and eighteen terms, proves that an eighteen-term solution with right-hand base 144 has exactly two strict predecessors with right-hand bases 16 and 72 (all three have gcd 2), and constructs infinitely many divisibility-minimal eighteen-term solutions with gcd 2. Its [verification scripts](papers/divisibility-minimal/) accompany the proofs. Nonprimitive examples are excluded from the primitive counts below.

中英文共用数表和验证程序。时间均为本机记录时间，不据此主张发现优先权。

Both languages use the same datasets and verification scripts. Timestamps record local computations in UTC+8. No claim of priority is made.

## Primitive equalities

**75,897 组本原解 · 20,946 种题型**　[五个六次方之和](#five-sixth-powers) · [第十四批](#batch-14) · [第十三批](#batch-13) · [第 9185 题](#case-9185) · [第 2389 题](#case-2389) · [第十二批](#batch-12) · [第十一批](#batch-11) · [第十批](#batch-10) · [第九批](#batch-9) · [第八批](#batch-8) · [第七批](#batch-7) · [第六批](#batch-6) · [第五批](#batch-5) · [第四批](#batch-4) · [第三批](#batch-3) · [第二批](#batch-2) · [第一批最小值](#minima) · [第一批等式](#results) · [七组详例](#examples)

按指数位置计数。比较两侧幂值的多重集并合并左右换边后，合计 71,063 种。取正整数，允许底数重复。所有底数的最大公约数为 1，左右两侧没有相等的非空真子和。同侧、同指数的项互换视为同一组。表中最小值均由有限范围的整数穷举确定。时间为本机记录时间，统一采用北京时间（UTC+8）。

We count 75,897 primitive representations in 20,946 families by their exponent positions. Ignoring the order of the two multisets of evaluated powers gives 71,063 distinct pairs. Positive bases may repeat. Only permutations among terms with the same exponent on the same side are ignored. The overall gcd is one and there are no equal nonempty proper subsums across the two sides. Minima are computational. Times are local search records (UTC+8).

## Five sixth powers

### 五个正整数的六次方之和

$a^6+b^6+c^6+d^6+e^6=y^k$

| 右侧 | 左侧的五个底数 | 右侧底数 |
|---|---|---:|
| [立方](#cube--立方) | 5,572 · 23,226 · 145,341 · 148,071 · 308,739 | 96,046,694,587 |
| [四次方](#fourth-power--四次方) | 914 · 2,297 · 9,944 · 12,096 · 13,618 | 1,799,123 |

立方和四次方的验算及最小值证明见下方详例。

### 补录 · 七个六次方之和等于一个五次方

$$19^6+54^6+57^6+2\cdot68^6+85^6+90^6=259^5=1{,}165{,}463{,}885{,}299.$$

初筛日志保存于 **2026-12-31 19:58:52（UTC+8）**。该时间为批次文件写入时间。两项底数同为 68，全部底数的最大公约数为 1。

两套程序分别枚举 $1\le y\le327$，都只得到上面一组本原解。任何左侧最大底数不超过 90 的解都满足 $y^5\le 7\cdot90^6=3{,}720{,}087{,}000{,}000<327^5$。因此这组解同时唯一达到最小公共值、最小左侧最大底数 90 和最小右侧底数 259。

## Batch 14

### 第十四批 · 90 题的最小值和并列解

从正整数起点独立复算各题至所列的最后一个公共值，收录 101 组最小表示、17 组第二小表示、4 组第三小表示和 1 组第四小表示。六题有并列最小解。第 16540 题的五组并列解中有两组仅交换了两个幂值。本批 123 组底数对应 122 对不同的幂值多重集。

另有三题与旧表重复，已剔除。出处表列出 47 条对照。例如，[Perrenet 数表](https://powersums.jorisperrenet.com/) 中的五个五次幂之和与第 17540 题的七项之和均为 $729^5$。在所查范围内未见保留记录两侧均相同的更早等式，本文不主张发现优先权。时间为本机记录时间（UTC+8）。

[本批全部等式与排名](papers/primitive-minima/batch-14.csv) · [相近记录及出处](papers/primitive-minima/related-values-14.csv) · [第 4.8 节及附表 B](papers/primitive-minima/README.md)

### Minima and ties in 90 cases

Independent enumeration through the last reported value of each case confirms 101 minimizers and 17, four and one further representations at ranks two, three and four. Six cases have tied minima. Two of the five minimizers in case 16540 exchange two evaluated powers. The 123 rows give 122 distinct unordered pairs of multisets.

Three more cases duplicate earlier entries and were excluded. The comparison table gives 47 related records. For example, a sum of five fifth powers in the Perrenet catalogue and the seven terms in case 17540 both give $729^5$. No earlier complete match was identified for the retained pairs in the material checked. We make no claim of priority. Times are local computation records (UTC+8).

[Batch 14 with ranks and timestamps](papers/primitive-minima/batch-14.csv) · [Related values and sources](papers/primitive-minima/related-values-14.csv) · [Section 4.8 and Table B](papers/primitive-minima/README.en.md)

## Batch 13

### 第十三批 · 34 题的最小值和并列解

本批有 38 组最小表示、8 组第二小表示和 3 组第三小表示。第 15024、15434 题各有两组并列第一，第 15732 题有三组。49 组等式均已从正整数起点复算到各题所列的最后一个公共值。时间为本机记录时间（UTC+8）。

另有一题的两侧实际幂值均与旧记录相同，已剔除。本批另列 20 条相近记录。例如，[Perrenet 数表](https://powersums.jorisperrenet.com/) 中的等式与第 14550 题有相同的单项值 $256^5=32^8$，另一侧的分解不同。[OEIS A003392](https://oeis.org/A003392/b003392.txt) 第 4716 项与第 14961 题有相同的总值。公开检索不能证明发现优先权。

[本批全部等式与排名](papers/primitive-minima/batch-13.csv) · [相近记录及出处](papers/primitive-minima/related-values-13.csv) · [第 4.7 节及附表 B](papers/primitive-minima/README.md)

The 34 cases give 38 minimizers, eight second-ranked representations and three third-ranked representations. Cases 15024 and 15434 each have two minimizers. Case 15732 has three. Independent enumeration through the last reported value of each case confirms all 49 rows. Times are local computation records (UTC+8).

We excluded an additional case with a previously recorded pair of evaluated multisets. The comparison table gives 20 related records. For example, one catalogue entry has the same single power as case 14550, and OEIS A003392 lists the total of case 14961. No earlier complete match was identified in the sources consulted. We make no claim of priority.

[Batch 13 with ranks and timestamps](papers/primitive-minima/batch-13.csv) · [Related values and sources](papers/primitive-minima/related-values-13.csv) · [Section 4.7 and Table B](papers/primitive-minima/README.en.md)

## Case 9185

### 第 9185 题 · 原上界之后的第一个整数

$$2097151^2+32^4+2^{20}+2^{21}=1^{10}+8^{14}=4398046511105.$$

[最小性证明](papers/primitive-minima/README.md) · [Proof](papers/primitive-minima/README.en.md) · [独立复算 · Verify](papers/primitive-minima/verify_9185.py)

第 4.6 节证明这是该题唯一的最小正整数表示，且本原、不可拆分。本机于 2027-01-01 19:27:58（UTC+8）完成核查。[OEIS A062395](https://oeis.org/A062395) 已列出右端数值。本表另有四题使用同一对右端幂值，左侧分解各异。

Section 4.6 proves that this is the unique minimizing positive tuple for the specified exponents. It is primitive and indecomposable. The local check was recorded at 19:27:58 on 1 January 2027 (UTC+8). OEIS A062395 contains the total. Four other cases in our tables share the right-hand terms with different left-hand decompositions.

## Case 2389

### 第 2389 题 · 三种底数条件下的最小本原解

$$1525634^2+3^7+7^{12}+2^{24}+1^{36}=1237^4.$$

[本原解与证明](papers/primitive-minima/README.md) · [非本原整除极小解附录](papers/divisibility-minimal/mixed-2389.md) · [独立复算](papers/primitive-minima/verify_2389.py)

在 $1\le y\le8500$ 内，$x^2+a^7+b^{12}+c^{24}+d^{36}=y^4$ 共有 20 组正整数解。10 组本原解对应 8 个公共值。允许底数 1 时最小本原解的右底数为 1,237，所有底数大于 1 时为 3,691，再要求六个底数互不相同时为 4,982。另 10 组的最大公约数为 2，逐项取约数均无法再缩小，单列于非本原附录。本题为独立复算，不计入第十二批。

[Primitive solutions](papers/primitive-minima/README.en.md) · [Nonprimitive supplement](papers/divisibility-minimal/mixed-2389.en.md) · [Independent check](papers/primitive-minima/verify_2389.py)

There are 20 positive solutions through $y=8500$. Ten primitive tuples give eight values. The least primitive $y$ is 1,237 with positive bases, 3,691 with all bases greater than one and 4,982 with all six bases also distinct. The ten other tuples have gcd 2 and are divisibility-minimal. They appear in the separate supplement. This enumeration is independent of batch 12.

[OEIS A256763](https://oeis.org/A256763) 也有数值 $3691^4$，对应数组计数。该数列与此处的幂和分解只有总值重合。OEIS A256763 includes the value $3691^4$ as an array count. Only the total coincides.

## Batch 12

### 第十二批 · 275 题（原编号 4344 至 14383，非连续）

[本批 447 组等式与排名](papers/primitive-minima/batch-12.csv) · [相近公开记录](papers/primitive-minima/related-values.csv) · [中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md)

截至 2027-01-01 18:52:21（北京时间），独立枚举从公共值 1 开始，核实了 284 题的 456 组表示。9 题在最小值处与本库旧记录的两侧幂值重合，整题略去。其余 275 题有 338 组最小表示，其中 39 题有并列。66 题另列 109 组后续表示。两份主表已包括这批数据。

第 5443 题的右侧 $5^{24}=125^8$ 曾在[十一项八次幂等式](https://powersums.jorisperrenet.com/research/seventh-and-eighth-powers/)中出现。本题左侧为不同的七项混合幂和。对照表列出 63 个公共值的 78 条相关记录。检索范围内未找到两侧都相同的更早公开配对，不能据此认定首发。

[Batch 12 with ranks and timestamps](papers/primitive-minima/batch-12.csv) · [Related public records](papers/primitive-minima/related-values.csv)

We checked 456 representations in 284 cases by enumerating from 1 through the last reported common value in each case. After omitting nine cases whose minima duplicated earlier pairs in this repository, 275 cases remain. They have 338 minimizing representations, with ties in 39 cases. We also give 109 subsequent representations in 66 cases. The extract is included in the two main tables. The cutoff was 2027-01-01 18:52:21 (UTC+8).

The right side of case 5443, $5^{24}=125^8$, occurs in an [identity with eleven eighth powers](https://powersums.jorisperrenet.com/research/seventh-and-eighth-powers/). Our seven terms on the left have different values. The comparison file gives 78 related records for 63 values. Our checks found no earlier public occurrence of both sides of a retained pair. No priority claim follows.

## Batch 11

### 第十一批 · 13,467 题（原编号 1794 至 25674）

本批增加 15,145 组最小表示和 34,877 组后续表示。每题都从第一个公共值列起，同值并列。附表 A 按总项数汇总，附表 B 选列各题连续的次序。完整等式和本机记录的北京时间见两份 CSV。未列出的题号不代表无解。

这次将同一题多轮搜索的结果合并，再从公共值 1 起独立复查。若发现已公开的相同配对或本库早期批次已经收录的幂值配对，该题从受影响的次序起就不加入本批。未找到公开记录无法证明首发。

Batch 11 adds 15,145 minimizers and 34,877 further representations in 13,467 selected cases with IDs from 1794 to 25674. Each case starts at its least value and includes all ties through the last value listed. The two data files give every equality and the local time of computation (UTC+8). Missing case numbers carry no implication about solvability.

We combine searches of the same case and independently enumerate from 1. When a pair of multisets of power values was located in an outside table or an earlier batch, we omitted that rank and all higher ranks of the case from this batch. Lack of an indexed match does not establish priority.

[中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md) · [最小值 / Minima](papers/primitive-minima/minima.csv) · [后续表示 / Further representations](papers/primitive-minima/followups.csv) · [复核最小值](papers/primitive-minima/verify_minima.py) · [复核次序](papers/primitive-minima/verify_followups.py) · [C++17](papers/primitive-minima/verify_fast.cpp) · [项数对照 / Term counts](papers/primitive-minima/lengths.csv) · [项数复算](papers/primitive-minima/compare_lengths.py)

## Batch 10

### 第十批 · 1,562 题（原编号 6486 至 8666）

本批增加 1,731 组最小表示和 4,705 组后续表示。每题都从第一个公共值列起，同值并列。附表 A 按总项数汇总，附表 B 选列各题连续的次序。完整等式和本机记录的北京时间见两份 CSV。未列出的题号不代表无解。

Batch 10 adds 1,731 minimizers and 4,705 further representations in 1,562 selected cases with IDs from 6486 to 8666. Each case starts at its least value and includes all ties through the last value listed. The two data files give every equality and the local time of computation (UTC+8). Missing case numbers carry no implication about solvability.

[中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md) · [最小值 / Minima](papers/primitive-minima/minima.csv) · [后续表示 / Further representations](papers/primitive-minima/followups.csv) · [复核最小值](papers/primitive-minima/verify_minima.py) · [复核次序](papers/primitive-minima/verify_followups.py)

## Batch 9

### 第九批 · 3,731 题（原编号 1795 至 6485）

本批收录 4,295 组最小表示和 12,262 组后续表示。每题从最小公共值开始，按不同的公共值依次编号，同值并列。正文按总项数汇总，完整等式及本机命中时间列入两份 CSV。题号沿用搜索数据集的原编号，未收录的题号不代表无解。

Batch 9 covers 3,731 selected cases with IDs from 1795 to 6485. It adds 4,295 minimizing representations and 12,262 further representations. Within a case, each distinct value receives a rank and ties share a rank. The paper groups cases by the number of terms. The CSV files include the full results and timestamps. A missing case number carries no implication about solvability.

[中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md) · [最小值 / Minima](papers/primitive-minima/minima.csv) · [后续表示 / Further representations](papers/primitive-minima/followups.csv) · [复核最小值](papers/primitive-minima/verify_minima.py) · [复核次序](papers/primitive-minima/verify_followups.py)

本批按实际幂值与公开数表及前批记录核对。第 3428、3479、5020、5379 题的最小表示已见于 [Zanoni 数表](https://sum-of-unlike-powers.jimdosite.com/)，虽然底数 1 的指数写法不同，两侧幂值均相同，故整题略去。若与前批记录重合，保留该题首次重合之前的完整名次。同批内按指定指数位置保留全部并列。检索范围有限，不主张优先权。

We excluded cases 3428, 3479, 5020 and 5379 because Zanoni’s tables give the same power values on both sides, despite different exponents on 1. For overlaps with previous batches, only complete ranks preceding the first overlap are retained. Ties within this batch are kept by exponent position. We make no claim of priority.

### 早期题目的后续表示 · Earlier cases revisited

第 39 及 72 至 77 题补录 32 组。最小值见各题原表。对每题从 1 复核至本次补录的最大公共值，名次计入旧表已列表示。同一公共值并列。第 75 题旧表中超出本次复核上界的记录仍按原注解读。下表时间为 2026 年 12 月 31 日的本机记录（UTC+8）。

These 32 additional representations belong to seven earlier cases. Their minima appear in the original tables. Each rank includes previously listed representations and was checked from 1 up to the largest value in this supplement for that case. The earlier entry for case 75 beyond this range keeps its original annotation. Times are local records for 31 December 2026 (UTC+8).

| 题号 / Case | 次序 / Rank | 等式 / Equation | N | UTC+8 |
|---:|---:|---|---:|---|
| 39 | 2 | `228^4 + 408^4 + 469^4 + 493^4 = 5^10 + 13^10` | 137,868,257,474 | 22:36:24 |
| 72 | 2 | `91^4 + 21^5 + 3^7 = 16^6 + 7^8 + 7^9 + 5^10` | 72,661,249 | 22:36:21 |
| 72 | 3 | `57^4 + 18^5 + 18^7 = 1^6 + 12^8 + 8^9 + 6^10` | 624,665,601 | 22:36:21 |
| 72 | 4 | `100^4 + 61^5 + 13^7 = 9^6 + 7^8 + 10^9 + 4^10` | 1,007,344,818 | 22:36:21 |
| 72 | 5 | `7^4 + 33^5 + 21^7 = 35^6 + 3^8 + 5^9 + 2^10` | 1,840,226,335 | 22:36:21 |
| 72 | 6 | `257^4 + 12^5 + 20^7 = 28^6 + 1^8 + 12^9 + 4^10` | 5,642,719,233 | 22:36:21 |
| 72 | 7 | `109^4 + 54^5 + 25^7 = 43^6 + 10^8 + 2^9 + 7^10` | 6,703,838,810 | 22:36:21 |
| 73 | 3 | `89^4 + 39^5 + 14^7 + 7^9 = 25^6 + 7^8 + 5^11` | 298,733,551 | 22:36:21 |
| 73 | 5 | `193^4 + 44^5 + 8^7 + 4^9 = 34^6 + 7^8 + 4^11` | 1,554,763,521 | 22:36:22 |
| 73 | 6 | `36^4 + 89^5 + 14^7 + 7^9 = 32^6 + 16^8 + 6^11` | 5,731,506,176 | 22:36:22 |
| 73 | 7 | `231^4 + 92^5 + 12^7 + 4^9 = 46^6 + 3^8 + 2^11` | 9,474,305,505 | 22:36:22 |
| 73 | 8 | `325^4 + 5^5 + 19^7 + 10^9 = 48^6 + 13^8 + 4^11` | 13,050,515,489 | 22:36:22 |
| 74 | 3 | `50^5 + 21^6 + 10^8 + 9^9 = 103^4 + 17^7 + 6^11` | 885,686,610 | 22:36:22 |
| 74 | 4 | `27^5 + 17^6 + 13^8 + 10^9 = 198^4 + 16^7 + 5^11` | 1,854,217,197 | 22:36:22 |
| 74 | 6 | `34^5 + 48^6 + 12^8 + 3^9 = 335^4 + 13^7 + 5^11` | 12,706,027,267 | 22:36:22 |
| 74 | 7 | `59^5 + 33^6 + 20^8 + 4^9 = 82^4 + 31^7 + 5^11` | 27,606,654,412 | 22:36:22 |
| 75 | 2 | `67^4 + 5^7 + 7^9 = 35^5 + 14^6 + 1^10 + 3^12` | 60,582,853 | 22:36:22 |
| 75 | 3 | `127^4 + 14^7 + 6^9 = 31^5 + 20^6 + 7^10 + 3^12` | 375,635,841 | 22:36:22 |
| 75 | 5 | `163^4 + 18^7 + 2^9 = 12^5 + 32^6 + 2^10 + 5^12` | 1,318,132,305 | 22:36:22 |
| 75 | 6 | `186^4 + 17^7 + 1^9 = 17^5 + 34^6 + 6^10 + 3^12` | 1,607,221,890 | 22:36:22 |
| 75 | 7 | `131^4 + 17^7 + 10^9 = 70^5 + 17^6 + 2^10 + 1^12` | 1,704,838,594 | 22:36:22 |
| 75 | 8 | `273^4 + 16^7 + 10^9 = 87^5 + 35^6 + 2^10 + 3^12` | 6,823,007,297 | 22:36:23 |
| 75 | 9 | `117^4 + 3^7 + 13^9 = 95^5 + 29^6 + 7^10 + 6^12` | 10,791,890,281 | 22:36:23 |
| 76 | 3 | `57^5 + 17^7 + 8^9 = 184^4 + 5^6 + 1^10 + 2^12` | 1,146,248,458 | 22:36:23 |
| 76 | 4 | `53^5 + 19^7 + 3^9 = 179^4 + 12^6 + 7^10 + 1^12` | 1,312,086,915 | 22:36:23 |
| 76 | 5 | `72^5 + 15^7 + 5^9 = 169^4 + 33^6 + 1^10 + 3^12` | 2,107,730,132 | 22:36:23 |
| 76 | 6 | `7^5 + 18^7 + 11^9 = 208^4 + 17^6 + 8^10 + 3^12` | 2,970,184,530 | 22:36:23 |
| 77 | 4 | `24^6 + 7^7 + 15^8 = 1189^3 + 11^5 + 8^10` | 2,754,817,144 | 22:36:23 |
| 77 | 5 | `36^6 + 24^7 + 9^8 = 1679^3 + 73^5 + 3^10` | 6,806,300,481 | 22:36:23 |
| 77 | 6 | `17^6 + 8^7 + 17^8 = 1907^3 + 23^5 + 6^10` | 7,001,992,162 | 22:36:23 |
| 77 | 7 | `41^6 + 15^7 + 17^8 = 1090^3 + 57^5 + 10^10` | 11,896,721,057 | 22:36:24 |
| 77 | 8 | `54^6 + 10^7 + 13^8 = 2550^3 + 98^5 + 3^10` | 25,620,642,017 | 22:36:24 |

## Batch 8

### 第八批 · 1,394 题（原编号 388 至 1793）

本批增加 1,394 种题型，收录 1,449 组最小表示和 104 组后续表示。正文按总项数汇总，选列代表性等式。两份 CSV 保留所有记录及本机命中时间。同一题按不同公共值的升序编号，相同的值并列。

The new batch adds 1,394 cases, 1,449 minimizing representations and 104 further representations. The paper summarizes the results by number of terms and gives selected examples. Both CSV files preserve the full results and local timestamps. Ranks follow the distinct common values within each case. Ties share a rank.

保留原题号。以两侧实际幂值核对时，有 12 题的最小表示在公开数表中已有记录，整题略去。可参阅 [Zanoni 的异次幂和表](https://sum-of-unlike-powers.jimdosite.com/) 和 OEIS 的勾股四元组分量表 [A096907](https://oeis.org/A096907)、[A096908](https://oeis.org/A096908)、[A096909](https://oeis.org/A096909)、[A096910](https://oeis.org/A096910)。数表收录等式与证明指定指数下的最小值是两个不同的问题。时间仅标记本机命中，不主张发现优先权。

The original case numbers are preserved. We omitted twelve cases because a minimizing equality was already tabulated, allowing for equivalent ways of writing individual powers. Sources include Zanoni’s tables and the four OEIS sequences linked above. Listing an equality and establishing minimality for fixed exponents are different questions. Timestamps identify local computations only. We make no claim of priority.

[中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md) · [最小值 / Minima](papers/primitive-minima/minima.csv) · [后续表示 / Further representations](papers/primitive-minima/followups.csv) · [复核最小值](papers/primitive-minima/verify_minima.py) · [复核次序](papers/primitive-minima/verify_followups.py)

## Batch 7

### 第七批 · 第 273 至 387 题

本批共 115 种题型，118 组最小表示、7 组第二小和 1 组第三小。第 332、333、334 题各有两组并列最小表示，且每对的左侧各项幂值并不相同。第 336 题列出前三个不同的公共值。各题内按公共值升序排列。

Cases 273–387 add 118 minimizing representations, seven at rank 2 and one at rank 3. Cases 332, 333 and 334 each have two minimizers with different multisets of evaluated powers on the left. For case 336 the paper gives the three least distinct common values.

[中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md) · [第 90 至 387 题最小值](papers/primitive-minima/minima.csv) · [后续表示](papers/primitive-minima/followups.csv)

## Batch 6

### 第六批 · 第 192 至 272 题

共 81 种题型，81 组最小表示、9 组第二小和 1 组第三小。第 272 题有两组解并列第二。第 221 和 167 题的指数不同，但因 $2^{24}=4^{12}$，各项幂值相同。按指数位置分别计数，按幂值合并为一组。

Cases 192–272 contribute 81 minima, nine representations at rank 2 and one at rank 3. Two rows tie at rank 2 in case 272. Cases 167 and 221 have different exponents but the same evaluated powers.

[中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md) · [合并最小值表](papers/primitive-minima/minima.csv) · [后续表示](papers/primitive-minima/followups.csv)

## Batch 5

### 第五批 · 第 90 至 191 题

本批有 102 种题型。101 题各有一组最小表示，第 107 题两组并列。另有 6 组第二小和 1 组第三小的表示。第 107 题的两组底数按实际幂值的多重集计数时合为一组。

Cases 90–191 contribute 103 minima, six representations at rank 2 and one at rank 3. The two minimizers in case 107 give the same evaluated powers.

[中文全文](papers/primitive-minima/README.md) · [English text](papers/primitive-minima/README.en.md) · [CSV](papers/primitive-minima/minima.csv)

## Batch 4

### 第四批 · 第 78 至 89 题

本批共 **15 组本原解**，其中常规搜索得到 14 组，补查得到 1 组。每题分别求公共值 $N$、左侧最大底数 $X$ 和右侧最大底数 $Y$ 的最小值。每项最小值都只有一组解达到。第 78 至 88 题的三个最小值由同一组解达到。

**第 89 题**的最小公共值是 5,492,678,049，此时 $X=12$、$Y=100$。若要让左侧最大的底数尽可能小，另一组解可以把 $X$ 降到 9，此时 $Y=821$，公共值增至 31,392,681,701。

括号内按各项顺序列出指数。常规终点 $B$ 表示从 1 起核对了全部 $N\le B^q$，其中 $q$ 为右侧最大指数。右侧只有一项时，$B$ 就是该项底数的搜索上限。

| 题号 | 左右指数 | 常规终点 B | 最小 N | 最小 X | 最小 Y |
|---|---|---:|---:|---:|---:|
| 78 | (3,4,6,8,9) ＝ (13) | 6 | 1,220,703,125 | 387 | 5 |
| 79 | (3,5,7,9,10,13) ＝ (12) | 7 | 13,841,287,201 | 285 | 7 |
| 80 | (3,4,5,7) ＝ (11) | 8 | 1,977,326,743 | 355 | 7 |
| 81 | (3,5,6,7,9) ＝ (11) | 10 | 100,000,000,000 | 147 | 10 |
| 82 | (4,5,6,9,10,11) ＝ (8) | 25 | 54,875,873,536 | 126 | 22 |
| 83 | (3,4,6,8,11) ＝ (10) | 13 | 137,858,491,849 | 714 | 13 |
| 84 | (3,6,8,9,10,13) ＝ (7) | 40 | 34,359,738,368 | 997 | 32 |
| 85 | (4,5,7,9,11,12) ＝ (6) | 55 | 2,565,726,409 | 135 | 37 |
| 86 | (3,4,5,6) ＝ (9) | 14 | 387,420,489 | 658 | 9 |
| 87 | (3,4,9,12,13) ＝ (5) | 124 | 2,535,525,376 | 681 | 76 |
| 88 | (4,5,10,12) ＝ (6,7,11) | 8 | 284,166,737 | 36 | 25 |
| 89 | (9,10,11,13) ＝ (3,5,8) | 20 | 5,492,678,049 | 9 | 100 |

### 等式与记录时间 · 2026-12-31（UTC+8）

标记列列出各组达到的最小值。第 86、87 题各有一组未达到三个最小值中的任何一项，用横线标出。补查采用核验日志的记录时间。

| 题号 | 等式 | 公共值 N | 最小值标记 | 记录时间 |
|---|---|---:|---|---|
| 78 | `387^3 + 126^4 + 26^6 + 11^8 + 9^9 = 5^13` | 1220703125 | N X Y | 23:12:46 |
| 79 | `285^3 + 51^5 + 16^7 + 8^9 + 5^10 + 6^13 = 7^12` | 13841287201 | N X Y | 23:12:46 |
| 80 | `355^3 + 90^4 + 71^5 + 13^7 = 7^11` | 1977326743 | N X Y | 23:12:47 |
| 81 | `147^3 + 107^5 + 64^6 + 29^7 + 5^9 = 10^11` | 100000000000 | N X Y | 23:12:48 |
| 82 | `126^4 + 89^5 + 51^6 + 5^9 + 6^10 + 9^11 = 22^8` | 54875873536 | N X Y | 23:12:48 |
| 83 | `714^3 + 311^4 + 46^6 + 24^8 + 8^11 = 13^10` | 137858491849 | N X Y | 23:12:49 |
| 84 | `997^3 + 10^6 + 17^8 + 9^9 + 11^10 + 4^13 = 32^7` | 34359738368 | N X Y | 23:12:51 |
| 85 | `135^4 + 24^5 + 3^7 + 2^9 + 5^11 + 6^12 = 37^6` | 2565726409 | N X Y | 23:12:53 |
| 86 | `658^3 + 17^4 + 40^5 + 6^6 = 9^9` | 387420489 | N X Y | 23:12:55 |
| 86 | `735^3 + 118^4 + 44^5 + 25^6 = 10^9` | 1000000000 | — | 23:12:55 |
| 87 | `681^3 + 40^4 + 7^9 + 6^12 + 2^13 = 76^5` | 2535525376 | N X Y | 23:12:56 |
| 87 | `2147^3 + 66^4 + 12^9 + 4^12 + 6^13 = 123^5` | 28153056843 | — | 23:12:57 |
| 88 | `36^4 + 6^5 + 7^10 + 2^12 = 25^6 + 12^7 + 4^11` | 284166737 | N X Y | 23:12:57 |
| 89 | `12^9 + 7^10 + 5^11 + 3^13 = 100^3 + 88^5 + 11^8` | 5492678049 | N Y | 23:12:58 |
| 89 | `4^9 + 5^10 + 9^11 + 3^13 = 821^3 + 119^5 + 17^8` | 31392681701 | X | 23:38:17（补查） |

### 第四批的复核范围

从 1 开始独立枚举至各题常规终点，按带符号的幂和精确匹配，保留全部同值组合，再检查公共值、最大公约数和真子和。14 组结果与常规搜索一致。

为检查一侧最大底数的最小值，设该侧已有候选上界为 $z$，指数依次为 $e_i$。任何能追平或改善它的解都满足 $N\le U=\sum_i z^{e_i}$。将该侧每个底数限制在 $z$ 以内，另一侧指数为 $r$ 的底数至多为 $\lfloor U^{1/r}\rfloor$。对两个方向分别核查这些界内的解和并列情况。补查不扩大表内常规终点。

第 84 题检查 $X\le997$ 时，先用任意精度整数确定每个 $f$ 对应的 $y$ 区间，要求 $5\le y^7-f^{13}\le997^3+997^6+997^8+997^9+997^{10}$。这个差值小于 $2^{127}$，所以即使两项本身超出 128 位，按模 $2^{128}$ 相减仍可精确恢复差值。余下五项按三项与两项分组逐一匹配。

The 14 regular results were checked independently from 1 through the bounds in the table. A separate check of the largest base on each side gave one more equality for case 89. Each minimum is attained uniquely within its family. The two unmarked equalities are included for completeness. Times are local observations in UTC+8.

## Batch 3

### 第三批 · 十道题的最小值

第 19 题的同一组解同时达到三项最小值。公共值最小，左边最大的底数 728 也最小，右边的底数最小为 313。

$$74^6+200^6+226^6+364^6+517^6+706^6+728^6=313^7.$$

本批只列达到至少一项最小值的 **21 组** 表示。常规搜索有 52 组，其中 20 组入表。第 75 题的一组由补查得到。$N$ 为公共值，$X$ 和 $Y$ 分别为左、右侧最大底数。三列各自求最小值，×2 表示两组并列。每侧括号内依次列出指数，7×6 表示七个六次方相加。

**常规终点 B** 对应连续搜索范围 $1\le N\le B^q$，其中 $q$ 是右侧最大指数。这一列只记常规搜索和已核实的前期试算。补查的边界另列于下。

Only representations attaining at least one of the three minima are included here. The columns minimize the common value and each side’s largest base independently. A multiplier before an exponent denotes the number of terms. The regular bound uses the largest exponent on the right. Additional checks are described below.

| 题号 | 左右指数 | 常规终点 B | 最小 N | 最小 X | 最小 Y |
|---|---|---:|---:|---:|---:|
| 19 | 7×6 ＝ (7) | 318 | 294,313,621,587,817,417 | 728 | 313 |
| 39 | 4×4 ＝ 2×10 | 14 | 51,874,849,202 | 415 | 11 |
| 46 | 4×6 ＝ 6×10 | 43 | 17,100,438,909,817,225 | 458 | 42 |
| 55 | 5×6 ＝ 4×10 | 35 | 1,827,975,527,815,946 | 295 | 33 |
| 72 | (4,5,7) ＝ (6,8,9,10) | 11 | 10,143,297 | 24 | 6 |
| 73 | (4,5,7,9) ＝ (6,8,11) | 9 | 4,665,601 | 31 | 9 ×2 |
| 74 | (5,6,8,9) ＝ (4,7,11) | 9 | 352,277,537 | 24 | 51 |
| 75 | (4,7,9) ＝ (5,6,10,12) | 7 | 36,308,467 ×2 | 25 | 24 |
| 76 | (5,7,9) ＝ (4,6,10,12) | 7 | 44,926,858 | 12 ×2 | 77 |
| 77 | (6,7,8) ＝ (3,5,10) | 11 | 24,215,950 | 10 | 233 |

#### 正整数等式与本机记录时间 · 2026-12-31（UTC+8）

末列标出该组达到的最小值，等号表示并列。常规解的时间取自正式搜索记录。第 75 题标有“补查”的一行取自该次计算完成的记录。

| 题号 | 北京时间 | 等式 | 公共值 N | 最小项 |
|---|---|---|---:|---|
| 19 | 22:42:27 | `74^6 + 200^6 + 226^6 + 364^6 + 517^6 + 706^6 + 728^6 = 313^7` | 294313621587817417 | N X Y |
| 39 | 22:36:24 | `256^4 + 279^4 + 330^4 + 415^4 = 11^10 + 11^10` | 51874849202 | N X Y |
| 46 | 22:36:36 | `26^6 + 37^6 + 446^6 + 458^6 = 10^10 + 14^10 + 18^10 + 19^10 + 20^10 + 42^10` | 17100438909817225 | N X Y |
| 55 | 22:36:28 | `46^6 + 173^6 + 286^6 + 290^6 + 295^6 = 12^10 + 13^10 + 28^10 + 33^10` | 1827975527815946 | N X Y |

| 题号 | 北京时间 | 等式 | 公共值 N | 最小项 |
|---|---|---|---:|---|
| 72 | 22:36:21 | `17^4 + 24^5 + 8^7 = 2^6 + 4^8 + 6^9 + 1^10` | 10143297 | N X Y |
| 73 | 22:36:21 | `31^4 + 20^5 + 6^7 + 4^9 = 12^6 + 6^8 + 1^11` | 4665601 | N X |
| 73 | 22:36:21 | `49^4 + 28^5 + 10^7 + 6^9 = 4^6 + 9^8 + 2^11` | 43052865 | Y= |
| 73 | 22:36:22 | `141^4 + 25^5 + 7^7 + 2^9 = 2^6 + 9^8 + 6^11` | 405843841 | Y= |
| 74 | 22:36:22 | `50^5 + 18^6 + 7^8 + 2^9 = 137^4 + 2^7 + 2^11` | 352277537 | N |
| 74 | 22:36:22 | `23^5 + 25^6 + 2^8 + 9^9 = 51^4 + 16^7 + 6^11` | 637997713 | Y |
| 74 | 22:36:22 | `12^5 + 24^6 + 15^8 + 4^9 = 127^4 + 22^7 + 2^11` | 2754504577 | X |
| 75 | 22:36:22 | `26^4 + 12^7 + 3^9 = 25^5 + 16^6 + 5^10 + 1^12` | 36308467 | N= |
| 75 | 22:36:22 | `26^4 + 12^7 + 3^9 = 25^5 + 1^6 + 5^10 + 4^12` | 36308467 | N= |
| 75 | 22:36:22 | `89^4 + 2^7 + 9^9 = 22^5 + 24^6 + 5^10 + 5^12` | 450162858 | Y |
| 75 | 22:53:06 补查 | `4^4 + 24^7 + 25^9 = 303^5 + 104^6 + 5^10 + 3^12` | 3819283737305 | X |
| 76 | 22:36:23 | `19^5 + 8^7 + 7^9 = 77^4 + 4^6 + 5^10 + 2^12` | 44926858 | N Y |
| 76 | 22:36:23 | `12^5 + 1^7 + 9^9 = 104^4 + 16^6 + 5^10 + 5^12` | 387669322 | X= |
| 76 | 22:36:23 | `12^5 + 1^7 + 9^9 = 104^4 + 25^6 + 5^10 + 4^12` | 387669322 | X= |
| 77 | 22:36:23 | `17^6 + 5^7 + 2^8 = 253^3 + 24^5 + 3^10` | 24215950 | N |
| 77 | 22:36:23 | `17^6 + 4^7 + 7^8 = 233^3 + 28^5 + 3^10` | 29918754 | Y |
| 77 | 22:36:23 | `5^6 + 4^7 + 10^8 = 462^3 + 17^5 + 2^10` | 100032009 | X |

**并列的含义**　第 75 题最小公共值的两种表示分别使用 $16^6+1^{12}$ 和 $1^6+4^{12}$。因为 $16^6=4^{12}$，这两种写法的幂值相同，但 6 次方和 12 次方位置的底数不同。第 76 题也有类似现象，$16^6+5^{12}=25^6+4^{12}$。本表按各指数对应的底数计数。若只比较各项算出的数值，这两对各计一种。

**计算边界**　给定一侧的候选最大底数 $z$ 和指数列表 $(e_i)$，所有能改进或追平这个指标的解都满足 $N\le\sum_i z^{e_i}$。将本侧各底数限制到 $z$，另一侧每项按其指数取对应的整数根上界。枚举时保留同值表示，逐组检查正整数等式、整体互素及无相等非空真子和。

- 第 19、39、55 题分别从 1 复核至 $B=375,14,38$，覆盖三个指标所需的比较范围。
- 第 46 题完整检查 $N\le4\cdot458^6$，另检查 $Y\le42$ 的全部候选至 $6\cdot42^{10}$。后者只核查右侧底数受限的情形。
- 第 72–77 题从 1 到常规终点的独立枚举与正式记录的 47 组完全一致。另按两侧各自的界复核。第 75 题的最小公共值对应 $X=26$，而补查找到的最小 $X=25$ 对应更大的公共值 $3{,}819{,}283{,}737{,}305$。

## Batch 2

### 第二批 · 22 道题的计算最小值

本轮连续搜索得到 **54 组**，另有 **2 组** 来自最大底数的补查。$N$ 表示公共值，$X$、$Y$ 分别表示左、右两侧的最大底数。三个指标独立求最小值。每道题的最小 $N$ 都只对应一组解。第 61 题的最小 $Y$ 有两组并列。

每侧按指数列出，`(3,4,7) ＝ (6,9)` 表示 $a^3+b^4+c^7=d^6+e^9$，`6×6` 表示六个六次方相加。取右侧最高指数 $q$，列出的连续覆盖包括 $1\le N\le B^q$，组数只统计这段内的结果。

The 54 regular records cover the indicated intervals. Two more equalities attain a minimum in a separate bounded search. Parentheses list the exponents of the individual terms. A multiplier gives the number of terms sharing an exponent. The largest exponent on the right is $q$.

| 题号 | 左右指数 | 组数 | 覆盖至 B | 最小 N | 最小 X | 最小 Y |
|---|---|---:|---:|---:|---:|---:|
| 13 | 7×7 ＝ (4) | 1 | 13391 | 3,770,315,637,186,816 | 165 | 7836 |
| 23 | 6×6 ＝ (5) | 1 | 6259 | 1,897,111,766,611,328,125 | 1075 | 4525 |
| 27 | 5×6 ＝ 6×10 | 2 | 15 | 306,288,690,978 | 72 | 13 |
| 32 | 3×4 ＝ 5×10 | 1 | 15 | 301,684,613,873 | 678 | 14 |
| 37 | 5×5 ＝ 4×10 | 1 | 11 | 5,694,734,225 | 88 | 9 |
| 38 | 5×5 ＝ 6×10 | 5 | 11 | 7,538,578,350 | 90 | 9 |
| 45 | 3×4 ＝ 4×10 | 2 | 22 | 4,669,978,972,498 | 1254 | 18 |
| 49 | 6×6 ＝ 5×12 | 1 | 11 | 351,393,685,284 | 75 | 9 |
| 56 | 4×5 ＝ 6×10 | 1 | 28 | 26,902,126,038,450 | 485 | 22 |
| 59 | 4×5 ＝ 5×10 | 1 | 30 | 123,088,783,425,073 | 599 | 25 |
| 60 | (3,4,7) ＝ (6,9) | 1 | 15 | 7,256,576,000 | 1935 | 26 |
| 61 | (4,8,9,10) ＝ (5,6,11) | 3 | 9 | 13,967,927 | 50 | 23 ×2 |
| 62 | (4,5,8,12) ＝ (6,7,10) | 3 | 11 | 34,138,593 | 56 | 17 |
| 63 | (5,6,8) ＝ (3,7,10) | 4 | 11 | 244,301,932 | 21 | 62 |
| 64 | (3,6,7,9) ＝ (5,10) | 3 | 11 | 283,234,624 | 54 | 15 |
| 65 | (4,5,7,10,11) ＝ (6,9) | 2 | 15 | 40,471,256 | 24 | 7 |
| 66 | (4,5,6,7,11) ＝ (9,10) | 2 | 11 | 1,009,765,625 | 33 | 10 |
| 67 | (3,5,7,9) ＝ (6,10) | 3 | 11 | 11,390,626 | 82 | 15 |
| 68 | (4,6,8,10) ＝ (5,9,11) | 6 | 9 | 10,792,667 | 18 | 12 |
| 69 | (5,6,10) ＝ (4,7,8,11) | 8 | 9 | 35,901,793 | 18 | 12 |
| 70 | (4,5,6,8,9,11) ＝ (7) | 1 | 34 | 1,280,000,000 | 112 | 20 |
| 71 | (4,5,6,7,8,10) ＝ (9) | 2 | 15 | 134,217,728 | 55 | 8 |

**复核范围**　求最小公共值时，从 1 检查到首次命中的整个区间，并比较区间内所有表示。第 60–71 题另用独立枚举核对了全段的 38 组等式。求最小 $X$ 时，若有候选 $X_0$，任何能改进或并列的解都满足 $N\le\sum_i X_0^{p_i}$，其中 $p_i$ 为左侧各指数。因此可将左侧各底数限制在 $X_0$ 以内，右侧每个指数为 $q_j$ 的底数至多为该上界的 $q_j$ 次整数根。对 $Y$ 对称处理。按这些界匹配整数幂和并复核最大公约数和真子和。单侧补查不扩大表中的连续覆盖范围。

### 本机记录 · 2026-12-31

N、X、Y 标出该组达到的最小值。Y= 表示并列，横线表示三项均未达到最小值。下表中所有等式都满足本原性和不可拆分条件。

<details>
<summary>同侧同次幂 · 10 道题，16 组</summary>

| 题号 | 北京时间 | 等式 | 公共值 N | 达到的最小值 |
|---|---|---|---:|---|
| 13 | 21:50:03 | `8^7 + 37^7 + 58^7 + 59^7 + 72^7 + 123^7 + 165^7 = 7836^4` | 3770315637186816 | N X Y |
| 23 | 21:57:18 | `149^6 + 273^6 + 477^6 + 604^6 + 815^6 + 1075^6 = 4525^5` | 1897111766611328125 | N X Y |
| 27 | 22:00:17 | `28^6 + 40^6 + 57^6 + 71^6 + 72^6 = 2^10 + 6^10 + 9^10 + 9^10 + 10^10 + 14^10` | 306288690978 | N X |
| 27 | 22:00:17 | `12^6 + 33^6 + 41^6 + 63^6 + 79^6 = 3^10 + 4^10 + 10^10 + 11^10 + 13^10 + 13^10` | 311655515924 | Y |
| 32 | 22:00:17 | `419^4 + 494^4 + 678^4 = 7^10 + 8^10 + 8^10 + 10^10 + 14^10` | 301684613873 | N X Y |
| 37 | 22:00:17 | `16^5 + 20^5 + 42^5 + 49^5 + 88^5 = 6^10 + 8^10 + 8^10 + 9^10` | 5694734225 | N X Y |
| 38 | 22:00:18 | `2^5 + 6^5 + 35^5 + 43^5 + 94^5 = 1^10 + 3^10 + 7^10 + 7^10 + 9^10 + 9^10` | 7538578350 | N Y |
| 38 | 22:00:18 | `32^5 + 35^5 + 63^5 + 79^5 + 90^5 = 1^10 + 2^10 + 2^10 + 2^10 + 6^10 + 10^10` | 10060469249 | X |
| 38 | 22:00:18 | `24^5 + 32^5 + 63^5 + 79^5 + 101^5 = 3^10 + 3^10 + 6^10 + 8^10 + 9^10 + 10^10` | 14621110499 | — |
| 38 | 22:00:18 | `50^5 + 65^5 + 68^5 + 79^5 + 107^5 = 2^10 + 5^10 + 5^10 + 5^10 + 10^10 + 10^10` | 20029297899 | — |
| 38 | 22:00:18 | `19^5 + 32^5 + 63^5 + 95^5 + 106^5 = 1^10 + 4^10 + 8^10 + 8^10 + 10^10 + 10^10` | 22148532225 | — |
| 45 | 22:00:19 | `943^4 + 1089^4 + 1254^4 = 3^10 + 3^10 + 16^10 + 18^10` | 4669978972498 | N X Y |
| 45 | 22:00:19 | `494^4 + 1125^4 + 1479^4 = 2^10 + 11^10 + 14^10 + 19^10` | 6446258338402 | — |
| 49 | 22:00:27 | `27^6 + 39^6 + 49^6 + 62^6 + 68^6 + 75^6 = 1^12 + 3^12 + 5^12 + 8^12 + 9^12` | 351393685284 | N X Y |
| 56 | 22:00:31 | `44^5 + 45^5 + 146^5 + 485^5 = 2^10 + 8^10 + 11^10 + 11^10 + 14^10 + 22^10` | 26902126038450 | N X Y |
| 59 | 22:00:50 | `69^5 + 312^5 + 533^5 + 599^5 = 2^10 + 12^10 + 16^10 + 22^10 + 25^10` | 123088783425073 | N X Y |

</details>

<details>
<summary>逐项异次幂 · 12 道题，38 组</summary>

| 题号 | 北京时间 | 等式 | 公共值 N | 达到的最小值 |
|---|---|---|---:|---|
| 60 | 21:49:52 | `1935^3 + 35^4 + 10^7 = 44^6 + 4^9` | 7256576000 | N X |
| 61 | 21:49:52 | `50^4 + 7^8 + 5^9 + 1^10 = 23^5 + 14^6 + 2^11` | 13967927 | N X Y= |
| 61 | 21:49:53 | `300^4 + 9^8 + 11^9 + 10^10 = 115^5 + 27^6 + 2^11` | 20500994412 | — |
| 61 | 21:49:53 | `364^4 + 4^8 + 12^9 + 3^10 = 56^5 + 53^6 + 2^11` | 22715094953 | — |
| 62 | 21:49:53 | `56^4 + 30^5 + 1^8 + 2^12 = 17^6 + 10^7 + 2^10` | 34138593 | N X Y |
| 62 | 21:49:53 | `188^4 + 4^5 + 1^8 + 6^12 = 15^6 + 23^7 + 5^10` | 3425981697 | — |
| 62 | 21:49:53 | `91^4 + 86^5 + 15^8 + 3^12 = 44^6 + 11^7 + 6^10` | 7336267203 | — |
| 63 | 21:49:54 | `11^5 + 25^6 + 2^8 = 608^3 + 11^7 + 3^10` | 244301932 | N |
| 63 | 21:49:54 | `54^5 + 25^6 + 12^8 = 1006^3 + 14^7 + 5^10` | 1133287345 | — |
| 63 | 21:49:54 | `11^5 + 21^6 + 16^8 = 62^3 + 19^7 + 9^10` | 4380894468 | X Y |
| 63 | 21:49:54 | `75^5 + 39^6 + 15^8 = 1813^3 + 22^7 + 4^10` | 8454681261 | — |
| 64 | 21:49:54 | `54^3 + 23^6 + 7^7 + 8^9 = 15^5 + 7^10` | 283234624 | N X Y |
| 64 | 21:49:54 | `861^3 + 17^6 + 3^7 + 4^9 = 52^5 + 7^10` | 662679281 | — |
| 64 | 21:49:54 | `902^3 + 12^6 + 9^7 + 2^9 = 54^5 + 7^10` | 741640273 | — |
| 65 | 21:49:55 | `21^4 + 29^5 + 10^7 + 5^10 + 1^11 = 7^6 + 7^9` | 40471256 | N Y |
| 65 | 21:49:55 | `2^4 + 18^5 + 24^7 + 10^10 + 3^11 = 48^6 + 11^9` | 14588538155 | X |
| 66 | 21:49:56 | `59^4 + 54^5 + 13^6 + 15^7 + 6^11 = 10^9 + 5^10` | 1009765625 | N Y |
| 66 | 21:49:56 | `16^4 + 33^5 + 27^6 + 27^7 + 1^11 = 13^9 + 7^10` | 10886974622 | X |
| 67 | 21:49:56 | `82^3 + 15^5 + 3^7 + 6^9 = 15^6 + 1^10` | 11390626 | N X Y |
| 67 | 21:49:56 | `402^3 + 32^5 + 9^7 + 6^9 = 22^6 + 1^10` | 113379905 | — |
| 67 | 21:49:56 | `1004^3 + 47^5 + 7^7 + 11^9 = 22^6 + 9^10` | 3600164305 | — |
| 68 | 21:49:56 | `18^4 + 9^6 + 5^8 + 5^10 = 14^5 + 6^9 + 3^11` | 10792667 | N X |
| 68 | 21:49:57 | `129^4 + 3^6 + 1^8 + 5^10 = 49^5 + 3^9 + 4^11` | 286689236 | — |
| 68 | 21:49:57 | `104^4 + 25^6 + 8^8 + 5^10 = 12^5 + 9^9 + 1^11` | 387669322 | Y |
| 68 | 21:49:57 | `160^4 + 24^6 + 4^8 + 3^10 = 54^5 + 9^9 + 2^11` | 846587561 | — |
| 68 | 21:49:57 | `231^4 + 18^6 + 7^8 + 2^10 = 78^5 + 1^9 + 1^11` | 2887174370 | — |
| 68 | 21:49:57 | `202^4 + 3^6 + 10^8 + 10^10 = 65^5 + 13^9 + 3^11` | 11764967145 | — |
| 69 | 21:49:57 | `18^5 + 18^6 + 1^10 = 7^4 + 12^7 + 4^8 + 2^11` | 35901793 | N X Y |
| 69 | 21:49:57 | `37^5 + 6^6 + 3^10 = 57^4 + 10^7 + 4^8 + 5^11` | 69449662 | — |
| 69 | 21:49:57 | `29^5 + 2^6 + 6^10 = 74^4 + 8^7 + 4^8 + 5^11` | 80977389 | — |
| 69 | 21:49:57 | `60^5 + 22^6 + 1^10 = 172^4 + 10^7 + 7^8 + 2^11` | 890979905 | — |
| 69 | 21:49:57 | `43^5 + 23^6 + 8^10 = 59^4 + 19^7 + 10^8 + 6^11` | 1368786156 | — |
| 69 | 21:49:57 | `63^5 + 23^6 + 7^10 = 180^4 + 10^7 + 5^8 + 6^11` | 1422947681 | — |
| 69 | 21:49:57 | `82^5 + 33^6 + 4^10 = 135^4 + 10^7 + 16^8 + 6^11` | 4999914977 | — |
| 69 | 21:49:57 | `86^5 + 37^6 + 10^10 = 130^4 + 7^7 + 19^8 + 1^11` | 17269996585 | — |
| 70 | 21:49:58 | `112^4 + 35^5 + 25^6 + 13^8 + 6^9 + 3^11 = 20^7` | 1280000000 | N X Y |
| 71 | 21:49:59 | `55^4 + 31^5 + 18^6 + 6^7 + 6^8 + 6^10 = 8^9` | 134217728 | N X Y |
| 71 | 21:50:00 | `75^4 + 53^5 + 34^6 + 25^7 + 15^8 + 10^10 = 14^9` | 20661046784 | — |

</details>

#### 补查右侧最大底数 · 2 组

第 60 题的最小公共值对应 $Y=44$，下面一组却能使 $Y$ 降到 26。第 61 题两组解均达到 $Y=23$。这里的时间取自相应补查的结果文件写入记录。

| 题号 | 北京时间 | 等式 | 公共值 N | 达到的最小值 |
|---|---|---|---:|---|
| 60 | 22:11:21 | `10092^3 + 245^4 + 64^7 = 9^6 + 26^9` | 5429504210417 | Y |
| 61 | 22:11:25 | `1149^4 + 6^8 + 22^9 + 16^10 = 2^5 + 23^6 + 14^11` | 4049713205585 | Y= |

### 第 36 题 · 续跑

**2026-12-31 22:15:49（UTC+8）**，本机连续搜至 $B=12$。

```text
26^5 + 73^5 + 100^5 + 105^5 + 122^5 = 2^10 + 11^10 + 11^10 = 51874850226
```

这组解同时唯一达到最小公共值 $N=51{,}874{,}850{,}226$、最小左侧最大底数 $X=122$ 和最小右侧最大底数 $Y=11$。独立补查至 $13^{10}$，覆盖了 $5\cdot122^5$ 和 $3\cdot11^{10}$ 两个比较上界。补查区间另外两组均未达到上述最小值。

## Minima

### 第一批 · 43 道题的计算最小值

第一批有 242 组等式，对应 228 个不同的公共值。七组详例中有三组也在第一批表中，汇总时只计一次。加上第二批 56 组、续跑第 36 题一组、第三批 21 组、七项补录一组、第四批 15 组、第五批 110 组、第六批 91 组、第七批 126 组、第八批 1,553 组、第九批 16,557 组、早期题目补录 32 组、第十批 6,436 组、第十一批 50,022 组、第十二批 447 组、第 2389 题专项复核 10 组、第 9185 题 1 组、第十三批 49 组及第十四批 123 组，共 75,897 组。

### 怎样读表

- 题型为左侧 $m$ 个 $p$ 次方之和等于右侧 $k$ 个 $q$ 次方之和。只取正整数，允许底数重复，忽略同侧排列。要求全部底数的最大公约数为 1，排除左右两侧存在相等非空真子和的可拆分等式。
- $N$ 是公共值，$X$ 和 $Y$ 是左、右两侧各自最大的底数。三列分别求最小值。数字后的 **×2** 等表示有几组解并列达到这一最小值，无此标记表示该项唯一。
- **覆盖至 B** 表示完整搜索了 $N \le B^q$，包括已复核的前期区间。右边只有一项时，B 就是右侧底数上限。各题的终点不同，表中数量不能直接比较解的密度。
- 41 道题有一组解同时达到三项最小值。第 28、54 题中，最小 $N$ 与最小 $X$ 由不同的解取得。第 06 题的最小 $N$ 有 10 种表示。

For each family, $N$ denotes the common value and $X,Y$ the largest bases on the left and right. The three columns are minimized independently. A suffix such as ×2 counts ties. Positive bases may repeat, permutations on either side are ignored, the overall gcd must be one, and the two sides must have no equal nonempty proper subsums. Coverage through $B$ means $N \le B^q$, with $q$ the exponent on the right.

| 题号 | 题型 | 组数 | 覆盖至 B | 最小 N | 最小 X | 最小 Y |
|---|---|---:|---:|---:|---:|---:|
| 01 | 9 个 7 次方 ＝ 1 个 5 次方 | 4 | 680 | 8,680,701,550,707 | 64 | 387 |
| 02 | 8 个 6 次方 ＝ 1 个 7 次方 | 1 | 61 | 3,142,742,836,021 | 112 | 61 |
| 03 | 8 个 6 次方 ＝ 1 个 11 次方 | 2 | 18 | 1,792,160,394,037 ×2 | 95 | 13 ×2 |
| 04 | 8 个 6 次方 ＝ 1 个 8 次方 | 3 | 48 | 7,984,925,229,121 | 127 | 41 |
| 05 | 8 个 6 次方 ＝ 1 个 9 次方 | 4 | 35 | 78,815,638,671,875 ×4 | 166 | 35 ×4 |
| 06 | 8 个 6 次方 ＝ 1 个 13 次方 | 10 | 13 | 302,875,106,592,253 ×10 | 219 | 13 ×10 |
| 07 | 8 个 7 次方 ＝ 1 个 5 次方 | 1 | 1,364 | 492,718,224,237,568 | 121 | 868 |
| 08 | 9 个 9 次方 ＝ 1 个 3 次方 | 3 | 441,152 | 1,784,903,023,485,127 | 47 | 121,303 |
| 09 | 10 个 8 次方 ＝ 1 个 5 次方 | 3 | 2,016 | 1,677,481,467,044,549 | 69 | 1,109 |
| 10 | 8 个 6 次方 ＝ 1 个 10 次方 | 1 | 30 | 420,707,233,300,201 | 260 | 29 |
| 11 | 9 个 7 次方 ＝ 1 个 9 次方 | 1 | 40 | 46,411,484,401,953 | 80 | 33 |
| 12 | 6 个 9 次方 ＝ 1 个 2 次方 | 1 | 1,000,000,000 | 14,031,700,978,941,361 | 61 | 118,455,481 |
| 14 | 5 个 5 次方 ＝ 1 个 7 次方 | 1 | 96 | 37,725,479,487,783 | 505 | 87 |
| 15 | 8 个 7 次方 ＝ 1 个 6 次方 | 1 | 342 | 1,600,135,042,849,344 | 137 | 342 |
| 16 | 9 个 7 次方 ＝ 1 个 10 次方 | 1 | 41 | 1,531,578,985,264,449 | 143 | 33 |
| 17 | 9 个 7 次方 ＝ 1 个 11 次方 | 1 | 39 | 96,549,157,373,046,875 | 257 | 35 |
| 18 | 11 个 9 次方 ＝ 1 个 4 次方 | 2 | 13,773 | 630,015,020,010,000 | 43 | 5,010 |
| 21 | 12 个 10 次方 ＝ 1 个 3 次方 | 3 | 419,840 | 7,325,007,203,471,329 | 36 | 194,209 |
| 22 | 11 个 11 次方 ＝ 1 个 2 次方 | 8 | 48,784,073 | 26,438,292,345,124 | 16 ×3 | 5,141,818 |
| 24 | 6 个 6 次方 ＝ 4 个 8 次方 | 2 | 14 | 316,038,498 | 26 | 11 |
| 25 | 5 个 6 次方 ＝ 4 个 8 次方 | 144 | 102 | 2,297,284,834 | 32 | 14 |
| 26 | 7 个 6 次方 ＝ 3 个 8 次方 | 4 | 14 | 220,514,307 | 24 | 11 |
| 28 | 6 个 6 次方 ＝ 5 个 10 次方 | 2 | 10 | 4,852,767,100 | 34 | 9 ×2 |
| 29 | 6 个 6 次方 ＝ 5 个 9 次方 | 1 | 13 | 7,934,621,330 | 39 | 12 |
| 30 | 4 个 5 次方 ＝ 8 个 10 次方 | 4 | 12 | 13,841,589,627 | 106 | 10 ×3 |
| 31 | 3 个 6 次方 ＝ 8 个 8 次方 | 2 | 28 | 12,230,825,762 | 48 | 17 |
| 33 | 4 个 6 次方 ＝ 8 个 10 次方 | 2 | 20 | 1,678,652,445,522 | 109 | 16 |
| 34 | 6 个 5 次方 ＝ 5 个 10 次方 | 1 | 7 | 183,495,680 | 40 | 6 |
| 35 | 4 个 6 次方 ＝ 6 个 9 次方 | 1 | 29 | 296,828,399,179 | 80 | 17 |
| 40 | 3 个 5 次方 ＝ 8 个 10 次方 | 6 | 26 | 5,033,305,138,100 | 347 | 18 |
| 41 | 4 个 5 次方 ＝ 7 个 10 次方 | 1 | 14 | 13,221,225,475 | 87 | 10 |
| 42 | 3 个 6 次方 ＝ 8 个 9 次方 | 2 | 33 | 737,524,979,571 | 95 | 19 |
| 43 | 7 个 6 次方 ＝ 4 个 9 次方 | 3 | 12 | 1,080,969,358 | 27 | 10 |
| 44 | 6 个 6 次方 ＝ 4 个 9 次方 | 1 | 16 | 11,685,206,587 | 44 | 13 |
| 47 | 2 个 4 次方 ＝ 5 个 8 次方 | 1 | 123 | 10,997,431,664,257 | 1,608 | 42 |
| 48 | 5 个 6 次方 ＝ 3 个 8 次方 | 2 | 39 | 7,009,311,873 | 40 | 17 |
| 50 | 5 个 8 次方 ＝ 7 个 10 次方 | 1 | 50 | 58,149,985,491,230,497 | 115 | 47 |
| 51 | 3 个 4 次方 ＝ 5 个 12 次方 | 3 | 12 | 1,000,260,926,033 | 977 | 10 ×3 |
| 52 | 4 个 6 次方 ＝ 5 个 9 次方 | 2 | 54 | 2,711,302,120,082 | 106 | 24 |
| 53 | 7 个 6 次方 ＝ 5 个 12 次方 | 1 | 8 | 14,102,213,234 | 46 | 7 |
| 54 | 7 个 6 次方 ＝ 3 个 9 次方 | 2 | 16 | 11,604,499,374 | 43 | 13 ×2 |
| 57 | 7 个 6 次方 ＝ 2 个 8 次方 | 1 | 25 | 133,186,858,817 | 63 | 23 |
| 58 | 7 个 8 次方 ＝ 5 个 10 次方 | 2 | 31 | 75,685,312,349,475 | 53 | 24 |

### 计算边界与复核方法 · Verification

记三项候选值为 $N_0, X_0, Y_0$。任何一个能改进或追平任一指标的解，都满足下列上界。

$$N \le M=\max(N_0, m X_0^p, k Y_0^q).$$

因为 $X \le X_0$ 时左侧至多为 $m X_0^p$，$Y \le Y_0$ 时右侧至多为 $k Y_0^q$。据此分别复查三项，保留所有同值表示。比较范围可以超过表中的常规覆盖范围，超出时只需核查仍有可能达到某一最小值的组合。

单侧题把左侧底数按非降序排列，结合部分和查表，逐一验证右底数和左侧最大底数可能改进或并列的情形。双侧题按有序底数组合拆分，匹配部分和或差，再用完整整数、最大公约数与真子和检查剔除无效组合。第 25 题另用两套方法完整复算 $N \le 102^8$，均得到 154 组正整数等式，去掉 10 组有公因子的等式后余 144 组。

Any solution improving or tying one of the candidate minima satisfies the bound above. Independent checks retained all representations that could tie or improve a minimum. The larger comparison bound does not extend the reported continuous coverage. For case 25, two enumerations through $102^8$ agreed on all 154 positive representations before the gcd filter.

## Results

**2026-12-31 · 北京时间 UTC+8**。展开分组可查看全部 242 组等式。时间列为桌面程序命中或补扫记录时间。第 05、06 题补扫的 11 组使用该批次完成时间。试跑的三组较早测试时间另见七组详例。

最小项列中，**N**、**X**、**Y** 各自标记该等式达到的最小值。带等号的标记如 **Y=** 表示该项有并列，横线表示三项均未达到最小值。64 组至少达到一项最小值，其余 178 组同样满足本原性与不可拆分条件。

Expand a group to see the equations, values and local times. A letter in the minima column marks an attained minimum. An equals sign after the letter marks a tie. A dash means none of the three minima is attained.

<details>
<summary>单侧幂和 · 01–12（34 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 01 | `13^7 + 21^7 + 28^7 + 43^7 + 49^7 + 51^7 + 51^7 + 55^7 + 64^7 = 387^5` | 8680701550707 | N X Y | 20:31:40 |
| 01 | `8^7 + 26^7 + 38^7 + 44^7 + 52^7 + 53^7 + 53^7 + 69^7 + 70^7 = 455^5` | 19501004534375 | — | 20:48:52 |
| 01 | `5^7 + 29^7 + 36^7 + 38^7 + 45^7 + 47^7 + 51^7 + 78^7 + 79^7 = 522^5` | 38757210793632 | — | 20:48:55 |
| 01 | `5^7 + 6^7 + 27^7 + 27^7 + 69^7 + 76^7 + 78^7 + 88^7 + 94^7 = 680^5` | 145393356800000 | — | 20:48:59 |
| 02 | `7^6 + 7^6 + 8^6 + 20^6 + 73^6 + 81^6 + 95^6 + 112^6 = 61^7` | 3142742836021 | N X Y | 20:49:16 |
| 03 | `4^6 + 20^6 + 37^6 + 56^6 + 65^6 + 81^6 + 91^6 + 97^6 = 13^11` | 1792160394037 | N= Y= | 20:49:32 |
| 03 | `19^6 + 30^6 + 59^6 + 76^6 + 77^6 + 77^6 + 86^6 + 95^6 = 13^11` | 1792160394037 | N= X Y= | 20:49:32 |
| 04 | `2^6 + 6^6 + 8^6 + 80^6 + 94^6 + 106^6 + 106^6 + 127^6 = 41^8` | 7984925229121 | N X Y | 20:49:55 |
| 04 | `10^6 + 16^6 + 17^6 + 36^6 + 78^6 + 102^6 + 106^6 + 144^6 = 43^8` | 11688200277601 | — | 20:49:57 |
| 04 | `18^6 + 26^6 + 30^6 + 74^6 + 81^6 + 108^6 + 130^6 + 130^6 = 43^8` | 11688200277601 | — | 20:49:56 |
| 05 | `8^6 + 55^6 + 73^6 + 100^6 + 116^6 + 143^6 + 154^6 + 194^6 = 35^9` | 78815638671875 | N= Y= | 21:24:43 |
| 05 | `14^6 + 59^6 + 124^6 + 125^6 + 143^6 + 166^6 + 166^6 + 166^6 = 35^9` | 78815638671875 | N= X Y= | 20:50:22 |
| 05 | `32^6 + 43^6 + 79^6 + 109^6 + 112^6 + 130^6 + 160^6 + 194^6 = 35^9` | 78815638671875 | N= Y= | 21:24:43 |
| 05 | `50^6 + 82^6 + 91^6 + 92^6 + 113^6 + 152^6 + 163^6 + 188^6 = 35^9` | 78815638671875 | N= Y= | 20:50:29 |
| 06 | `6^6 + 15^6 + 30^6 + 61^6 + 61^6 + 95^6 + 210^6 + 245^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `6^6 + 67^6 + 105^6 + 124^6 + 153^6 + 185^6 + 217^6 + 228^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `7^6 + 24^6 + 27^6 + 27^6 + 170^6 + 200^6 + 217^6 + 219^6 = 13^13` | 302875106592253 | N= X Y= | 20:50:51 |
| 06 | `8^6 + 21^6 + 43^6 + 53^6 + 84^6 + 207^6 + 209^6 + 228^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `9^6 + 49^6 + 66^6 + 112^6 + 114^6 + 145^6 + 213^6 + 241^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `14^6 + 33^6 + 99^6 + 127^6 + 128^6 + 167^6 + 222^6 + 231^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `18^6 + 45^6 + 49^6 + 68^6 + 139^6 + 147^6 + 148^6 + 255^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `18^6 + 46^6 + 87^6 + 153^6 + 161^6 + 196^6 + 207^6 + 227^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `20^6 + 27^6 + 30^6 + 53^6 + 63^6 + 73^6 + 96^6 + 259^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 06 | `56^6 + 57^6 + 111^6 + 117^6 + 119^6 + 142^6 + 198^6 + 247^6 = 13^13` | 302875106592253 | N= Y= | 21:24:44 |
| 07 | `11^7 + 14^7 + 18^7 + 22^7 + 37^7 + 87^7 + 96^7 + 121^7 = 868^5` | 492718224237568 | N X Y | 20:51:13 |
| 08 | `3^9 + 10^9 + 21^9 + 25^9 + 28^9 + 32^9 + 39^9 + 42^9 + 47^9 = 121303^3` | 1784903023485127 | N X Y | 20:51:36 |
| 08 | `1^9 + 6^9 + 23^9 + 32^9 + 40^9 + 45^9 + 48^9 + 50^9 + 52^9 = 192573^3` | 7141446521636517 | — | 20:51:37 |
| 08 | `1^9 + 3^9 + 12^9 + 17^9 + 23^9 + 27^9 + 40^9 + 44^9 + 64^9 = 266391^3` | 18904214846814471 | — | 20:51:38 |
| 09 | `1^8 + 2^8 + 4^8 + 32^8 + 42^8 + 54^8 + 63^8 + 65^8 + 69^8 + 69^8 = 1109^5` | 1677481467044549 | N X Y | 20:51:54 |
| 09 | `2^8 + 9^8 + 16^8 + 18^8 + 33^8 + 60^8 + 62^8 + 65^8 + 73^8 + 101^8 = 1653^5` | 12341395433243493 | — | 20:52:01 |
| 09 | `9^8 + 42^8 + 42^8 + 55^8 + 65^8 + 71^8 + 79^8 + 85^8 + 91^8 + 96^8 = 1767^5` | 17225932755353607 | — | 20:52:04 |
| 10 | `10^6 + 16^6 + 30^6 + 53^6 + 74^6 + 158^6 + 214^6 + 260^6 = 29^10` | 420707233300201 | N X Y | 20:53:43 |
| 11 | `8^7 + 23^7 + 35^7 + 47^7 + 51^7 + 62^7 + 64^7 + 77^7 + 80^7 = 33^9` | 46411484401953 | N X Y | 20:54:26 |
| 12 | `4^9 + 21^9 + 21^9 + 23^9 + 51^9 + 61^9 = 118455481^2` | 14031700978941361 | N X Y | 20:55:08 |

</details>

<details>
<summary>单侧幂和 · 14–22（17 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 14 | `115^5 + 212^5 + 266^5 + 315^5 + 505^5 = 87^7` | 37725479487783 | N X Y | 20:47:29 |
| 15 | `1^7 + 2^7 + 26^7 + 64^7 + 72^7 + 117^7 + 121^7 + 137^7 = 342^6` | 1600135042849344 | N X Y | 20:48:15 |
| 16 | `11^7 + 13^7 + 19^7 + 21^7 + 25^7 + 75^7 + 93^7 + 113^7 + 143^7 = 33^10` | 1531578985264449 | N X Y | 21:06:49 |
| 17 | `11^7 + 22^7 + 92^7 + 92^7 + 121^7 + 153^7 + 174^7 + 205^7 + 257^7 = 35^11` | 96549157373046875 | N X Y | 21:06:01 |
| 18 | `3^9 + 6^9 + 11^9 + 15^9 + 19^9 + 25^9 + 25^9 + 26^9 + 32^9 + 35^9 + 43^9 = 5010^4` | 630015020010000 | N X Y | 21:05:18 |
| 18 | `8^9 + 27^9 + 29^9 + 29^9 + 31^9 + 38^9 + 49^9 + 51^9 + 57^9 + 58^9 + 64^9 = 13773^4` | 35984393722589841 | — | 21:05:38 |
| 21 | `1^10 + 1^10 + 1^10 + 5^10 + 15^10 + 21^10 + 22^10 + 26^10 + 29^10 + 33^10 + 33^10 + 36^10 = 194209^3` | 7325007203471329 | N X Y | 21:01:58 |
| 21 | `3^10 + 3^10 + 4^10 + 4^10 + 6^10 + 26^10 + 28^10 + 32^10 + 34^10 + 34^10 + 42^10 + 45^10 = 384451^3` | 56822846377685851 | — | 21:02:36 |
| 21 | `2^10 + 4^10 + 9^10 + 11^10 + 25^10 + 25^10 + 27^10 + 28^10 + 29^10 + 34^10 + 39^10 + 47^10 = 399828^3` | 63917475495711552 | — | 21:02:39 |
| 22 | `3^11 + 3^11 + 4^11 + 4^11 + 4^11 + 7^11 + 7^11 + 12^11 + 14^11 + 14^11 + 16^11 = 5141818^2` | 26438292345124 | N X= Y | 21:01:26 |
| 22 | `3^11 + 5^11 + 7^11 + 7^11 + 7^11 + 7^11 + 10^11 + 13^11 + 14^11 + 14^11 + 16^11 = 5252755^2` | 27591435090025 | X= | 21:01:26 |
| 22 | `1^11 + 7^11 + 9^11 + 9^11 + 9^11 + 9^11 + 10^11 + 15^11 + 15^11 + 15^11 + 16^11 = 6615811^2` | 43768955187721 | X= | 21:01:26 |
| 22 | `1^11 + 1^11 + 4^11 + 4^11 + 5^11 + 6^11 + 7^11 + 8^11 + 10^11 + 11^11 + 18^11 = 8041437^2` | 64664709024969 | — | 21:01:26 |
| 22 | `4^11 + 4^11 + 4^11 + 4^11 + 6^11 + 7^11 + 12^11 + 17^11 + 17^11 + 19^11 + 21^11 = 23152903^2` | 536056917327409 | — | 21:17:27 |
| 22 | `1^11 + 1^11 + 1^11 + 5^11 + 5^11 + 5^11 + 11^11 + 11^11 + 14^11 + 17^11 + 22^11 = 24964185^2` | 623210532714225 | — | 21:17:27 |
| 22 | `1^11 + 4^11 + 5^11 + 6^11 + 10^11 + 12^11 + 13^11 + 15^11 + 17^11 + 17^11 + 24^11 = 40018874^2` | 1601510276227876 | — | 21:17:29 |
| 22 | `1^11 + 4^11 + 4^11 + 5^11 + 7^11 + 13^11 + 13^11 + 15^11 + 19^11 + 22^11 + 23^11 = 40814880^2` | 1665854429414400 | — | 21:17:30 |

</details>

<details>
<summary>双侧幂和 · 24（2 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 24 | `2^6 + 8^6 + 8^6 + 11^6 + 13^6 + 26^6 = 1^8 + 6^8 + 10^8 + 11^8` | 316038498 | N X Y | 20:31:41 |
| 24 | `2^6 + 4^6 + 13^6 + 16^6 + 20^6 + 27^6 = 1^8 + 2^8 + 9^8 + 12^8` | 473028674 | — | 20:31:41 |

</details>

<details>
<summary>五个六次方与四个八次方 · 25 · 1–48（48 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 25 | `12^6 + 17^6 + 26^6 + 31^6 + 32^6 = 2^8 + 7^8 + 13^8 + 14^8` | 2297284834 | N X Y | 20:31:41 |
| 25 | `14^6 + 14^6 + 16^6 + 26^6 + 47^6 = 2^8 + 3^8 + 10^8 + 18^8` | 11119967393 | — | 20:31:41 |
| 25 | `35^6 + 40^6 + 40^6 + 54^6 + 59^6 = 15^8 + 18^8 + 20^8 + 21^8` | 77005710562 | — | 21:28:34 |
| 25 | `22^6 + 25^6 + 27^6 + 29^6 + 73^6 = 3^8 + 9^8 + 9^8 + 25^8` | 152673990628 | — | 21:28:34 |
| 25 | `1^6 + 11^6 + 29^6 + 70^6 + 74^6 = 3^8 + 7^8 + 8^8 + 27^8` | 282452085059 | — | 21:28:34 |
| 25 | `47^6 + 47^6 + 56^6 + 76^6 + 82^6 = 8^8 + 18^8 + 21^8 + 29^8` | 549106010114 | — | 21:28:34 |
| 25 | `5^6 + 32^6 + 46^6 + 69^6 + 89^6 = 15^8 + 15^8 + 24^8 + 29^8` | 615447508387 | — | 21:28:34 |
| 25 | `36^6 + 49^6 + 55^6 + 55^6 + 96^6 = 5^8 + 12^8 + 13^8 + 31^8` | 854137140483 | — | 21:28:34 |
| 25 | `5^6 + 5^6 + 41^6 + 62^6 + 122^6 = 9^8 + 31^8 + 32^8 + 33^8` | 3358854330179 | — | 21:28:34 |
| 25 | `3^6 + 63^6 + 107^6 + 110^6 + 126^6 = 9^8 + 27^8 + 29^8 + 40^8` | 7336318996163 | — | 21:28:34 |
| 25 | `9^6 + 25^6 + 34^6 + 96^6 + 144^6 = 1^8 + 17^8 + 18^8 + 42^8` | 9700647714434 | — | 21:28:34 |
| 25 | `21^6 + 95^6 + 106^6 + 109^6 + 140^6 = 11^8 + 30^8 + 39^8 + 39^8` | 11360332879843 | — | 21:28:34 |
| 25 | `19^6 + 83^6 + 92^6 + 136^6 + 153^6 = 17^8 + 19^8 + 19^8 + 46^8` | 20088555115459 | — | 21:28:34 |
| 25 | `12^6 + 61^6 + 85^6 + 108^6 + 168^6 = 27^8 + 30^8 + 37^8 + 46^8` | 24498621222338 | — | 21:28:34 |
| 25 | `63^6 + 122^6 + 126^6 + 139^6 + 147^6 = 3^8 + 6^8 + 31^8 + 47^8` | 24664179385379 | — | 21:28:34 |
| 25 | `8^6 + 28^6 + 114^6 + 139^6 + 163^6 = 1^8 + 16^8 + 38^8 + 47^8` | 28163373767554 | — | 21:28:34 |
| 25 | `1^6 + 6^6 + 42^6 + 107^6 + 173^6 = 7^8 + 27^8 + 41^8 + 46^8` | 28314972762339 | — | 21:28:34 |
| 25 | `43^6 + 72^6 + 110^6 + 126^6 + 173^6 = 23^8 + 34^8 + 44^8 + 45^8` | 32727453906018 | — | 21:28:34 |
| 25 | `27^6 + 118^6 + 128^6 + 137^6 + 165^6 = 5^8 + 5^8 + 30^8 + 49^8` | 33889031350851 | — | 21:28:34 |
| 25 | `56^6 + 68^6 + 130^6 + 143^6 + 172^6 = 6^8 + 22^8 + 27^8 + 50^8` | 39399807089633 | — | 21:28:34 |
| 25 | `57^6 + 77^6 + 141^6 + 152^6 + 170^6 = 23^8 + 23^8 + 39^8 + 50^8` | 44571131231043 | — | 21:28:34 |
| 25 | `42^6 + 113^6 + 116^6 + 130^6 + 188^6 = 2^8 + 19^8 + 20^8 + 52^8` | 53502312094753 | — | 21:28:34 |
| 25 | `80^6 + 122^6 + 130^6 + 160^6 + 175^6 = 18^8 + 21^8 + 28^8 + 52^8` | 53886373349729 | — | 21:28:34 |
| 25 | `3^6 + 35^6 + 57^6 + 176^6 + 178^6 = 1^8 + 25^8 + 48^8 + 49^8` | 61564798889283 | — | 21:28:35 |
| 25 | `94^6 + 99^6 + 130^6 + 166^6 + 181^6 = 7^8 + 32^8 + 41^8 + 52^8` | 62544171153154 | — | 21:28:35 |
| 25 | `52^6 + 84^6 + 158^6 + 165^6 + 173^6 = 2^8 + 13^8 + 30^8 + 53^8` | 62916606142338 | — | 21:28:35 |
| 25 | `25^6 + 110^6 + 132^6 + 168^6 + 185^6 = 10^8 + 22^8 + 47^8 + 51^8` | 69634207105698 | — | 21:28:35 |
| 25 | `75^6 + 107^6 + 112^6 + 118^6 + 201^6 = 3^8 + 13^8 + 49^8 + 50^8` | 72296246306883 | — | 21:28:34 |
| 25 | `54^6 + 85^6 + 127^6 + 131^6 + 206^6 = 5^8 + 10^8 + 47^8 + 53^8` | 86071077463747 | — | 21:28:34 |
| 25 | `65^6 + 110^6 + 161^6 + 162^6 + 194^6 = 25^8 + 26^8 + 40^8 + 55^8` | 90648952845826 | — | 21:28:34 |
| 25 | `109^6 + 120^6 + 126^6 + 189^6 + 199^6 = 8^8 + 33^8 + 37^8 + 57^8` | 116348061961379 | — | 21:28:35 |
| 25 | `4^6 + 36^6 + 46^6 + 76^6 + 225^6 = 8^8 + 12^8 + 49^8 + 56^8` | 129950688902529 | — | 21:28:34 |
| 25 | `69^6 + 82^6 + 150^6 + 165^6 + 217^6 = 33^8 + 37^8 + 46^8 + 57^8` | 136395657416099 | — | 21:28:35 |
| 25 | `86^6 + 123^6 + 131^6 + 134^6 + 226^6 = 7^8 + 20^8 + 32^8 + 59^8` | 147955554996898 | — | 21:28:34 |
| 25 | `27^6 + 115^6 + 132^6 + 200^6 + 206^6 = 21^8 + 22^8 + 32^8 + 59^8` | 148022647964994 | — | 21:28:35 |
| 25 | `34^6 + 48^6 + 51^6 + 56^6 + 235^6 = 7^8 + 20^8 + 29^8 + 60^8` | 168487452177762 | — | 21:28:34 |
| 25 | `27^6 + 46^6 + 61^6 + 184^6 + 225^6 = 7^8 + 25^8 + 29^8 + 60^8` | 168614440068387 | — | 21:28:35 |
| 25 | `15^6 + 60^6 + 158^6 + 190^6 + 220^6 = 32^8 + 32^8 + 51^8 + 58^8` | 176030049543969 | — | 21:28:35 |
| 25 | `16^6 + 155^6 + 173^6 + 192^6 + 212^6 = 17^8 + 32^8 + 55^8 + 56^8` | 181557736849858 | — | 21:28:35 |
| 25 | `23^6 + 71^6 + 90^6 + 92^6 + 240^6 = 14^8 + 27^8 + 28^8 + 61^8` | 192369020321154 | — | 21:28:34 |
| 25 | `14^6 + 37^6 + 92^6 + 176^6 + 237^6 = 11^8 + 34^8 + 44^8 + 61^8` | 207541544886274 | — | 21:28:35 |
| 25 | `67^6 + 129^6 + 154^6 + 215^6 + 221^6 = 29^8 + 35^8 + 55^8 + 59^8` | 233316497298532 | — | 21:28:35 |
| 25 | `37^6 + 67^6 + 100^6 + 120^6 + 250^6 = 12^8 + 20^8 + 21^8 + 63^8` | 248219633108578 | — | 21:28:34 |
| 25 | `28^6 + 77^6 + 124^6 + 162^6 + 251^6 = 12^8 + 18^8 + 47^8 + 63^8` | 271978516871554 | — | 21:28:34 |
| 25 | `20^6 + 52^6 + 121^6 + 220^6 + 233^6 = 7^8 + 26^8 + 48^8 + 63^8` | 276543893525954 | — | 21:28:35 |
| 25 | `36^6 + 58^6 + 73^6 + 199^6 + 248^6 = 11^8 + 34^8 + 43^8 + 64^8` | 294949185252034 | — | 21:28:35 |
| 25 | `43^6 + 94^6 + 114^6 + 159^6 + 259^6 = 8^8 + 31^8 + 33^8 + 65^8` | 320904129323523 | — | 21:28:34 |
| 25 | `32^6 + 52^6 + 148^6 + 225^6 + 241^6 = 14^8 + 37^8 + 44^8 + 65^8` | 336206991758818 | — | 21:28:35 |

</details>

<details>
<summary>五个六次方与四个八次方 · 25 · 49–96（48 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 25 | `4^6 + 17^6 + 36^6 + 108^6 + 268^6 = 4^8 + 28^8 + 43^8 + 66^8` | 372106608611169 | — | 21:28:34 |
| 25 | `87^6 + 108^6 + 110^6 + 201^6 + 262^6 = 10^8 + 27^8 + 57^8 + 64^8` | 393186663359138 | — | 21:28:35 |
| 25 | `17^6 + 29^6 + 127^6 + 176^6 + 277^6 = 19^8 + 51^8 + 61^8 + 63^8` | 485648021398244 | — | 21:28:35 |
| 25 | `76^6 + 181^6 + 198^6 + 224^6 + 259^6 = 20^8 + 27^8 + 42^8 + 69^8` | 523789055961538 | — | 21:28:35 |
| 25 | `83^6 + 213^6 + 214^6 + 214^6 + 252^6 = 17^8 + 44^8 + 44^8 + 69^8` | 541901797436514 | — | 21:28:35 |
| 25 | `36^6 + 77^6 + 155^6 + 240^6 + 266^6 = 5^8 + 40^8 + 50^8 + 69^8` | 559414474819266 | — | 21:28:36 |
| 25 | `87^6 + 158^6 + 185^6 + 250^6 + 255^6 = 28^8 + 41^8 + 63^8 + 65^8` | 575163320385603 | — | 21:28:36 |
| 25 | `59^6 + 145^6 + 164^6 + 209^6 + 285^6 = 17^8 + 17^8 + 35^8 + 71^8` | 648019358151268 | — | 21:28:35 |
| 25 | `27^6 + 160^6 + 217^6 + 241^6 + 267^6 = 25^8 + 27^8 + 49^8 + 71^8` | 679421479242468 | — | 21:28:36 |
| 25 | `164^6 + 166^6 + 184^6 + 200^6 + 289^6 = 32^8 + 32^8 + 33^8 + 72^8` | 725809568182529 | — | 21:28:35 |
| 25 | `17^6 + 94^6 + 128^6 + 196^6 + 298^6 = 34^8 + 48^8 + 62^8 + 69^8` | 762103554347489 | — | 21:28:35 |
| 25 | `195^6 + 204^6 + 226^6 + 235^6 + 270^6 = 10^8 + 15^8 + 42^8 + 73^8` | 816145406781122 | — | 21:28:36 |
| 25 | `3^6 + 87^6 + 94^6 + 125^6 + 308^6 = 43^8 + 49^8 + 60^8 + 71^8` | 858636262092963 | — | 21:28:34 |
| 25 | `20^6 + 60^6 + 128^6 + 173^6 + 309^6 = 19^8 + 32^8 + 33^8 + 74^8` | 901717644012834 | — | 21:28:35 |
| 25 | `32^6 + 71^6 + 84^6 + 119^6 + 314^6 = 18^8 + 45^8 + 51^8 + 74^8` | 961788830125378 | — | 21:28:34 |
| 25 | `28^6 + 37^6 + 95^6 + 259^6 + 298^6 = 1^8 + 9^8 + 34^8 + 75^8` | 1002914987342243 | — | 21:28:36 |
| 25 | `28^6 + 91^6 + 123^6 + 183^6 + 318^6 = 17^8 + 35^8 + 54^8 + 75^8` | 1075689962877827 | — | 21:28:35 |
| 25 | `12^6 + 155^6 + 157^6 + 158^6 + 319^6 = 21^8 + 27^8 + 56^8 + 75^8` | 1098166714360483 | — | 21:28:34 |
| 25 | `81^6 + 103^6 + 196^6 + 282^6 + 297^6 = 3^8 + 6^8 + 43^8 + 77^8` | 1247424493511459 | — | 21:28:37 |
| 25 | `40^6 + 111^6 + 236^6 + 271^6 + 300^6 = 52^8 + 52^8 + 61^8 + 75^8` | 1299755920450818 | — | 21:28:37 |
| 25 | `135^6 + 144^6 + 156^6 + 162^6 + 329^6 = 44^8 + 55^8 + 65^8 + 74^8` | 1315621714610242 | — | 21:28:34 |
| 25 | `57^6 + 116^6 + 142^6 + 167^6 + 330^6 = 18^8 + 38^8 + 55^8 + 77^8` | 1323829041537378 | — | 21:28:35 |
| 25 | `63^6 + 162^6 + 178^6 + 196^6 + 335^6 = 29^8 + 30^8 + 34^8 + 79^8` | 1520050950224418 | — | 21:28:35 |
| 25 | `1^6 + 139^6 + 194^6 + 291^6 + 308^6 = 5^8 + 13^8 + 38^8 + 79^8` | 1521457418166403 | — | 21:28:37 |
| 25 | `34^6 + 171^6 + 234^6 + 256^6 + 323^6 = 32^8 + 59^8 + 68^8 + 75^8` | 1606222339276098 | — | 21:28:36 |
| 25 | `32^6 + 119^6 + 119^6 + 226^6 + 340^6 = 11^8 + 30^8 + 39^8 + 80^8` | 1683729923619362 | — | 21:28:35 |
| 25 | `186^6 + 202^6 + 221^6 + 299^6 + 304^6 = 38^8 + 47^8 + 47^8 + 80^8` | 1729691965462018 | — | 21:28:38 |
| 25 | `76^6 + 86^6 + 225^6 + 274^6 + 328^6 = 2^8 + 70^8 + 70^8 + 71^8` | 1798713731246017 | — | 21:28:37 |
| 25 | `52^6 + 107^6 + 226^6 + 259^6 + 342^6 = 16^8 + 54^8 + 57^8 + 81^8` | 2036755602270274 | — | 21:28:36 |
| 25 | `33^6 + 172^6 + 180^6 + 207^6 + 354^6 = 2^8 + 25^8 + 53^8 + 82^8` | 2106553136957218 | — | 21:28:35 |
| 25 | `7^6 + 59^6 + 88^6 + 315^6 + 328^6 = 55^8 + 56^8 + 73^8 + 77^8` | 2222647632906403 | — | 21:28:38 |
| 25 | `98^6 + 107^6 + 186^6 + 237^6 + 356^6 = 2^8 + 9^8 + 38^8 + 83^8` | 2256640067324514 | — | 21:28:36 |
| 25 | `10^6 + 13^6 + 119^6 + 252^6 + 355^6 = 19^8 + 26^8 + 41^8 + 83^8` | 2260502967995779 | — | 21:28:36 |
| 25 | `55^6 + 73^6 + 252^6 + 290^6 + 335^6 = 25^8 + 28^8 + 43^8 + 83^8` | 2264510822305603 | — | 21:28:37 |
| 25 | `15^6 + 98^6 + 185^6 + 231^6 + 358^6 = 8^8 + 23^8 + 51^8 + 83^8` | 2298138504471939 | — | 21:28:36 |
| 25 | `39^6 + 118^6 + 206^6 + 217^6 + 362^6 = 23^8 + 52^8 + 58^8 + 83^8` | 2433893353373794 | — | 21:28:35 |
| 25 | `112^6 + 118^6 + 143^6 + 206^6 + 366^6 = 24^8 + 36^8 + 43^8 + 84^8` | 2493378296581729 | — | 21:28:35 |
| 25 | `105^6 + 185^6 + 230^6 + 320^6 + 328^6 = 11^8 + 58^8 + 58^8 + 83^8` | 2508418609933954 | — | 21:28:39 |
| 25 | `133^6 + 146^6 + 228^6 + 316^6 + 333^6 = 53^8 + 54^8 + 58^8 + 83^8` | 2514916965607554 | — | 21:28:39 |
| 25 | `17^6 + 242^6 + 242^6 + 294^6 + 340^6 = 18^8 + 45^8 + 56^8 + 84^8` | 2592302368007713 | — | 21:28:38 |
| 25 | `33^6 + 62^6 + 191^6 + 241^6 + 367^6 = 11^8 + 71^8 + 73^8 + 77^8` | 2687950129046404 | — | 21:28:36 |
| 25 | `23^6 + 151^6 + 177^6 + 256^6 + 366^6 = 7^8 + 30^8 + 35^8 + 85^8` | 2727813231546051 | — | 21:28:36 |
| 25 | `84^6 + 211^6 + 235^6 + 322^6 + 334^6 = 20^8 + 34^8 + 49^8 + 85^8` | 2759949574865122 | — | 21:28:39 |
| 25 | `16^6 + 55^6 + 247^6 + 262^6 + 362^6 = 12^8 + 37^8 + 65^8 + 84^8` | 2800916633408738 | — | 21:28:36 |
| 25 | `146^6 + 176^6 + 273^6 + 319^6 + 336^6 = 7^8 + 36^8 + 62^8 + 85^8` | 2946066471647778 | — | 21:28:39 |
| 25 | `65^6 + 72^6 + 162^6 + 340^6 + 344^6 = 7^8 + 42^8 + 62^8 + 86^8` | 3220202034411969 | — | 21:28:40 |
| 25 | `83^6 + 186^6 + 187^6 + 246^6 + 378^6 = 2^8 + 23^8 + 78^8 + 81^8` | 3223212870520514 | — | 21:28:36 |
| 25 | `4^6 + 91^6 + 194^6 + 333^6 + 351^6 = 5^8 + 34^8 + 37^8 + 87^8` | 3287414989186563 | — | 21:28:40 |

</details>

<details>
<summary>五个六次方与四个八次方 · 25 · 97–144（48 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 25 | `162^6 + 217^6 + 240^6 + 281^6 + 372^6 = 20^8 + 51^8 + 58^8 + 87^8` | 3455973341725538 | — | 21:28:37 |
| 25 | `33^6 + 214^6 + 228^6 + 314^6 + 372^6 = 6^8 + 64^8 + 64^8 + 87^8` | 3845066670538049 | — | 21:28:38 |
| 25 | `152^6 + 235^6 + 253^6 + 344^6 + 350^6 = 9^8 + 18^8 + 34^8 + 89^8` | 3938385662614274 | — | 21:28:40 |
| 25 | `43^6 + 126^6 + 195^6 + 303^6 + 382^6 = 15^8 + 18^8 + 37^8 + 89^8` | 3940114868007203 | — | 21:28:38 |
| 25 | `120^6 + 163^6 + 235^6 + 296^6 + 382^6 = 16^8 + 26^8 + 49^8 + 89^8` | 3970034858303554 | — | 21:28:38 |
| 25 | `80^6 + 135^6 + 249^6 + 278^6 + 388^6 = 3^8 + 52^8 + 58^8 + 89^8` | 4118111615958114 | — | 21:28:37 |
| 25 | `207^6 + 230^6 + 272^6 + 300^6 + 380^6 = 34^8 + 43^8 + 52^8 + 90^8` | 4371605822713953 | — | 21:28:38 |
| 25 | `268^6 + 310^6 + 313^6 + 316^6 + 327^6 = 18^8 + 29^8 + 57^8 + 90^8` | 4416612523485538 | — | 21:28:39 |
| 25 | `155^6 + 202^6 + 299^6 + 322^6 + 377^6 = 72^8 + 73^8 + 75^8 + 83^8` | 4782085610732483 | — | 21:28:39 |
| 25 | `26^6 + 36^6 + 83^6 + 123^6 + 417^6 = 39^8 + 68^8 + 79^8 + 87^8` | 5261740774257539 | — | 21:28:34 |
| 25 | `114^6 + 140^6 + 223^6 + 248^6 + 415^6 = 22^8 + 46^8 + 79^8 + 89^8` | 5473800103714114 | — | 21:28:36 |
| 25 | `151^6 + 298^6 + 313^6 + 342^6 + 364^6 = 41^8 + 68^8 + 79^8 + 88^8` | 5578602222844354 | — | 21:28:40 |
| 25 | `58^6 + 77^6 + 194^6 + 197^6 + 420^6 = 5^8 + 43^8 + 68^8 + 92^8` | 5601040171697218 | — | 21:28:35 |
| 25 | `210^6 + 296^6 + 306^6 + 337^6 + 374^6 = 29^8 + 70^8 + 74^8 + 90^8` | 5780847186616737 | — | 21:28:40 |
| 25 | `27^6 + 101^6 + 112^6 + 122^6 + 425^6 = 11^8 + 55^8 + 76^8 + 91^8` | 5899294215856003 | — | 21:28:34 |
| 25 | `49^6 + 87^6 + 217^6 + 342^6 + 404^6 = 13^8 + 13^8 + 68^8 + 93^8` | 6052982967765219 | — | 21:28:40 |
| 25 | `8^6 + 106^6 + 147^6 + 180^6 + 427^6 = 56^8 + 73^8 + 84^8 + 85^8` | 6106841564941218 | — | 21:28:35 |
| 25 | `148^6 + 288^6 + 334^6 + 337^6 + 380^6 = 46^8 + 70^8 + 83^8 + 88^8` | 6445165192426273 | — | 21:28:40 |
| 25 | `105^6 + 140^6 + 318^6 + 323^6 + 403^6 = 35^8 + 51^8 + 65^8 + 94^8` | 6462354018262467 | — | 21:28:39 |
| 25 | `52^6 + 112^6 + 219^6 + 334^6 + 413^6 = 34^8 + 71^8 + 76^8 + 91^8` | 6463099388757154 | — | 21:28:40 |
| 25 | `64^6 + 81^6 + 186^6 + 384^6 + 398^6 = 52^8 + 54^8 + 75^8 + 94^8` | 7222580225672033 | — | 21:28:44 |
| 25 | `158^6 + 158^6 + 265^6 + 377^6 + 399^6 = 16^8 + 37^8 + 71^8 + 95^8` | 7283474618557603 | — | 21:28:43 |
| 25 | `43^6 + 51^6 + 146^6 + 294^6 + 434^6 = 9^8 + 40^8 + 77^8 + 94^8` | 7337979320005218 | — | 21:28:37 |
| 25 | `136^6 + 180^6 + 254^6 + 329^6 + 425^6 = 34^8 + 55^8 + 83^8 + 92^8` | 7470000695310178 | — | 21:28:39 |
| 25 | `17^6 + 174^6 + 198^6 + 225^6 + 440^6 = 32^8 + 66^8 + 79^8 + 93^8` | 7474067024454434 | — | 21:28:35 |
| 25 | `41^6 + 201^6 + 360^6 + 370^6 + 376^6 = 25^8 + 44^8 + 67^8 + 96^8` | 7634164278910818 | — | 21:28:43 |
| 25 | `83^6 + 155^6 + 240^6 + 358^6 + 418^6 = 45^8 + 45^8 + 84^8 + 92^8` | 7644577893239362 | — | 21:28:42 |
| 25 | `28^6 + 28^6 + 278^6 + 351^6 + 420^6 = 32^8 + 54^8 + 76^8 + 95^8` | 7820640573312513 | — | 21:28:41 |
| 25 | `32^6 + 224^6 + 266^6 + 343^6 + 423^6 = 7^8 + 14^8 + 22^8 + 97^8` | 7837489951804354 | — | 21:28:40 |
| 25 | `36^6 + 101^6 + 307^6 + 357^6 + 413^6 = 1^8 + 27^8 + 49^8 + 97^8` | 7870948954483044 | — | 21:28:42 |
| 25 | `40^6 + 238^6 + 303^6 + 371^6 + 405^6 = 1^8 + 58^8 + 83^8 + 93^8` | 7976173410507459 | — | 21:28:43 |
| 25 | `17^6 + 196^6 + 352^6 + 362^6 + 401^6 = 18^8 + 63^8 + 64^8 + 97^8` | 8367075371315714 | — | 21:28:42 |
| 25 | `157^6 + 168^6 + 316^6 + 335^6 + 427^6 = 19^8 + 23^8 + 25^8 + 98^8` | 8507878108256803 | — | 21:28:40 |
| 25 | `85^6 + 196^6 + 286^6 + 301^6 + 440^6 = 3^8 + 15^8 + 56^8 + 98^8` | 8604350100289058 | — | 21:28:38 |
| 25 | `154^6 + 164^6 + 314^6 + 353^6 + 426^6 = 24^8 + 65^8 + 78^8 + 96^8` | 8902765048726273 | — | 21:28:41 |
| 25 | `44^6 + 56^6 + 254^6 + 349^6 + 437^6 = 34^8 + 45^8 + 69^8 + 98^8` | 9040029519542018 | — | 21:28:41 |
| 25 | `20^6 + 107^6 + 141^6 + 148^6 + 462^6 = 7^8 + 30^8 + 77^8 + 98^8` | 9744022623130338 | — | 21:28:34 |
| 25 | `44^6 + 176^6 + 211^6 + 315^6 + 454^6 = 54^8 + 61^8 + 66^8 + 99^8` | 9851496824885314 | — | 21:28:39 |
| 25 | `199^6 + 281^6 + 344^6 + 368^6 + 416^6 = 3^8 + 25^8 + 78^8 + 98^8` | 9877897184398178 | — | 21:28:43 |
| 25 | `144^6 + 284^6 + 295^6 + 332^6 + 441^6 = 4^8 + 55^8 + 70^8 + 99^8` | 9887660982235362 | — | 21:28:40 |
| 25 | `175^6 + 258^6 + 346^6 + 396^6 + 401^6 = 15^8 + 23^8 + 52^8 + 100^8` | 10053540602407362 | — | 21:28:45 |
| 25 | `29^6 + 66^6 + 75^6 + 140^6 + 466^6 = 7^8 + 14^8 + 63^8 + 100^8` | 10248157261821378 | — | 21:28:34 |
| 25 | `2^6 + 6^6 + 126^6 + 304^6 + 465^6 = 40^8 + 60^8 + 92^8 + 93^8` | 10902522028026017 | — | 21:28:38 |
| 25 | `2^6 + 179^6 + 209^6 + 299^6 + 465^6 = 15^8 + 15^8 + 57^8 + 101^8` | 10940001339174052 | — | 21:28:38 |
| 25 | `125^6 + 153^6 + 213^6 + 222^6 + 471^6 = 11^8 + 23^8 + 65^8 + 101^8` | 11147290394515588 | — | 21:28:35 |
| 25 | `70^6 + 79^6 + 198^6 + 210^6 + 472^6 = 32^8 + 44^8 + 66^8 + 101^8` | 11203755397803489 | — | 21:28:35 |
| 25 | `233^6 + 243^6 + 275^6 + 287^6 + 464^6 = 13^8 + 13^8 + 91^8 + 95^8` | 11336731220503588 | — | 21:28:37 |
| 25 | `16^6 + 121^6 + 322^6 + 409^6 + 424^6 = 5^8 + 76^8 + 87^8 + 96^8` | 11609047293121058 | — | 21:09:43 |

</details>

<details>
<summary>双侧幂和 · 26–39（17 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 26 | `1^6 + 5^6 + 8^6 + 13^6 + 14^6 + 16^6 + 24^6 = 5^8 + 7^8 + 11^8` | 220514307 | N X Y | 20:46:51 |
| 26 | `4^6 + 13^6 + 18^6 + 21^6 + 24^6 + 24^6 + 26^6 = 1^8 + 2^8 + 13^8` | 815730978 | — | 20:46:51 |
| 26 | `2^6 + 4^6 + 14^6 + 15^6 + 25^6 + 25^6 + 26^6 = 1^8 + 5^8 + 13^8` | 816121347 | — | 20:46:51 |
| 26 | `2^6 + 8^6 + 11^6 + 15^6 + 16^6 + 24^6 + 29^6 = 3^8 + 5^8 + 13^8` | 816127907 | — | 20:46:51 |
| 28 | `3^6 + 13^6 + 16^6 + 18^6 + 19^6 + 41^6 = 1^10 + 5^10 + 7^10 + 8^10 + 9^10` | 4852767100 | N Y= | 21:17:45 |
| 28 | `17^6 + 29^6 + 30^6 + 30^6 + 33^6 + 34^6 = 5^10 + 6^10 + 7^10 + 8^10 + 9^10` | 4913233275 | X Y= | 21:17:45 |
| 29 | `6^6 + 6^6 + 22^6 + 33^6 + 38^6 + 39^6 = 9^9 + 9^9 + 10^9 + 10^9 + 12^9` | 7934621330 | N X Y | 21:17:46 |
| 30 | `6^5 + 11^5 + 54^5 + 106^5 = 2^10 + 4^10 + 4^10 + 5^10 + 6^10 + 7^10 + 9^10 + 10^10` | 13841589627 | N X Y= | 21:17:46 |
| 30 | `19^5 + 24^5 + 72^5 + 110^5 = 1^10 + 4^10 + 4^10 + 4^10 + 8^10 + 9^10 + 9^10 + 10^10` | 18050456355 | Y= | 21:17:46 |
| 30 | `21^5 + 21^5 + 84^5 + 110^5 = 2^10 + 4^10 + 4^10 + 4^10 + 5^10 + 7^10 + 10^10 + 10^10` | 20295387626 | Y= | 21:17:46 |
| 30 | `63^5 + 63^5 + 74^5 + 118^5 = 1^10 + 1^10 + 1^10 + 3^10 + 5^10 + 6^10 + 8^10 + 11^10` | 27081457278 | — | 21:17:46 |
| 31 | `7^6 + 7^6 + 48^6 = 3^8 + 4^8 + 4^8 + 10^8 + 12^8 + 12^8 + 16^8 + 17^8` | 12230825762 | N X Y | 21:17:46 |
| 31 | `25^6 + 61^6 + 77^6 = 1^8 + 3^8 + 8^8 + 9^8 + 10^8 + 20^8 + 20^8 + 26^8` | 260186895075 | — | 21:17:47 |
| 33 | `3^6 + 14^6 + 34^6 + 109^6 = 2^10 + 2^10 + 6^10 + 7^10 + 8^10 + 8^10 + 15^10 + 16^10` | 1678652445522 | N X Y | 21:17:48 |
| 33 | `47^6 + 55^6 + 94^6 + 121^6 = 1^10 + 4^10 + 4^10 + 6^10 + 9^10 + 9^10 + 14^10 + 18^10` | 3866758013731 | — | 21:17:48 |
| 34 | `2^5 + 10^5 + 24^5 + 29^5 + 35^5 + 40^5 = 4^10 + 4^10 + 6^10 + 6^10 + 6^10` | 183495680 | N X Y | 21:17:49 |
| 35 | `9^6 + 27^6 + 57^6 + 80^6 = 4^9 + 11^9 + 15^9 + 16^9 + 16^9 + 17^9` | 296828399179 | N X Y | 21:17:49 |

</details>

<details>
<summary>双侧幂和 · 40–58（28 组）</summary>

| 题号 | 等式 | 公共值 N | 最小项 | 本机时间 |
|---|---|---:|---|---|
| 40 | `50^5 + 73^5 + 347^5 = 1^10 + 7^10 + 10^10 + 10^10 + 14^10 + 15^10 + 15^10 + 18^10` | 5033305138100 | N X Y | 21:17:52 |
| 40 | `43^5 + 206^5 + 406^5 = 2^10 + 3^10 + 3^10 + 3^10 + 8^10 + 12^10 + 16^10 + 20^10` | 11402502911995 | — | 21:17:53 |
| 40 | `164^5 + 354^5 + 395^5 = 6^10 + 8^10 + 8^10 + 9^10 + 17^10 + 18^10 + 18^10 + 19^10` | 15293689345723 | — | 21:17:53 |
| 40 | `95^5 + 305^5 + 439^5 = 9^10 + 12^10 + 15^10 + 17^10 + 17^10 + 17^10 + 19^10 + 19^10` | 18952168756199 | — | 21:17:53 |
| 40 | `395^5 + 435^5 + 461^5 = 1^10 + 10^10 + 13^10 + 14^10 + 14^10 + 14^10 + 18^10 + 23^10` | 46012600897051 | — | 21:17:53 |
| 40 | `197^5 + 468^5 + 545^5 = 2^10 + 7^10 + 9^10 + 13^10 + 15^10 + 15^10 + 19^10 + 24^10` | 70829375756950 | — | 21:17:53 |
| 41 | `41^5 + 83^5 + 84^5 + 87^5 = 1^10 + 1^10 + 1^10 + 8^10 + 8^10 + 8^10 + 10^10` | 13221225475 | N X Y | 21:17:54 |
| 42 | `29^6 + 35^6 + 95^6 = 2^9 + 12^9 + 12^9 + 16^9 + 16^9 + 16^9 + 18^9 + 19^9` | 737524979571 | N X Y | 21:17:55 |
| 42 | `7^6 + 111^6 + 175^6 = 1^9 + 9^9 + 10^9 + 14^9 + 17^9 + 18^9 + 25^9 + 31^9` | 30593315060435 | — | 21:17:57 |
| 43 | `3^6 + 19^6 + 19^6 + 20^6 + 23^6 + 27^6 + 27^6 = 4^9 + 7^9 + 7^9 + 10^9` | 1080969358 | N X Y | 21:17:58 |
| 43 | `5^6 + 13^6 + 24^6 + 25^6 + 27^6 + 29^6 + 32^6 = 5^9 + 5^9 + 8^9 + 11^9` | 2496071669 | — | 21:17:58 |
| 43 | `3^6 + 6^6 + 10^6 + 24^6 + 24^6 + 35^6 + 36^6 = 7^9 + 10^9 + 10^9 + 11^9` | 4398301298 | — | 21:17:58 |
| 44 | `1^6 + 12^6 + 21^6 + 25^6 + 40^6 + 44^6 = 7^9 + 7^9 + 10^9 + 13^9` | 11685206587 | N X Y | 21:17:58 |
| 47 | `1441^4 + 1608^4 = 8^8 + 15^8 + 30^8 + 30^8 + 42^8` | 10997431664257 | N X Y | 21:18:10 |
| 48 | `1^6 + 14^6 + 30^6 + 36^6 + 40^6 = 8^8 + 8^8 + 17^8` | 7009311873 | N X Y | 21:18:21 |
| 48 | `18^6 + 18^6 + 47^6 + 58^6 + 74^6 = 5^8 + 16^8 + 26^8` | 213122422497 | — | 21:18:21 |
| 50 | `10^8 + 48^8 + 94^8 + 110^8 + 115^8 = 2^10 + 8^10 + 28^10 + 32^10 + 34^10 + 34^10 + 47^10` | 58149985491230497 | N X Y | 21:18:40 |
| 51 | `378^4 + 512^4 + 977^4 = 2^12 + 2^12 + 4^12 + 5^12 + 10^12` | 1000260926033 | N X Y= | 21:18:46 |
| 51 | `441^4 + 531^4 + 1039^4 = 1^12 + 4^12 + 5^12 + 9^12 + 10^12` | 1282690454323 | Y= | 21:18:46 |
| 51 | `379^4 + 989^4 + 1009^4 = 3^12 + 3^12 + 7^12 + 10^12 + 10^12` | 2013842350083 | Y= | 21:18:46 |
| 52 | `13^6 + 84^6 + 99^6 + 106^6 = 4^9 + 9^9 + 9^9 + 16^9 + 24^9` | 2711302120082 | N X Y | 21:18:47 |
| 52 | `33^6 + 48^6 + 141^6 + 163^6 = 3^9 + 6^9 + 16^9 + 17^9 + 31^9` | 26626939611283 | — | 21:18:51 |
| 53 | `12^6 + 14^6 + 14^6 + 29^6 + 35^6 + 36^6 + 46^6 = 2^12 + 2^12 + 4^12 + 5^12 + 7^12` | 14102213234 | N X Y | 21:19:04 |
| 54 | `7^6 + 9^6 + 9^6 + 13^6 + 30^6 + 37^6 + 45^6 = 1^9 + 10^9 + 13^9` | 11604499374 | N Y= | 21:19:05 |
| 54 | `2^6 + 2^6 + 21^6 + 27^6 + 33^6 + 39^6 + 43^6 = 4^9 + 10^9 + 13^9` | 11604761517 | X Y= | 21:19:05 |
| 57 | `10^6 + 16^6 + 24^6 + 34^6 + 56^6 + 58^6 + 63^6 = 22^8 + 23^8` | 133186858817 | N X Y | 21:19:15 |
| 58 | `6^8 + 18^8 + 30^8 + 31^8 + 39^8 + 40^8 + 53^8 = 3^10 + 11^10 + 17^10 + 20^10 + 24^10` | 75685312349475 | N X Y | 21:19:20 |
| 58 | `14^8 + 16^8 + 19^8 + 20^8 + 23^8 + 61^8 + 63^8 = 10^10 + 15^10 + 17^10 + 21^10 + 29^10` | 439989758569476 | — | 21:19:22 |

</details>

### 数表说明 · Scope

公共值相同可以有多种表示。查对公开资料时以等式两侧的幂值组合为准。例如 [OEIS A003382](https://oeis.org/A003382/b003382.txt) 记录四个正八次方的和，单独的数值不能确定左侧表示。不同题型的收录范围也有差异，可参阅 [Perrenet 幂和档案](https://powersums.jorisperrenet.com/download)。

## Examples

### 七组详例 · Seven worked examples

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
