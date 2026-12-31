# Divisibility-Minimal Solutions of $\sum x_i^6=y^5$

[English PDF](divisibility-minimal-en.pdf) · [中文全文](README.md) · [中文 PDF](divisibility-minimal.pdf) · 1 January 2027

**Abstract.** A common factor of the bases need not allow a reduction to a smaller solution. We study sums of $k$ positive sixth powers equal to a fifth power, allowing repeated bases and ignoring order. We determine the least right-hand bases for five and eighteen terms and exhibit an eighteen-term solution with exactly two strict predecessors. All three have gcd 2. We also construct infinitely many eighteen-term solutions with gcd 2 that admit no further reduction by taking divisors coordinate by coordinate.

## 1  Two notions of reduction

Write a solution as $A=(x_1,\ldots,x_k\,;y)$, where

$$x_1^6+\cdots+x_k^6=y^5,\qquad g=\gcd(x_1,\ldots,x_k).$$

A solution is **primitive** if $g=1$. Every prime dividing $g$ also divides $y$, so including the right-hand base in the gcd leaves this criterion unchanged.

**Proportional reduction.** Dividing each left-hand base by $h^5$ and the right-hand base by $h^6$ divides both sides by $h^{30}$. A solution is *weight-minimal* if the only admissible positive integer is $h=1$. Equivalently, the weighted gcd for weights $(5,\ldots,5,6)$ is 1 [1].

**Coordinatewise divisibility.** One solution lies below another if, after reordering the left-hand terms, each of its bases divides the corresponding base of the other solution, including on the right. We call a solution **divisibility-minimal** if no distinct solution lies below it. Comparisons include both primitive and nonprimitive solutions. All nonprimitive examples in Section 3 pass this stronger test.

By positivity, any strict reduction decreases the right-hand base. Thus every sequence of strict reductions terminates. Its endpoint may depend on the divisors chosen.

> A global minimum compares all solutions of the same equation. Divisibility-minimality compares only solutions below the given one and need not imply a global minimum.

## 2  A unique representative for each ratio

Fix a positive integer vector $u=(u_1,\ldots,u_k)$ of gcd 1 and put $S=\sum u_i^6$. For $x_i=t u_i$, we seek positive integers $t$ for which $t^6 S$ is a perfect fifth power. For each prime $\ell$, set $e_\ell=v_\ell(S)$ and let $[a]_5$ denote the least nonnegative residue of $a$ modulo 5. Define

$$T=\prod_{\ell\mid S}\ell^{[-e_\ell]_5},\qquad Y=(T^6 S)^{1/5}.$$

**Proposition 1.** The solutions with this ratio are precisely $x_i=T u_i h^5,\ y=Yh^6$ for positive integers $h$.

**Proof.** Since the entries of $u$ have gcd 1, any positive rational multiplier taking $u$ to an integer vector must be integral. The prime exponents satisfy $6v_\ell(t)+e_\ell\equiv0\pmod5$. As $6\equiv1\pmod5$, the least nonnegative exponent is $[-e_\ell]_5$. All other choices add a nonnegative multiple of 5. Combining the prime powers gives the formula. $\square$

The usual homogeneous scaling construction [2] gives $x_i=S^4u_i,\ y=S^5$. The formula above singles out the unique weight-minimal representative of the ratio. We have $T=1$ precisely when $S$ is itself a perfect fifth power.

## 3  Least right-hand bases

Each minimum is attained uniquely up to permutation. Coefficients denote multiplicities.

| Class | Representation attaining the minimum | Least y | Gcd g |
|---|---|---:|---:|
| Five terms, all positive solutions | $5\cdot625^6=3125^5$ | 3125 | 625 |
| Eighteen terms, all positive solutions | $17\cdot3^6+6^6=9^5$ | 9 | 3 |
| Eighteen terms, $g=2$ | $3\cdot2^6+7\cdot4^6+5\cdot6^6+3\cdot8^6=16^5$ | 16 | 2 |

The first equality follows directly from $1+6\cdot4=5\cdot5$. What requires proof is that no smaller right-hand base is possible even when the five bases vary freely. We make no novelty claim for this identity.

## 4  Completeness of the finite searches

### Five terms

The known representation at $y=3125$ reduces the search to $1\le y\le3125$. Split the search by the exact gcd $g$ and write $x_i=g u_i$. Then $g^6\mid y^5$ and $5g^6\le y^5$. Put $R=y^5/g^6$. The entries $u_i$ have gcd 1, and sixth powers modulo 7, 8 and 9 take only the values 0 and 1. Hence

$$R\bmod m\in\{1,2,3,4,5\},\qquad m\in\{7,8,9\}.$$

