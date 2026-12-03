# Complete examples and the limits of sign transfer

These two examples distinguish a negative gain between positive LR polynomials from a negative polynomial of an auxiliary integral polytope. Neither supplies an ordinary-negative LR polynomial.

For a later operation on the outer partition, a rank-eight one-box move reverses its quadratic change between adjacent gap parameters at fixed degree 11. At rank eleven the same directed move on the matched examples reverses the cubic while the quadratic change stays negative. The linked data retain both complete polynomials at every step. [Exact originals and replay](../research-progress/SEARCH-EVIDENCE.md)

## A complete LR content-transfer gain

Keep the outer and first inner partitions fixed:

```math
\lambda=(31,26,21,16,2),\qquad \mu=(16,11,6,1,0).
```

Take second inners A=(29,15,11,7), B=(29,16,10,7), and the additional control C=(29,16,11,6). All are balanced with the same outer (total 96=34+62). Their complete degree-six polynomials, in ascending order, are:

| Parent | Complete coefficients |
| --- | --- |
| A | 1, 461/60, 1013/40, 1057/24, 1001/24, 811/40, 119/30 |
| B | 1, 473/60, 3089/120, 87/2, 159/4, 1117/60, 421/120 |
| C | 1, 163/20, 10187/360, 307/6, 1793/36, 1481/60, 1763/360 |

Every entry is positive, but

```math
P_A(t)-P_B(t)=-\frac15t-\frac5{12}t^2+\frac{13}{24}t^3+
\frac{47}{24}t^4+\frac{199}{120}t^5+\frac{11}{24}t^6.
```

Thus this content transfer does not preserve coefficientwise order. The negative entries belong to the **complete difference**, while both complete endpoints remain positive.

The [data](data/content-gain.json) retain all three raw triples, whole vectors and determining/check values. The independent reconstruction is

```sh
sage -python results/compensation-examples/code/reproduce_content_gain.py /path/to/new-output
```

It uses installed SageMath/lrcalc for bare-triple counts and a separate complete interval enumeration, with exact rational interpolation. Values t=0,...,6 determine each polynomial under the rank-five hive degree bound six; t=7,8 are checks not used in that fit. Those grades were used in earlier research too and are not advertised as globally new holdouts. All three parents and the entire difference are retained.

Here is the complete interval model. At stretch t choose nonnegative x,y,z,b,c,e with

```math
x+y+z+b+c+e=3t,\qquad t\le b+c+e\le2t.
```

For A, B, C respectively set (βb,βc,βe)=(1,0,0),(0,1,0),(0,0,1), and B=b+tβb, C=c+tβc, E=e+tβe. The integer fibre is

```math
\begin{aligned}
L&=\max(0,y-x,t-C-x,y+C-t,t-x-B+y-z,y-2t+E),\\
q&=\min(y-x,t-x-B,y-2t+E),\qquad L\le p\le5t+q.
\end{aligned}
```

The first four tableau rows, listing the multiplicities of letters 1,2,3,4, are

```math
(15t,0,0,0),\quad(5t-x,10t+x,0,0),\quad
(5t-y,p,10t+y-p,0),\quad
(5t-z,6t-x-p-B,t-y-C+p,7t-E).
```

The last row is (2t−b−c−e,b,c,e). Their row sums and contents are exactly the stated raw triple. Substitution of every adjacent-column inequality and every worst reading-word ballot prefix gives the displayed max/min interval; the first tail-column condition is b+c+e≥t. Remaining tail slacks follow from the complete total and b+c+e≤2t. No tail label, endpoint or returned interval term is discarded. Each upper offset appears among the lower forms, and direct simplex bounds give 0≤L−q≤5t, so the fibre size is 5t+1+q−L, without clipping. Projection and reconstruction are integral inverses; eliminating z leaves six integer coordinates. At t=1, x=y=z=b=c=e=1/2 and p=2 give a relative-interior point in each case, proving the exact dimension six. This supplies the full model and counting lattice, separately from the bare-triple engine.

## A whole negative Ehrhart polynomial with no LR identification

For positive integers k,l define the entire polytope in the **original lattice Z4**, with coordinates (x,y,z,w), by

```math
v=2x+y,\quad b=-x+2y,\qquad
|w|\le5k+v,\quad |z|\le5k-v,\quad |b|\le5l.
```

It is a tetrahedron times an interval after the displayed invertible real change of coordinates. Its eight vertices are

```math
(-2k-\sigma l,-k+2\sigma l,10\tau k,0),\qquad
(2k-\sigma l,k+2\sigma l,0,10\tau k),\quad \sigma,\tau\in\{-1,1\}.
```

They are integral; the origin is strict, so dimension is four. To retain the full original normal inventory, include every vector (2a,b,c,0), (2a,b,0,c), (a,2b,0,0), (a,b,0,0), with independent signs. The eighteen additional rows have support 100(k+l). The effective bounds imply |x|≤2k+l, |y|≤k+2l, |z|,|w|≤10k, hence every additional normal is bounded by 15k+5l<100(k+l). These rows are uniformly redundant by proof, not silently omitted contributions.

The inverse is x=(2v−b)/5, y=(v+2b)/5. Thus the transformed counting lattice is precisely b=2v mod 5; a product-lattice count divided by five is incorrect. Put K=kt, L=lt and f(v)=(10K+1)^2−4v^2. Counting **all** b,z,w gives

```math
E_{k,l}(t)=2L\sum_{v=-5K}^{5K}f(v)+\sum_{j=-K}^{K}f(5j).
```

The residue-zero extra term includes both interval endpoints. Summing squares yields, for every integer t≥0,

```math
E_{k,l}(t)=1+(2l-34k/3)t+(40k^2+140kl/3)t^2
 +(400k^3/3+400k^2l)t^3+(4000k^3l/3)t^4.
```

At k=l=1 its complete vector is (1,−28/3,260/3,1600/3,4000/3), and E(1)=1945. The linear coefficient is negative exactly when 3l<17k. The genuine Z7 product with [−q,q]^3 has polynomial E(t)(1+2qt)^3 and linear coefficient −34k/3+2l+6q. At unit parameters its whole vector is (1,−10/3,128/3,2848/3,16496/3,45280/3,60800/3,32000/3), with count 52515 at one.

The base has four primitive edges of length 20k, eight of length 2k and four of length 2l. Relative to the twelve tetrahedral edges, the full outside fraction is l/(12k+l); for the whole Z7 product it is (l+3q)/(12k+l+3q). These tend to zero while all omitted-looking contributions remain in the complete count. Generic coherent integral geometry therefore cannot by itself supply uniform outside compensation or ordinary Ehrhart positivity. Hive-specific lattice, rhombus and legal-boundary constraints could still do so: **no LR realization is established**.

Run the two full count models and the wrong-coset/index-only negative controls with

```sh
python3 -B results/compensation-examples/reproduce_auxiliary.py
```

One counter enumerates original x,y and complete z,w fibres; the other enumerates the transformed lattice with its full congruence. Their finite controls supplement the all-parameter summation proof. No individual BV scalar, provider dual census or abstract-to-LR implication is a premise.

The content-transfer example and auxiliary construction were independently reconstructed in the project from Pro058 and Pro060 claims, respectively; returned programs were not executed. Source versions and the present portable transformations are recorded in SOURCE-MAP.json. These are curated examples, with no assertion of worldwide novelty or new KTT coefficient negativity.
