# Forced rhombi in a hive with one regular boundary weight

Which rhombi must be flat in **every** hive with a prescribed boundary? When one of the three boundary weights is strictly decreasing and the boundary lies in the relative interior of its tie face, the answer comes from the equal adjacent parts alone. Mark the two rhombi at each tie and propagate the markings by one rule. This gives every forced rhombus, in every rank. On each marked rhombus the four heights move in two fixed pairs. The proof also covers some boundaries with ties on all three sides.

## The theorem

Fix a rank $n\ge 2$ and a feasible boundary $b=(\lambda,\mu,\nu)$ of a real hive. The outer weight is $\lambda$. Each weight has exactly $n$ weakly decreasing parts. In a partition, trailing zeros count, so $(3,2,0,0)$ has a tie. A **regular** weight has no adjacent equal parts. Write $T=T(b)$ for the positions of all ties and $F_T$ for the face of the feasible boundary cone obtained by imposing these equalities.

**Theorem.** Suppose $b\in\operatorname{relint} F_T$ and the tie pattern passes (GT) on some side, as defined below. A regular weight suffices. Then

1. The rhombi forced flat throughout the fibre $H(b)$ are exactly the edges in the closure $I_c(T)$ defined below.
2. On each forced rhombus there is a fixed matching between its two positive and its two negative vertices such that matched heights have equal variations in every fixed-boundary motion.
3. The full motion space has a basis of indicators of disjoint sets of interior vertices. One independent scalar moves each such set. All remaining heights have zero motion. This is homogeneous identification, abbreviated IC.