A term vanishes modulo 7, 8 or 9 precisely when its base is divisible by 7, 2 or 3, respectively. For each modulus at least one term is nonzero. This leaves 373 candidates $y$ for $g=1$ and 85 pairs $(y,g)$ for $g>1$.

Sort the normalized bases as $a\le b\le c\le d\le e$. Tabulate $a^6+b^6$, retaining every pair for each sum. If $j$ terms remain with required sum $U$, their largest base $t$ satisfies

$$\lceil U/j\rceil\le t^6\le U-j+1.$$

Enumerate $e,d,c$ in turn and look up all pairs giving the exact remainder. Require $b\le c$ and gcd 1 for the five bases. The additional test on pair sums modulo 7, 8 and 9 discards only residues outside $\{0,1,2\}$. All these conditions are necessary. No primitive solution occurs for $1\le y\le3125$. The only nonprimitive result has all five bases equal to 625.

### Eighteen terms

For $1\le y\le16$, every left-hand base is at most 10 since $11^6>16^5$. Select bases in nonincreasing order using the same bounds on the remaining sum. Counting each representation once gives $y$ values $9,12,16,16,16$. Only the two eighteen-term solutions in the table have gcd greater than 1.

Both global minima are necessarily divisibility-minimal. The solution at $y=16$ with $g=2$ also admits no reduction, even without the gcd restriction. All proper divisors $1,2,4,8$ are below 9.

## 5  Minimality beyond the least value

Consider another eighteen-term solution with left-hand gcd 2.

$$8\cdot26^6+8\cdot18^6+44^6+8^6=100^5.$$

The right-hand base 100 exceeds the minimum 16 for the same gcd. Any strict reduction must have a right-hand base among $1,2,4,5,10,20,25,50$. Starting with $D_0=\{0\}$, compute

$$D_j=\{s+b^6:s\in D_{j-1},\ b\mid x_j,\ b>0\}.$$

Positivity allows us to discard partial sums above $50^5$. The final set contains none of the fifth powers of the eight candidates. The test allows distinct copies of the same base to take different divisors.

### One solution with two distinct endpoints

Multiply the left-hand bases of the solution at $y=9$ by $2^5$ and its right-hand base by $2^6$. This gives

$$17\cdot96^6+192^6=576^5.$$

**First reduction.** Divide all left-hand bases by 32 and the right-hand base by 64 to recover the solution at $y=9$.

**Second reduction.** Each of 2, 4, 6 and 8 divides both 96 and 192. Choose these divisors with the multiplicities in the last row of the table in Section 3 and take $16\mid576$ on the right. This gives the solution at $y=16$.

Both endpoints are divisibility-minimal, and neither 9 nor 16 divides the other. Thus a solution can have several minimal representatives under coordinatewise divisibility. Any description in terms of generators must allow more than one generator for the same solution.

### Distinguishing the two reductions

Let $r=(1,1,2,2,4,5,5,5,5,5,7,10)$. Since $\sum r_i^6=12\cdot10^5$ and $12\cdot648^6=3888^5$, we have $\sum(648r_i)^6=38880^5$. The gcd $648=2^3 3^4$ has no fifth-power divisor greater than 1. This solution is weight-minimal, yet we can divide each left-hand base by $r_i$ and the right-hand base by 10. This example distinguishes the definitions and is excluded from the table of minima.

## 6  An infinite family with eighteen terms and gcd 2

**Theorem 2.** Each prime $p\equiv53\pmod{252}$ yields a divisibility-minimal solution with eighteen terms, left-hand gcd exactly 2 and right-hand base $100p^3$. These solutions give infinitely many distinct ratios in lowest terms.

**Construction.** Since $p\equiv1\pmod4$, the two-square theorem gives $p=a^2+b^2$ with $\gcd(a,b)=1$. In the Gaussian integers, set

$$X+iY=(-9+13i)(a+bi)^5.$$

Take eight copies each of $2|X|$ and $2|Y|$, together with one copy each of $2|X+Y|$ and $2|X-Y|$. Direct expansion gives the identity below. It also follows from Reznick [3], equation (2.8), with $s=3,\ \theta=0$.

$$8X^6+8Y^6+(X+Y)^6+(X-Y)^6=10(X^2+Y^2)^3.$$

Since $X^2+Y^2=250p^5$, the scaled sixth powers sum to $2^6\cdot10(250p^5)^3=(100p^3)^5$.

If a prime $\ell$ divides both $X,Y$, then $\ell^2\mid250p^5$. This excludes 2. Modulo 5, $a+bi$ is a unit and $-9+13i$ is nonzero, excluding 5. Only $\ell=p$ remains. Modulo $p$, send $i$ to $a/b$. This defines a ring homomorphism since the image squares to $-1$. Then $a+bi$ maps to $2a\ne0$, and the constant factor has norm 250, coprime to $p$. The product has nonzero image, a contradiction.

