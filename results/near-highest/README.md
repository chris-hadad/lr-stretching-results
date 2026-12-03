# Positive coefficients near the highest weight of a tensor product

How far can the target of a Littlewood–Richardson coefficient move from the sum of its inputs while one unsigned flow count still gives the entire multiplicity? The following sufficient test uses only prefix sums and adjacent gaps. It permits arbitrarily many parts. When consecutive positive prefix deficits occur in groups of at most three, it also gives a positive formula for every ordinary coefficient.

**Evidence status, 3 December 2026.** This is an informal research note with a self-contained argument. Two fresh Codex readings covered the source argument as a whole and lemma by lemma. The campaign's four-reading, two-model-family promotion remains incomplete. Formal verification, independent human review and priority remain open. Weyl projection and Steinberg's tensor-product formula are classical. [Rassart, §§1–3](https://arxiv.org/abs/math/0308101)

## The test on the original partitions

Let $\gamma,\alpha,\beta$ be partitions padded to the same length $m$, with $\gamma$ outer and $|\gamma|=|\alpha|+|\beta|$. Set $P(t)=c^{t\gamma}_{t\alpha,t\beta}$ and

$$
d_i=\sum_{h=1}^i (\alpha_h+\beta_h-\gamma_h),\qquad d_0=d_m=0.
$$

Assume the following closed inequalities at every internal cut.

$$
0\le d_i\le \min(\alpha_i-\alpha_{i+1},\,\beta_i-\beta_{i+1})\qquad(1\le i<m).
$$

Then $P(t)$ is the number of nonnegative integer flows on the directed edges $i\to j$, $1\le i<j\le m$, for which exactly $td_h$ units cross cut $h$. Let $R$ range over maximal strings of consecutive indices with $d_i>0$. The actual degree is $\sum_R |R|(|R|-1)/2$. If every string has length at most three, all ordinary monomial coefficients are strictly positive from the constant term through that degree. Parts, loads and the number of strings have no upper bound. With no positive cut the polynomial is 1.

## From Littlewood–Richardson tableaux to flows

Place a straight diagram of shape $t\alpha$ in upper rows entirely to the right of a straight diagram of shape $t\beta$ in lower rows. This disconnected skew diagram has Schur function $s_{t\alpha}s_{t\beta}$. The LR rule counts the fillings of total content $t\gamma$ whose word, read right to left by rows from the top down, has at least as many copies of each letter as of its successor at every prefix. The upper rows are forced. In row $i$ column strictness gives entries at least $i$, and an entry larger than $i$ at its right end would violate the prefix condition. Induction gives $t\alpha_i$ copies of $i$ there.

In lower row $i$, let $f_{ij}$ count the entries $j>i$. Column strictness in this straight component excludes $j<i$. The row contains $t\beta_i-\sum_{j>i}f_{ij}$ diagonal entries $i$. Summing the content equation for the first $h$ letters gives

$$
\sum_{i\le h<j} f_{ij}=td_h .
$$

Conversely, every nonnegative integral solution reconstructs the filling. Sort each lower row. Its diagonal has at least $t(\beta_i-d_i)\ge t\beta_{i+1}$ entries, so each cell above the next row is strictly smaller than the cell below. For the last row the entire diagonal is available. To check the word for letters $i,i+1$, consider the prefixes up to the end of lower row $i$. Every lower $i+1$ already read has crossed cut $i$, so at most $td_i\le t(\alpha_i-\alpha_{i+1})$ of them can have appeared. After row $i$ all copies of $i$ have already been read, and the final content is a partition. This checks both sides of each boundary, including equality. At grade zero the empty filling counts once.

Each zero cut forces every crossing edge to vanish. On a positive string with $k$ cuts, retain the edges skipping at least one vertex. Each simple edge is $td_h$ minus the retained flow crossing its cut. Thus the $k(k-1)/2$ retained coordinates on the $k+1$ vertices give the full integer lattice, including its affine translate at every grade. Small positive real values for all retained edges leave every active simple edge positive. The domain has full dimension in these coordinates, so lattice growth gives exactly the claimed degree using LR stretching polynomiality. Disjoint strings multiply independently.

## The three-cut calculation

One positive cut contributes 1. Two consecutive positive loads $a,b$ contribute $1+\min(a,b)t$. For three loads reverse the labels and arrows if necessary to write the outside loads as $a\le c$ and the middle load as $b$. The three longer edges $1\to3$, $2\to4$, $1\to4$ have multiplicities $p,q,r$. The simple edges are nonnegative exactly when

$$
p,q,r\ge0,\qquad p+r\le at,\quad p+q+r\le bt,\quad q+r\le ct.
$$

Put $h=\min(a,b,c)$, $x=(b-a)_+$, $y=(b-c)_+$, $v=(b-a-c+h)_+$ and $u=(b-a-c)_+$, where $(w)_+=\max(0,w)$. At each $0\le r\le ht$ the unrestricted triangle has $\binom{bt-r+2}{2}$ points. The two violations of the outside caps remove $\binom{xt+1}{2}$ and $\binom{yt+1}{2}$ points. Their intersection restores $\binom{(b-a-c)t+r}{2}$ when the upper argument is at least two, and zero before that. Summing these four terms gives

$$
P_R(t)=\binom{bt+3}{3}-\binom{(b-h)t+2}{3}
 -(ht+1)\left[\binom{xt+1}{2}+\binom{yt+1}{2}\right]
 +\binom{vt+1}{3}-\binom{ut}{3}.
$$

Expansion gives the two intermediate ordinary coefficients.

| Load order | Linear coefficient | Quadratic coefficient |
| --- | --- | --- |
| $b\le a\le c$ | $11b/6$ | $b^2$ |
| $a\le b\le c$ | $b+5a/6$ | $a(3b-a)/2$ |
| $a\le c\le b$, $z=b-c$ | $c+5a/6+\min(z,a)/3$ | $(3ac-(a-z)_+^2)/2$ |

Each entry is positive for positive loads. In the last row $3ac-(a-z)_+^2\ge 3ac-a^2>0$. The constant is one and the cubic is the positive volume of the three-dimensional domain. Every ordinary degree from zero through the sum of the individual degrees occurs with a positive coefficient in the product. A longer connected string still has the exact flow chart. Its ordinary signs require a further argument.

## Two checks that distinguish the result

For $\alpha=\beta=(8,7,4,2,2,1,0)$ and $\gamma=(15,12,9,6,3,2,1)$ the loads are $(1,3,2,0,1,1)$. The zero at the fourth cut separates a three-cut factor from a two-cut factor. Their product is $\binom{t+2}{2}(1+5t/3)(1+t)$, of degree four. The original skew-tableau counts at grades one and two are 16 and 78.

Taking a raw weight coefficient in $s_{t\alpha}s_{t\beta}$ can give the wrong multiplicity. For $\alpha=\beta=(3,2,1,0)$ and $\gamma=(5,4,2,1)$ the loads are $(1,1,1)$ and the flow simplex gives $\binom{t+3}{3}$. At grade one the raw weight occurs 18 times. To extract the highest-weight multiplicity multiply the product of characters by $\prod_{i<j}(1-x_j/x_i)$ before taking the coefficient of $x^\gamma$. Of the 24 permutations of $\delta=(3,2,1,0)$, the five nonzero signed terms for the target $\gamma+\delta-w\delta$ are $18,-6,-4,-6,+2$, summing to 4. This distinction occurs on the complete original, already at grade one.

One complete original outside the gap test has

$$
\gamma=(30,30,22,21,21,21,12,9),\quad
\alpha=(16,15,15,15,6,6,0,0),\quad
\beta=(21,21,15,12,12,9,3,0).
$$

Its loads are $(7,13,21,27,24,18,9)$. The all-simple-edge solution has $f_{45}=27t$, more than the $12t$ places in the fourth lower row at every positive grade. This proves that the relaxed flow set strictly contains the physical fillings here. The direct LR count at grade one is 922. This example isolates a missing constraint when the gap test fails.

## Reproduction

From the repository root, run the following with Python 3.10 or later. The checker independently counts the literal skew tableaux on the displayed examples, enumerates all 24 Weyl partners at grade one and compares the cubic formula to full three-edge enumeration for all ordered load triples in $\{1,2,3,4\}^3$ at grades zero through four. The finite checks exercise the argument and its endpoints. The proof supplies its quantifiers. [Checker](reproduce.py) · [Provenance](SOURCE-MAP.json)

```sh
python3 -B results/near-highest/reproduce.py
```