A Horn-strict boundary satisfies the relative-interior hypothesis. Here **Horn-strict** means strict on every proper multiplicity-one essential Horn inequality. Chamber equalities between adjacent parts are allowed. This implication uses the facet theorem for the real boundary cone. The assertion with the relative-interior hypothesis itself uses only the arguments below. [Knutson, Tao and Woodward, §§3, 6, 8](https://arxiv.org/abs/math/0107011)

The result applies to the complete original hive. It describes the affine span of the fibre, whose remaining inequalities still constrain the independent scalars. At a feasible integral LR boundary, type-A saturation supplies an integral hive from which to translate the motion lattice. A separate proof attempt by one internal AI author claims two coefficient consequences for nonempty triples with one regular weight, namely $[t^{d-2}]P>0$ for actual degree $d\ge2$, and every coefficient positive through actual degree three; it is not verified: four rounds of internal AI readings rejected its manuscript ([research record](../research-record/README.md#r3-1), R3.1). Its Horn-factorization step uses the fact that subsequences of the regular weight remain regular. The manuscript supplies no such inheritance argument for general (GT) patterns. General Horn-strict IC, for arbitrary tie patterns, remains open. [Knutson and Tao, saturation theorem](https://arxiv.org/abs/math/9807160)

## Coordinates, ties and the test (GT)

Take the integer points $(i,j)$ with $i,j\ge 0$ and $i+j\le n$. The boundary consists of the three sides and $x(0,0)=0$ fixes the additive constant. In increasing order of $k=1,\ldots,n$, read successive height differences on the following paths.

| Weight | Boundary path, $k=0,\ldots,n$ |
|---|---|
| $\lambda$ (outer) | $(0,k)$ |
| $\mu$ | $(k,0)$ |
| $\nu$ | $(n-k,k)$ |

Thus $\sum\lambda=\sum\mu+\sum\nu$. The real boundary cone uses all feasible ordered real spectra, with no extra lower bound on their last parts. Use this cone to take tie faces and relative interiors even when the example happens to have nonnegative parts.

In cyclic order, the unit directions $D_0,\ldots,D_5$ are $(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)$. Indices wrap modulo six. With $q=p+D_k$, take the edge $e=\{p,q\}$ whenever both opposite corners $a=p+D_{k-1}$ and $c=p+D_{k+1}$ belong to the grid. This interior **edge** can have endpoints on the boundary. It indexes one original rhombus, whose slack is

$$
\rho_e(x)=x_p+x_q-x_a-x_c.
$$

All $3n(n-1)/2$ such slacks are nonnegative in a hive. If $I(b)$ comprises the rows with zero slack on every hive in $H(b)$, the motion space $W(b)$ consists of the boundary-zero vectors annihilated by all rows in $I(b)$. Indeed, one can average witnesses of strictly positive slack for the other rows. At that point any vector in this kernel can be added or subtracted with a sufficiently small positive multiplier. If all rows are forced, any point of the nonempty fibre serves.

**Compute the closure.** Mark the two interior edges incident to each noncorner boundary vertex in $T$. At any interior vertex $p$, if the incident edges in directions $k,k+1$ are marked, mark the edges in directions $k+3,k+4$. Repeat until nothing changes. The marked edges form $I_c(T)$. Call them dead and the remainder live. The rule only adds edges to a finite set and gives the smallest set containing the seeds and closed under the rule.

**Test (GT) on the $\nu$ side.** For $s=1,\ldots,n-1$ inspect the line $N_s$ from $(0,s)$ to $(s,0)$. Skip lines with no live edge. On each other line perform both of the following tests.

| When the endpoint is tied | Count consecutive dead edges from that endpoint | Required untied vertex on the $\nu$ side |
|---|---|---|
| $(0,s)\in T$ | $m$ | $(m,n-m)\notin T$ |
| $(s,0)\in T$ | $m'$ | $(n-m',m')\notin T$ |

For another side, permute the barycentric coordinates $(i,j,n-i-j)$ to carry it to the $\nu$ side and use the same test. Reversing the endpoints interchanges the two tests. A regular side passes immediately because every target vertex on it is untied. Failure on all three sides leaves this theorem inapplicable.

## Why the algorithm finds every forced rhombus

**1. Ties propagate flatness.** Write $h=x_p$, $h_k=x_{p+D_k}$ and $R_k=h+h_k-h_{k-1}-h_{k+1}$ at an interior vertex. Then

$$
R_k+R_{k+1}=2h-h_{k-1}-h_{k+2}=R_{k+3}+R_{k+4}.
$$

At a boundary tie, the two incident rows sum to the difference of the two adjacent boundary parts, hence both vanish. The displayed identity and nonnegative slacks justify every subsequent mark. Thus every dead edge is flat on every hive whose boundary has the specified ties.

**2. A positive equilibrium rules out any further forced edges.** An edge weighting $w$ is an equilibrium if $\sum_k w_{\{p,p+D_k\}}D_k=0$ at every interior vertex. The slacks of any height function satisfy this identity because $D_{k-1}+D_{k+1}=D_k$. Conversely all equilibria arise in this way. To see this, the kernel of the slack map on unrestricted heights consists of the three-dimensional space of affine functions. Vanishing slack means the linear interpolants on adjacent unit triangles have the same gradient. The equilibrium equations have full row rank. Indeed, a dependence gives vectors $v_p$ at interior vertices, extended by zero to the boundary, satisfying $(v_p-v_q)\cdot(q-p)=0$ on every interior edge. For a vertex $(i,j)$ the two edges to $(i-1,j)$ and $(i-1,j+1)$ point in independent directions. Starting at $i=1$ and inducting on $i$ forces $v_p=0$. There are $3n(n-1)/2$ edges and $(n-1)(n-2)/2$ interior vertices, so the equilibrium space has dimension $(n-1)(n+4)/2=|V|-3$, exactly the dimension of the slack image. Heights can then be normalized at $(0,0)$.

In particular, an equilibrium positive on every live edge and zero on every dead edge gives a hive $x^*$ with exactly those flat rhombi. Its boundary $b^*$ belongs to $F_T$ since both rows vanish at every seeded tie. It suffices to construct such an equilibrium once for each tie pattern. Indeed, from $b\in\operatorname{relint}F_T$ one can move slightly from $b$ away from $b^*$ to $b'=b+\epsilon(b-b^*)\in F_T$. A convex combination $(x'+\epsilon x^*)/(1+\epsilon)$ of a hive $x'$ over $b'$ and the witness hive has boundary $b$ and strictly positive slack on every live edge. Together with step 1, this proves $I(b)=I_c(T)$.

The facet theorem explains the Horn-strict specialization. The face $F_T$ is the intersection of the boundary cone with the tie hyperplanes. Every facet through a Horn-strict $b$ is a chamber facet arising from one of these ties. Hence $F_T$ is exactly the smallest face containing $b$, whose relative interior contains $b$. [Knutson, Tao and Woodward, §3.1 and §6](https://arxiv.org/html/math/0107011)

**3. A route to the boundary gives a balanced weighting.** Direct a live edge from $p$ to $q$ with heading $k$. Call this directed edge good if it admits a finite tree of the following kind. At a boundary head stop. At an interior head continue straight, or branch along both directions $k-1,k+1$. Every chosen edge must be live, and every branch must end on the boundary. If straight continuation is dead, both branches are live. Indeed, if continuation $k$ and a branch $k\pm1$ were both dead, the closure rule would mark $k+3$ at $q$, the incoming live edge.

Count traversals in such a tree, including its initial edge. Every interior head is balanced by its descendants since $D_{k-1}+D_{k+1}=D_k$. The sole uncancelled contribution at an interior starting vertex is the initial direction. If both orientations of an edge admit trees, add their counts and subtract one copy of their common initial edge. This leaves a nonnegative equilibrium positive on that edge. Summing over the live edges produces the equilibrium required in step 2. When there are no live edges the zero weighting suffices.

**4. Under (GT) the trees terminate.** On each straight line of interior edges, every dead edge is connected by dead edges along that line to a tied end. This holds for the seeds. Each new mark extends the opposite, already marked edge along its own line, so induction proves the assertion. Thus a live walk heading towards an untied endpoint can continue straight all the way. A dead edge incident to an untied endpoint can occur when the **whole line** is dead and the opposite endpoint is tied. This includes lines of length one.

By symmetry use (GT) for the $\nu$ side. First construct trees for headings $2,3,4,5$. For the head $(i,j)$ let $s=i+j$ and order the following triples lexicographically, smallest first.

| Heading | Induction parameter |
|---|---|
| $2$ | $(s,1,i)$ |
| $5$ | $(s,1,j)$ |
| $3,4$ | $(s,2,0)$ |

A boundary head finishes the tree. A straight step decreases the parameter in all four headings. At a blocked heading $3$, branches $2,4$ decrease the second and first entries respectively. At a blocked heading $4$, branches $5,3$ do the same. At a blocked heading $2$, branch $3$ decreases $s$. For the other branch observe that the next, dead edge on $N_s$ must connect back to the tied end $(0,s)$, since a live edge lies between it and $(s,0)$. The dead prefix ends at the present head $(m,s-m)$, so branch $1$ can walk along column $i=m$ all the way to its untied target $(m,n-m)$, by (GT). The case of heading $5$ interchanges $i,j$. Branch $4$ decreases $s$ and branch $0$ reaches the untied target $(n-m',m')$. This completes the first induction.

For headings $0,1$, induct on $n-i-j$. A straight continuation decreases this distance. When blocked, heading $0$ branches into $1$ at smaller distance and $5$ already dealt with. Heading $1$ branches into $0$ at smaller distance and $2$ already dealt with. Every orientation therefore admits a finite tree.

## Why the whole motion space consists of class indicators

At a tied side vertex $v$, let $v^-,v^+$ be its two boundary neighbours and $w_1,w_2$ its two neighbours across the side. The two seed rows compare the pairs $(v,w_1)$ and $(v^-,w_2)$, and the pairs $(v,w_2)$ and $(w_1,v^+)$. The three boundary motions are zero. The seed equations therefore give $u_{w_1}=u_{w_2}$ and a fixed matching in each row.

Now work on the entire kernel of the dead rows with boundary zero. Suppose consecutive rows $R_k,R_{k+1}$ have fixed matchings and the closure rule marks the two rows opposite them. Write $z=u_p$ and $z_j=u_{p+D_j}$. For any motion, the old matchings give equalities of unordered pairs **with multiplicity**,

$$
\{z,z_k\}=\{z_{k-1},z_{k+1}\},\qquad
\{z,z_{k+1}\}=\{z_k,z_{k+2}\}.
$$

Combine these multiset equalities and cancel $z_k,z_{k+1}$. This gives $z_{k-1}=z=z_{k+2}$ for every motion. The new row $R_{k+3}=0$ now says $z_{k+3}=z_{k+4}$, and these same two identities pair $R_{k+4}$ as well. The choice of matching is fixed across the kernel. Induction pairs every row in the closure.

Identify vertices whenever a fixed matching equates them. Ground every class that meets the boundary. All motions are constant on the remaining classes. Conversely **any** assignment of one scalar per free class, extended by zero on grounded classes, satisfies every forced row by its matching. This gives the claimed basis. It also proves that the full integer motion lattice is generated by these indicators, since the value at a single representative recovers its integral parameter. For a feasible integral LR boundary, translating by an integral hive yields the complete affine integer lattice in the fibre's affine span. [Knutson and Tao](https://arxiv.org/abs/math/9807160)

## Two examples and the block-length restriction

At rank six let

$$
\begin{aligned}
\lambda&=(23,21,19,15,15,15),\\
\mu&=(11,7,7,7,3,1),\\
\nu&=(17,15,12,12,9,7).
\end{aligned}
$$

All three sides have ties. From the $\lambda$ ends of $N_4,N_5$ the dead prefixes have lengths $1,2$. From the $\mu$ ends of $N_2,N_3$ the lengths are $1,2$. Their four target vertices have $j=5,4,1,2$, respectively, and the only $\nu$ tie has $j=3$. Thus (GT) holds. Fourteen of 45 rhombi are forced. The three free classes are $\{(1,1),(2,1),(3,1)\}$, $\{(1,2),(2,2)\}$ and $\{(4,1)\}$. All other interior motions vanish. Replacing $\nu$ by $(17,15,13,11,9,7)$ gives a regular side and frees $(3,2)$ as a fourth class.

For both boundaries, begin with $x(i,j)=12i+24j-i^2-ij-j^2$. Subtract $2$ at each of $(2,0),(3,0),(0,5),(0,4)$ and $1$ at $(2,1),(1,4)$. For the example with three tied sides also subtract $1$ at $(3,3)$. These heights certify feasibility and are strictly positive in slack outside the claimed closure. The checker below verifies all original rows, equality kernels, matchings and Horn strictness by exact arithmetic. It also checks the necessity of the face hypothesis for the forced-set conclusion. At rank two, $\lambda=(4,2)$ and $\mu=\nu=(2,1)$ give three regular sides and an empty tie closure, yet one rhombus is forced by the equality $\lambda_1=\mu_1+\nu_1$. [Example checker](check_theorem_examples.py)

The theorem adds no block-length hypothesis. **Feasibility together with Horn strictness already implies $p+q\le n$ for constant blocks on different sides.** Indeed, use the real Hermitian realization, relabelling the three signed matrices to put the two chosen blocks in the summands. If $p+q>n$, the corresponding eigenspaces intersect, so some output value $\lambda_k$ is the sum of the two chosen eigenvalues. The sums $i+j$ of the indices in the blocks form at least $n$ consecutive integers in $[2,2n]$. Such an interval contains $k+1$ or $k+n$. The resulting equality is an upper or lower Weyl inequality at index $k$, a proper multiplicity-one Horn equality. This also excludes a constant side on a Horn-strict boundary. The rank-six examples attain $3+3=6$. The restriction alone does not test feasibility. [Knutson, Tao and Woodward, §§6, 8](https://arxiv.org/abs/math/0107011)

## Verification and scope

The corrected proof underwent four fresh internal AI readings, covering the whole proof and its lemmas in two model families. All four returned without a located defect. An earlier version had an incorrect sentence about untied endpoints. The corrected form used above permits a completely dead line reaching an untied end. The proof establishes a rank-uniform structural theorem on its stated class. The suggested coefficient consequences and extensions to other tie-pattern classes have separate verification status. This proof has no Lean formalization or external peer review.

**Relation to King, Tollu and Toumazet (2006).** In §5 of [their paper](https://www.mat.univie.ac.at/~slc/wpapers/s54Akitoto1.pdf) they build a skeletal graph from the equal parts by a local rule resting on the same identity, bound the degree of the stretched polynomial by the number of its interior components not connected to the boundary (their Proposition 5.1), and conjecture equality for primitive triples (their Conjecture 5.2; primitive, their Definition 4.1, is Horn-strict in the terms above). On this theorem's class the conjecture holds: for every primitive triple of rank $n\ge2$ with a positive Littlewood–Richardson coefficient in which one partition has $n$ distinct parts (zeros counted), or whose tie pattern passes (GT) on some side, those components are exactly the free vertex classes above, and their number is the degree of the stretched polynomial. The comparison of the two constructions was worked out in December 2026 by one internal AI system and re-derived lemma by lemma by a second, of a different model family, which located no defect: one author and one independent reading, not the four independent readings this project's rule asks of a theorem it adopts. It reads the rules of §5 as that paper's four printed examples require, and it uses this theorem with its conditions, the hive count and polynomiality. The two constructions differ at some non-primitive triples, which the conjecture excludes; primitive triples outside the class are not covered. A bounded literature search found no proof of the conjecture on this class; its coverage was incomplete, and no priority is claimed.

Run the examples from the repository root with Python 3 and its standard library.

```bash
python3 -B results/hive-identification/check_theorem_examples.py
```

An earlier [isolated-tie theorem](ISOLATED-TIES.md), accepted in the proof campaign's record after one fresh reading by the model family that wrote it (A101), proves identification for every Horn-strict feasible boundary at rank $n\ge5$ when **every maximal constant block on all three sides has length at most two**, including padded zeros. That theorem uses a separate construction and requires no (GT) test. The criterion above also covers regular sides with longer blocks on the other sides, subject to the stated face hypothesis. General Horn-strict identification remains open. The earlier algebraic criterion gives an exact test on a single fibre, including a Horn-tight example where the motion space fails identification. [Algebraic criterion and seven fixed controls](README.md)