Thus $X,Y$ are coprime. If any of $X,Y,X+Y,X-Y$ vanished, coprimality would force the norm to be at most 2, again a contradiction. All left-hand bases are positive with gcd exactly 2.

**Example.** Taking $p=53=7^2+2^2$ gives

$$8\cdot588818^6+8\cdot267374^6+856192^6+321444^6=14887700^5.$$

## 7  Divisibility-minimality of the entire family

Put $y=100p^3$. Then $y\equiv2\pmod7$ and $y\equiv-1\pmod9$. For either prime 3 or 7, at most one of $X,Y,X+Y,X-Y$ is divisible by that prime. Otherwise it would divide both $X,Y$. Among the eighteen bases the number of units can therefore only be 18, 17 or 10.

Modulo 7, $y^5\equiv4$, so only 18 works. Modulo 9, $y^5\equiv-1$, so only 17 works. Thus no left-hand base is divisible by 7, and precisely one is divisible by 3.

Suppose taking divisors gives another solution with right-hand base $z\mid y$. Taking divisors cannot introduce factors of 7 or 3. If the one multiple of 3 lost that factor, we would have $z^5\equiv18\equiv0\pmod9$, contradicting $3\nmid y$. Hence

$$z^5\equiv18\pmod7,\qquad z^5\equiv17\pmod9.$$

Both unit groups have order 6, so raising to the fifth power is bijective. Thus $z\equiv2\pmod7$ and $z\equiv-1\pmod9$.

Write $z=dp^j$, with $d\mid100$ and $0\le j\le3$. Since $p\equiv-1\pmod9$ and no divisor of 100 is congruent to $-1$ modulo 9, $j$ must be odd and $d\in\{1,10,100\}$.

| Exponent | Necessary condition modulo 7 | Possible d |
|---|---|---|
| $j=1$ | $4d\equiv2$, hence $d\equiv4$ | None |
| $j=3$ | $4^3d\equiv2$, hence $d\equiv2$ | 100 |

Consequently $z=100p^3=y$. No left-hand base can increase, so equality forces every base to remain unchanged. This proves divisibility-minimality. Since $\gcd(53,252)=1$, Dirichlet’s theorem [4] supplies infinitely many primes in this class. The right-hand base increases strictly with the prime while the gcd stays fixed, so the reduced ratios are distinct. $\square$

This proof applies to the stated residue class. It leaves open both the least number of terms admitting such an infinite family and the existence of a primitive five-term solution.

## 8  Exactly two endpoints with gcd 2

Section 5 gives two reductions from $y=576$ without classifying all endpoints. For a different solution we can determine **every** solution strictly below it. We call each such solution a *strict predecessor*.

**Theorem 3.** For $\sum_{i=1}^{18}x_i^6=y^5$, the solution $U$ below has exactly two strict predecessors, $A$ and $B$. Both are divisibility-minimal, so they are the only endpoints. All three rows have left-hand gcd 2. We allow repetitions, ignore order and impose no gcd condition on potential predecessors.

| Row | Positions 1–6 | Positions 7–12 | Positions 13–18 | Right base |
|---|---|---|---|---:|
| $U$ | 56, 52, 42, 40, 34, 20 | 10, 8, 6, 6, 6, 12 | 12, 12, 18, 18, 16, 16 | 144 |
| $A$ | 8, 4, 6, 8, 2, 4 | 2, 8, 6, 6, 6, 4 | 4, 4, 6, 2, 4, 4 | 16 |
| $B$ | 2, 26, 6, 20, 34, 2 | 2, 2, 6, 6, 6, 6 | 6, 6, 6, 6, 16, 2 | 72 |

**Proof.** The positions in the table exhibit valid matchings. Each entry of $A$ or $B$ divides the corresponding entry of $U$, and both 16 and 72 are proper divisors of 144. The sixth powers in the three rows sum to $61\,917\,364\,224$, $1\,048\,576$ and $1\,934\,917\,632$, respectively. Each sum is the fifth power of the stated right-hand base.

### Counting all choices

Label the eighteen positions of $U$ and denote their bases by $u_i$. Choosing a positive divisor $d$ of $u_i$ contributes $d^6$ to the sum. Form the polynomial

$$P(t)=\prod_{i=1}^{18}\left(\sum_{d\mid u_i}t^{d^6}\right).$$

For each positive proper divisor $z$ of 144, the coefficient $[t^{z^5}]P(t)$ counts labeled divisor vectors with right-hand base $z$. Every strict predecessor admits at least one matching, so this counts all of them. Different assignments of the same multiset to labeled positions may contribute several times.

