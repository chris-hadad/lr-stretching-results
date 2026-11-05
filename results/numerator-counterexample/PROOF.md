# The rank-eight witness and its full counting lattice

Use λ outer. The raw partitions are

```math
\lambda=(4,4,3,3,2,2,1,1),\quad
\mu=(3,3,2,2,1,1),\quad \nu=(2,2,2,1,1).
```

They are balanced: 20=12+8. Set n=8. On the triangular grid i,j≥0, i+j≤8, fix

```math
h(i,0)=\sum_{a\le i}\lambda_a,\quad
h(0,j)=\sum_{a\le j}\mu_a,\quad
h(i,8-i)=|\mu|+\sum_{a\le i}\nu_a.
```

Pad the partitions with zeros. All 21 interior labels are variables. At each i,j≥0 with i+j≤6 retain all three rhombi:

```math
\begin{aligned}
R_1(i,j)&: h(i+1,j)+h(i,j+1)-h(i,j)-h(i+1,j+1)\ge0,\\
R_2(i,j)&: h(i+1,j)+h(i+1,j+1)-h(i,j+1)-h(i+2,j)\ge0,\\
R_3(i,j)&: h(i,j+1)+h(i+1,j+1)-h(i+1,j)-h(i,j+2)\ge0.
\end{aligned}
```

This gives the complete 84-row hive, not a selected face or subpolytope. The hive/LR correspondence and LR polynomiality are classical inputs; [KTT 2006, pp. 1–3](https://www.mat.univie.ac.at/~slc/wpapers/s54Akitoto1.pdf) states the conventions and separate conjectures. The [March 2004 Rassart author edition](https://pi.math.cornell.edu/~rassart/pub/LRstretch.pdf) gives the sharp total-degree statement; older arXiv editions differ.

## Dimension and saturation

The [certificate](anc/rank8-dimension-certificate.json) lists 35 rows, strictly positive rational multipliers and a relative-interior point. Rows are ordered by increasing i, increasing j, then R1,R2,R3. Their positive weighted sum is the zero affine inequality. Since all slacks are nonnegative, each listed row is forced to equality on the whole hive. Their coefficient matrix has rank 15. The supplied point makes exactly those rows zero and every other row strictly positive. Consequently the affine hull has dimension 21−15=6; no dimension estimate or floating-point tolerance enters the proof.

An explicit saturated chart uses free coordinates (x22,x23,x31,x32,x33,x43), with

```math
\begin{gathered}
x_{11}=7,\ x_{14}=13,\ x_{15}=14,\ x_{16}=14,\ x_{25}=16,\\
x_{41}=16,\ x_{51}=18,\ x_{52}=19,\ x_{61}=19,\\
x_{21}=x_{31}-3,\ x_{12}=x_{31}-4,\ x_{13}=x_{31}-2,\\
x_{34}=x_{43}-1,\ x_{42}=x_{43}-1,\ x_{24}=x_{43}-3.
\end{gathered}
```

The offset is integral and the inverse selects original integer coordinates. Thus this is the whole affine lattice, with no missing residue or index. At stretch t the constants scale by t. A strict relative-interior point has free coordinates (64,72,68,77,84,93)/5. The checker proves the displayed chart is exactly the solution set of the forced equations. Ehrhart degree equals affine dimension, and LR polynomiality makes the stretching function a polynomial of exact degree six.

## The six tableaux

The skew diagram has one box in each row, in columns 4,4,3,3,2,2,1,1. Its LR tableaux are lattice words of content (2,2,2,1,1), with strict inequalities in positions (1,2), (3,4), (5,6), (7,8). The first two letters must be 12; the third is 1 or 3. Completing these two cases with the lattice and column conditions gives exactly

```text
12123435  12132345  12132435  12134523  12341235  12341523
```

The independent tableau counter implements these conditions directly. Therefore P(1)=6. Multiplication by (1−z)^7 gives G1=P(1)−7P(0)=−1, since P(0)=1. This already refutes numerator nonnegativity. A lattice polytope of dimension six has at least seven lattice vertices, so no lattice polytope has this Ehrhart polynomial.

## Reconstructing the entire polynomial

The tableau counter and the independently generated full-hive counter agree at

```text
t:    0  1   2   3    4    5    6     7     8     9    10    11     12
P(t): 1  6  22  63  154  336  672  1254  2211  3718  6006  9373  14196
```

The hive counter projects the exact inequalities by Fourier–Motzkin elimination and enumerates the original integer free coordinates with exact interval bounds. Projection supplies bounds only; every full assignment obeys the complete original system. It is independent of the tableau recurrence.

The seven determining values and degree six prove

```math
P(t)=1+\frac94t+\frac{331}{180}t^2+\frac{35}{48}t^3+
\frac{23}{144}t^4+\frac1{48}t^5+\frac1{720}t^6.
```

Equivalently P(t)=C(t+6,6)−C(t+5,6)+C(t+4,6). The binomial-series identity gives G(z)=1−z+z². The six unused values check the reconstruction. Positive ordinary coefficients and a negative numerator coefficient are different statements; this witness leaves ordinary KTT positivity intact.

The same complete polynomial has c1=9/4 < H6=49/20. Therefore a proposed universal lower bound c1≥H_d for every nonempty hive of actual degree d also fails on this witness. This conclusion requires no chamber-ray classification and makes no minimum-rank assertion for that separate obstruction.

The same numerator contradicts the type-A PH3 formulation in [GCT VI, Hypothesis 1.2.6, printed p. 15](https://arxiv.org/pdf/0704.0229v4). The balanced total size fixes the unique determinant shift when restricting these GL8 tensor factors to SL8, and that shift scales with t. This is a numerator statement, distinct from type-A ordinary-coefficient positivity and from the type-C PH2/SH claims.
