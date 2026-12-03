# What changes sign when an outer box moves?

Two whole LR polynomials can have strictly positive ordinary coefficients while a legal move between their outer partitions changes direction from one example to the next. At rank eight this happens for the quadratic even when all four polynomials have the same degree. A rank-eleven test separates the behavior of the quadratic from the cubic. A separate score-blind rank-seven example has degree 15 with positive coefficients through that degree. These are finite results on the literal partitions below.

## Rank eight at fixed degree

Use outer $\lambda=(52,45,42,37,28+e,20,12,4)$ and inners $\mu=(48,40,36,32,24+e,16,8,0)$ and $\nu=(16,12,8,0,0,0,0,0)$. Move one box from the third outer row to the fourth, replacing $(42,37)$ by $(41,38)$. For each $e$ write $\Delta c_j$ for the destination's ordinary coefficient of $t^j$ minus the source's. All eight originals in the table have degree 11.

| $e$ | $\Delta c_2$ | $\Delta c_3$ |
| ---: | ---: | ---: |
| 4 | $-377/450$ | $-806119/75600$ |
| 5 | $-1879/8400$ | $-483893/151200$ |
| 6 | $4369/7200$ | $5295461/907200$ |
| 7 | $1475/672$ | $190627/11340$ |

The first trial had found opposite quadratic changes at $e=0$ and $e=8$, with degrees 11 and 10. The fixed-degree comparison at 5 and 6 isolates a stronger failure of monotonicity. The Jacobi–Trudi entry in row five and column four has index $(e-4)t-1$. It first enters at positive grades for $e=5$. In the common determining window $0,\ldots,11$, two signed permutation groups contribute a combined $-377/450$ to the quadratic change. The other six groups together contribute $619/1008$ at 5 and $3467/2400$ at 6. Their total crosses the deficit. These signed projections refer to a fixed interpolation window. The resulting whole coefficients hold at every stretch.

## Rank eleven on the same directed move

Start from
```text
outer   (93,84,76,67,60,52,43,33,26,16,7)
inner   (85,77,68,58,53,44,34,25,17,8,0)
content (56,23,9,0,0,0,0,0,0,0,0)
```

Add $q-2$ to the fifth part of both the outer and first inner. Then make the third-to-fourth outer-row move. All six originals have degree 17. At $q=2$ and $4$ they have the same two adjacent overlapping row pairs. At $q=0$ the first overlap changes position.

| $q$ | $\Delta c_2$ | $\Delta c_3$ |
| ---: | ---: | ---: |
| 0 | $-89719181/17297280$ | $-2465254091471/18162144000$ |
| 2 | $-817824923/302702400$ | $-558763166597/9081072000$ |
| 4 | $-152443/282240$ | $47160415277/3632428800$ |

At 4 the grade-one count rises from 67,165,942,689 to 68,047,475,247 while the quadratic falls. The separate seventh-to-eighth outer-row move at $q=2$ raises both coefficients. The tested overlap values give no threshold law for intervening or larger values.

## A score-blind degree-15 interior

The fourth search selected this triple before computing its coefficients.

```text
outer   (20,19,11,9,6,3,1)
inner   (11,9,8,4,3,1,0)
content (12,9,5,4,2,1,0)
```

The outer area is 69. Every proper multiplicity-one Horn inequality is strict, with minimum slack one. An independently constructed physical tableau lattice count and a signed Weyl-character sum agreed at every grade from zero through 18. Grades zero through 15 determine the complete polynomial. Grades 16, 17 and 18 give 21,491,743,487,805, 46,929,025,445,844 and 98,563,588,019,933. All 16 ordinary coefficients are positive. The quadratic is $12876977/655200$. The $839$ from the dominant Kostant term alone exceeds the complete grade-one count of $248$. Its six prefix deficits are $(3,2,4,3,2,1)$ and the smaller adjacent inner gaps are $(2,1,1,1,1,1)$. Thus this example also tests a case beyond the near-highest sufficient condition. [Near-highest flow calculation](../near-highest/README.md)

## Degree, exact arithmetic and independent readback

For the three-letter inputs with $n$ physical rows, a tableau is determined by its sorted row multiplicities. The first row is forced, the second has at most one free count, and each subsequent row has at most two. The two final independent content totals eliminate the last row's two coordinates, giving the degree bound $2n-5$ by lattice growth. The rank-seven hive has at most $(7-1)(7-2)/2=15$ free interior heights. In each case the finite data determine a polynomial up to the respective bound by LR stretching polynomiality. A nonzero leading term attains the bound. These prior bounds make the unused grades real checks on the reconstruction. [Rassart](https://arxiv.org/abs/math/0308101)

The public data contain every entry of both recorded count vectors and the ordinary coefficients for the eight rank-eight originals, seven rank-eleven originals and the rank-seven interior. The standard-library checker interpolates afresh, evaluates the three unused grades, verifies the eight signed moves and counts grade one on each literal skew tableau with the existing public LR counters. These checks compare 286 paired recorded count sites. The original campaigns ran two mathematical models on the whole grade windows. The default command freshly enumerates 16 grade-one sites. [Exact data](data/search-originals.json) · [Checker](code/check_search.py)

```sh
python3 -B results/research-progress/code/check_search.py
```

For an independent raw count at a chosen grade, the checker can emit a Barvinok input directly from the three original partitions. With $y_{ij}$ counting all $j$'s through row $i$, the nonnegative row counts are $y_{ij}-y_{i-1,j}$. Ballot requires $y_{ij}\le y_{i-1,j-1}$ for $j>1$. For each pair of neighboring rows and each letter, compare the lower row's cumulative count through that letter to the upper row's cumulative count through its predecessor, with the original inner-row offsets. These inequalities enforce each skew column. The endpoint content and row sums are fixed. Repeated interlacing with the terminal content fixes each coordinate whose two endpoint bounds agree. One remaining cumulative count on each row is eliminated with coefficient one, preserving the full integer lattice. The complete 19 generated inputs for the blind original N1 match its historical counting programs byte for byte. A locally installed Barvinok `iscc` can consume the emitted input. Cost depends on the original and compiler. [Physical lattice chart](code/search_tableau.py)

```sh
python3 -B results/research-progress/code/check_search.py --iscc N1 --grade 18 | iscc
```

## Sampling and limits

| Search | Admissions | Supported whole polynomials | Whole polynomials checked in two models | Positive coefficient slots in supported wholes |
| --- | ---: | ---: | ---: | ---: |
| SEARCH-001 | 24 | 24 | 5 | 263 |
| SEARCH-002 | 12 | 11 | 11 | 107 |
| SEARCH-003 | 12 | 12 | 10 | 180 |
| SEARCH-004, fresh inputs | 4 | 4 | 3 | 50 |

The first three searches have 48 admission appearances, 47 distinct primitive originals, 46 distinct supported originals and 26 distinct whole two-model confirmations. Their blind draws were 67 proposals, 12 admissions, 11 supported, and seven whole two-model confirmations, all seven within the known rank-seven degree-at-most-six range. SEARCH-004 used 12 fresh draws for four admissions. One earlier blind original also received a recovery attempt with a 30-second grade-18 timeout and still has only independent grades one and two. One of the four new originals has only independent grades one, two and three. Two of the three complete new checks factor to rank six. N1 is the program's first whole independent score-blind degree-15 interior. The data above give selected exact witnesses. The searches mix directed and blind selections and support no frequency estimate for ordinary-negative coefficients. [Degree-six scope](RANK-SEVEN-DEGREE-SIX.md)