| Right-hand base $z$ | Coefficient for each $z$ | Multisets for each $z$ |
|---|---:|---:|
| 1, 2, 3, 4, 6, 8, 9, 12 | 0 | 0 |
| 16 | 60 | 1 |
| 18, 24, 36, 48 | 0 | 0 |
| 72 | 4 | 1 |

### Exact coefficient computation

[verify_exact144.py](verify_exact144.py) generates the candidates from $U$ alone. To reduce the number of distinct partial sums, order the $u_i$ by increasing size, retaining their labels. Let $C_j(s)$ count the assignments to the first $j$ positions with sixth-power sum $s$. Start with $C_0(0)=1$ and $C_0(s)=0$ otherwise. For the first eleven positions use

$$C_j(s)=\sum_{d\mid u_j} C_{j-1}(s-d^6).$$

For each $z$, start with $s=z^5$ and enumerate divisors in the last seven positions in reverse order, subtracting each sixth power. With $j$ positions left, a completion requires $j\le s\le\sum_{i=1}^{j}u_i^6$. At $j=11$, look up $C_{11}(s)$. Summing these counts over all choices for the last seven positions gives the required coefficient. Backtrack through the recurrence for every positive count, restore the original labels and check each vector before grouping by sorted entries. All counts use exact integers.

### Accounting for both positive coefficients

**Right-hand base 16.** In $A$ there are three 8s, seven 4s, five 6s and three 2s. The 8s and 4s must occupy all ten multiples of 4 in $U$. Five of these admit an 8. Of the eight remaining positions, six admit a 6, namely 42, the three 6s and the two 18s. Fill the rest with 2s. This gives $\binom{5}{3}\binom{6}{5}=60$ labeled vectors.

**Right-hand base 72.** The nine 6s in $B$ occupy all nine multiples of 3 in $U$. The entries 34 and 26 must go to 34 and 52, respectively. The 20 can go to either 20 or 40, and the 16 to either copy of 16. The other five entries are 2s. This gives $2\cdot2=4$ vectors.

These counts exhaust the two nonzero coefficients. Matchings compose, so any further reduction of $A$ or $B$ would also be strictly below $U$. Since $16\nmid72$ and $72\nmid16$, neither predecessor lies below the other. Both are therefore divisibility-minimal. $\square$

A gcd of 2 is too small to allow division by any $h^5$ with $h>1$. All three rows are weight-minimal, yet $U$ admits a coordinatewise reduction. Neither endpoint attains the global minimum 9 of Section 3. This example leaves open whether 144 is the least right-hand base with this property and whether infinitely many solutions have exactly two endpoints.

## 9  Verification and references

### Computational evidence

The integer computations require Python 3.9 or later and no third-party packages. Leave assertion checks enabled. The computations verify finite claims and identities. Sections 6 and 7 prove infinitude.

| Program | Scope |
|---|---|
| [verify_special.py](verify_special.py) | Nonprimitive five-term solutions, all eighteen-term solutions through 16, divisibility tests and the twelve-term counterexample |
| [verify_primitive_five.py](verify_primitive_five.py) | Primitive five-term search through 3125, including every candidate surviving the congruence tests |
| [verify_eighteen.py](verify_eighteen.py) | Two reductions from the solution at 576, the prime congruences, the finite residue table and the family example |
| [verify_exact144.py](verify_exact144.py) | All strict predecessors of the row $U$ at 144, with labeled counts and matchings |

The five-term representation with equal bases is elementary. The computation establishes its minimality among all positive integer bases. The twelve-term identity and the example with right-hand base 576 illustrate how reductions work. We make no claim of priority. The identities from the literature, the weighted gcd and the theorem on primes in arithmetic progressions are established results.

### References

[1] L. Beshaj, J. Gutierrez, T. Shaska. [Weighted greatest common divisors and weighted heights](https://arxiv.org/pdf/1902.06563#page=4). See the prime-by-prime formula for the weighted gcd. We define coordinatewise divisibility in Section 1 of the present paper.

[2] H. Darmon, A. Granville. [On the equations $z^m=F(x,y)$ and $Ax^p+By^q=Cz^r$](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=7). Bulletin of the London Mathematical Society 27 (1995), 513–543. See §1.1 for homogeneous scaling.

[3] B. Reznick. [Linearly dependent powers of binary quadratic forms](https://arxiv.org/pdf/1903.11569#page=9). Pacific Journal of Mathematics 303 (2019), 729–755. See equation (2.8).

[4] P. G. L. Dirichlet. [There are infinitely many prime numbers in all arithmetic progressions with first term and difference coprime](https://arxiv.org/abs/0808.1408). 1837. English translation by R. Stephan.
