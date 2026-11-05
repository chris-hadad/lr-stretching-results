# Precise locations in the prior literature

Primary-source statements checked 13 September 2026. These notes identify
the premises and closest comparisons used in the exposition, with theorem
and page locations. The bibliography is selective; it does not establish
priority for every component of the work. [REFERENCES.md](REFERENCES.md) supplies the main bibliography.


### Ferudun: exact adopted theorem and current paper

The [current arXiv record](https://arxiv.org/abs/2607.22301) still identifies v2,
revised 5 September 2026. In [v2](https://arxiv.org/html/2607.22301v2), Theorem 2
states coefficientwise nonnegativity for all balanced triples of length at
most five. Theorems 5–7 separate the full-dimensional five-part inputs, linear
coefficient certificate and closed-chamber transfer. Theorem 4 protects the top
four coefficients of full-dimensional hives. It does not directly state top
four actual-coefficient positivity for arbitrary degenerate hives.

The [adopted manuscript at c3a0795bd287dcca78fac2cc6ba4282144bb7813](https://github.com/AlperTheKing/ktt-positivity/blob/c3a0795bd287dcca78fac2cc6ba4282144bb7813/paper/ktt_positivity.tex)
contains the same main and transfer statements under labels `thm:main` and
`thm:transfer`. That manuscript uses nu as outer; this repository uses lambda. The Git
revision and arXiv v2 identify the sources consulted; their file formats have
not been compared byte for byte. The earlier coefficient theorems remain
external dependencies, and their codimension-four generators have not been
independently regenerated here. Ferudun's normal-correction and transfer
methods are also antecedents to the arguments in this collection.

The [pinned general-status note](https://github.com/AlperTheKing/ktt-positivity/blob/c3a0795bd287dcca78fac2cc6ba4282144bb7813/proof/GENERAL_KTT_PROOF_STATUS.md),
item 6, discusses Hurwitz stability as a stronger possible route without
proving or refuting it. Its earlier discussion predates the length-five theorem. The section
heading identifies the passage independently of rendered line numbering.

### Alexandersson: reciprocity and computation antecedents

The [current record](https://arxiv.org/abs/2605.22378) identifies v2, revised
28 May 2026. In [the paper](https://arxiv.org/html/2605.22378v2), section 1 gives
the skew-Kostka-to-LR disjoint-shape embedding; sections 2.1–2.3 give reciprocity
and strictness only for inequalities not forced on the affine hull; section 3,
Algorithm 1, selects positive/negative evaluation sites and interpolates;
section 4 describes horizontal-strip dynamic programming. These are direct
antecedents to the publication's counting strategy. The finite proof's
one-unknown sign bounds need their own argument; they are not asserted by this
paper. The mathematical citation is separate from the source versions and
executions recorded for the verification programs.

### Thawinrak and the CRY family

Warut Thawinrak's [2025 UC Davis dissertation](https://escholarship.org/content/qt59t710m1/qt59t710m1_noSplash_b1df85b1cb34ea4306c3d40eb1397754.pdf),
*On the Faces and Ehrhart Polynomials of Polytopes*, section 3.4, printed
pages 41–42 (PDF pages 50–51), explicitly states the CRY polynomial equality
for inner partitions `(k-1,k-2,...,1)` and outer partition
`(2k-3,2(k-2),2(k-3),...,2,1)`. This is the accepted stable family's
`M = s = 1` specialization after padding. The passage states polynomial
agreement; it does not provide the general `M >= s >= 0` affine integer
equivalence or its complete interior-generation transfer. Those stronger
claims keep their own proof and bounded novelty language. Its Conjecture 3.4.2
credits Morales for CRY Ehrhart positivity.

Mészáros–Morales, [*Volumes and Ehrhart polynomials of flow polytopes*](https://arxiv.org/pdf/1710.00701),
section 1.2, case II(a), printed page 3, identifies the complete-graph netflow
`(1,0,...,0,-1)` as CRY; equation (1.7) credits the Catalan-product volume
formula and its earlier proof. Its reference [7] is Chan–Robbins–Yuen,
*On the volume of a certain polytope*, Experimental Mathematics 9(1) (2000),
91–99. This source gives a direct flow antecedent beyond the dissertation.
Neither a volume formula nor a general flow formula settles every ordinary
LR coefficient sign.

### Classical inputs

| Input | Exact source location checked | Supported statement and boundary |
|---|---|---|
| Stretching polynomiality | Derksen–Weyman, *On the Littlewood–Richardson polynomials*, [author-hosted paper](https://bpb-us-e1.wpmucdn.com/sites.northeastern.edu/dist/7/497/files/2020/12/A.I.a.13.pdf), Corollary 3, printed p. 256 | The stretched LR count is polynomial. This does not assert integral hive vertices or ordinary-coefficient positivity. The zero positive-stretch polynomial and isolated zero-stretch LR coefficient have the separate conventions stated in the proof. |
| Closed chamber polynomiality | Rassart, [arXiv math/0308101](https://arxiv.org/pdf/math/0308101), Theorem 4.1, preprint p. 10; Proposition 3.3 and following paragraph, p. 9 | LR coefficients are polynomial on the cones of the stated chamber complex. The nearby arrangement-interior statement is distinct, and the text explicitly discusses the discontinuity on crossing outside support. It does not assert continuity of arbitrary count functions outside their support. |
| Vector partition chambers | Sturmfels, [*On vector partition functions*](https://sites.math.washington.edu/~billey/classes/lie/bulletins/sturmfels.1995.pdf), Theorem 1, p. 304; unimodular remark, p. 305 | Chamber formulas apply to lattice points in the support chamber; unimodularity removes residue corrections. An exterior region is not a closed support chamber. |
| Unimodular counting | De Loera–Sturmfels, [*Algebraic Unimodular Counting*](https://arxiv.org/pdf/math/0104286), Theorem 1.1, p. 1; boundary discussion, p. 10 | Chamber polynomiality assumes the declared unimodular matrix and finite fibers. The paper explains lower-dimensional chamber handling. The instance-specific matrix and complete chamber refinement require the certificates supplied with the corresponding result. |
| Honeycomb model and saturation | Knutson–Tao, [arXiv math/9807160v4](https://arxiv.org/pdf/math/9807160v4), saturation corollary, pp. 29–30; Appendix 1, Theorem 4, p. 32 | Lattice honeycombs give the invariant multiplicity, and a positive stretched multiplicity implies positivity at grade one. Saturation does not make every vertex integral. |
| Explicit LR–hive map | Pak–Vallejo, [sections 3–4 and 6](https://arxiv.org/html/math/0407170), Lemma 3.1, Theorem 4.1 and Corollary 4.2 | The LR-triangle/hive correspondence preserves complete fibers; section 6 gives a determinant-one map and integer inverse. This correspondence is an antecedent to the coordinate constructions used here. |
| Essential Horn facets | Knutson–Tao–Woodward, [arXiv math/0107011](https://arxiv.org/pdf/math/0107011), Theorems 2–3 and the section 6 synthesis, pp. 24–25 | Puzzle inequalities supply the cone's facets and multiplicity-one structure. This does not make every partition wall a factorization terminal. |
| Whole-count Horn factorization | Ressayre, [*Reductions for branching coefficients*](https://math.univ-lyon1.fr/~ressayre/PDFs/reduction.pdf), section 4.1, Theorem 5, equation (16), p. 9 | The invariant-form selected/complementary product assumes the point-class intersection condition (14) and balance equality (15). The following example rejects replacing multiplicity one by a larger intersection number. Publication's feasible-parent qualification and explicit conversion to outer-partition conventions are retained. |
| BV local formula | Berline–Vergne, [arXiv math/0507256v3](https://arxiv.org/html/math/0507256v3), Propositions 12–14, Definition 22, Corollary 23 and Theorem 26 | Quotient-space construction, lattice-isometry invariance, orthogonal products, solid normal-cone subdivision and the full face integral formula. These properties retain the scalar product and quotient lattices. General integral coordinate changes are not automatically BV isometries; period-one rational transport requires the stated dilation argument. Numbering is explicitly v3. |
| Normal-cone refinement | Castillo–Liu, [arXiv 1509.07884](https://arxiv.org/pdf/1509.07884), Lemma 3.3, p. 9; section 3.3, p. 10 | Under the stated fan refinement, BV weights add across the full normal-cone subdivision. The quotient lattice is the projected integer lattice. This supports the presentation; it does not establish that a supplied cone roster is exhaustive. |
| Ehrhart–Macdonald reciprocity | Beck–Develin, [arXiv math/0409562v3](https://arxiv.org/pdf/math/0409562v3), Theorem 5, p. 8 | Reciprocity for rational polytopes uses actual dimension and relative interior. It supports the proof's parity/interior premise even when vertices are not integral. Macdonald's original 1971 article is credited; its full publisher text was inaccessible in this audit. |
| Multivariate lattice counting | Haase–Juhnke-Kubitzke–Sanyal–Theobald, [*Mixed Ehrhart polynomials*](https://www.math.uni-frankfurt.de/~theobald/publications/mixedehrhart1.pdf), Theorem 2.1, p. 3 | The Bernstein–McMullen polynomial counts nonnegative integer Minkowski combinations of lattice polytopes; its separate degrees and total degree have the stated dimensions. It requires the actual whole Minkowski identity used by the publication. |
| Linear Ehrhart additivity | Böröczky–Ludwig, [*Minkowski valuations on lattice polytopes*](https://dmg.tuwien.ac.at/ludwig/lattice.pdf), Theorem 22 and Corollary 23, p. 14; acknowledgments, p. 41 | The first Ehrhart coefficient is Minkowski additive on lattice polytopes. The authors explicitly credit Raman Sanyal for the observation and proof. The particular transportation lower bound proved here is a separate result. |

The two 2006 King–Tollu–Toumazet SLC articles are correctly distinguished:
[B54Ad](https://www.mat.univie.ac.at/~slc/wpapers/s54Akitoto1.html) is the
stretched-LR article; [B54Ah](https://emis.de/ft/13885) is the Kostka
factorization article. B54Ah, p. 8, equation (4.1), has the cited polynomial
`(t+1)(t^2+2t+2)/2`; the roots of its quadratic factor are `-1 ± i`.
That antecedent does not establish roots with positive real part.


## Bibliographic coverage

The original Macdonald article and full KTT 2009 article were not accessible
through the checked pages. The directly inspected Beck–Develin and Ressayre
statements supply the relevant reciprocity and factorization interfaces.
The bibliography supplies the mathematical premises; the reproduction
scope of each computational result is described with that result.

## 25 September 2026 comparison notes

The primary arXiv records were checked for the new
[whole-rank-six discussion](results/rank-six-positivity/NOVELTY.md):

- [Ferudun, arXiv:2607.22301v2](https://arxiv.org/abs/2607.22301v2),
  revised 5 September 2026: the abstract states positivity for all triples
  with at most five parts, a rank-five global correction and a
  full-dimensional rank-uniform top-four consequence. This is a substantial
  antecedent, not the all-size rank-six theorem.
- [Ghodsi, arXiv:2609.14357v1](https://arxiv.org/abs/2609.14357v1),
  submitted 13 September 2026: the abstract states a finite cover through
  seven rows and outer size thirty with 358,952 residual triples. Its bound
  does not imply all-size rank-six positivity. This is a distinct paper from
  this collection's dated finite-box note.
- [Berline–Vergne, arXiv:math/0507256v3](https://arxiv.org/abs/math/0507256v3):
  the abstract states the local face integral formula for rational polytopes.
  The version-three proposition and theorem locations in the table above
  remain the precise interface used by the proofs.
- [Berline–Vergne, arXiv:1502.01671v2](https://arxiv.org/abs/1502.01671v2):
  the abstract gives a local asymptotic expansion with normal-derivative
  operators and step-polynomial coefficients for semi-rational polyhedra.
  It is related analytic context, not a positivity result for LR polynomials.
- [Guo–Paycha–Zhang, arXiv:1501.00426v2](https://arxiv.org/abs/1501.00426v2):
  the abstract concerns Laurent decompositions of meromorphic germs supported
  on cones and filtered residues of exponential sums. It supplies related
  cone-analytic context, not a direct rank-six coefficient premise.

These source-page checks establish titles, versions and the bounded statements
above. They are not an exhaustive priority search or a new verification of
the cited papers' proofs.

## Transportation wall and residue inputs

The complete [all-rank chamber induction](results/transportation-developments/proofs/TRANSPORT-WALL-INDUCTION.md)
uses the precise unimodular chamber/residue statements of Baldoni-Silva–Vergne,
*Residues formulae for volumes and Ehrhart polynomials of convex polytopes*,
[arXiv:math/0103097v1](https://arxiv.org/abs/math/0103097v1), Lemma 18 and
Theorems 39/45, including closed chamber values and local analytic change of
variables. Fixed full-type-A nested tori refine subsystems; the primitive need
not have only the subsystem polar set.

The full polarized jump uses Boysal–Vergne, *Paradan's wall crossing formula
for partition functions and Khovanski-Pukhlikov differential operator*,
[arXiv:0803.2810v1](https://arxiv.org/abs/0803.2810v1), Theorems 26/28 and
Remark 29, including exterior chambers. The proof derives its reversed-root
shift sign directly. When every crossing root is reversed, its contour extension
is used only at strictly positive normal grade, and the wall residue changes
sign with the orientation. The empty-singleton endpoint is a lower-rank residue,
not an omitted zero form. These are credited analytic inputs, not newly proved
wall-crossing theorems. Rassart's [polynomiality theorem](https://arxiv.org/abs/math/0308101)
remains the ordinary LR polynomiality antecedent where invoked; the selected
four-letter stable-domain proof derives its own all-grade polynomial directly.


## Numerator/classical stretching sources and version clarification, 5 November 2026

- King–Tollu–Toumazet's [SLC B54Ad (2006)](https://www.mat.univie.ac.at/~slc/wpapers/s54Akitoto1.pdf), p. 1 (1.1)–(1.2) and p. 2, separates ordinary positivity from reduced-numerator positivity and fixes actual degree. The accessible 2004 author copy numbers the latter Conjecture 5.1; publisher-edition byte identity was not checked.
- [De Loera–McAllister's published article](https://www.maths.tcd.ie/EMIS/journals/EM/expmath/volumes/15/15.1/DeLoera.pdf), Experimental Mathematics 15 (2006), pp. 7–19, states the period bound in Proposition 1.2 (p. 8) and odd/even constituent positivity in Conjecture 4.7 (p. 17). Its arXiv v1 uses arbitrary modulus in the conjecture and lacks that period proposition.
- [Makam, Section 6](https://arxiv.org/pdf/1510.08420), records the already known R(3,3) numerator, crediting Domokos. [Domokos–Drensky](https://arxiv.org/pdf/1101.3178), JPAA 216(10) (2012), 2098–2105, supplies a primary multigraded presentation. The LR identification and explicit witness are distinguished from the published numerator; no worldwide novelty claim is made.
- [GCT VI, arXiv v4](https://arxiv.org/pdf/0704.0229v4), printed pp. 13–15, distinguishes PH2, SH and the type-A PH3 numerator formulation. The named counterexamples do not refute a theorem conditional on those hypotheses.
- [Rassart's later author edition, dated 8 March 2004](https://pi.math.cornell.edu/~rassart/pub/LRstretch.pdf), Theorem 4.1 p. 10, explicitly states total degree ≤binom(k−1,2); Corollary 4.2 p. 11 uses the sharp stretching degree. The earlier arXiv v2 omits “total” and has a factor 3 in Corollary 4.2. The author's acknowledgment credits the referees for improved bounds. Use the later edition for the sharp statement; do not describe the difference as merely a typo. The current witness degree certificates are independent of this bibliographic distinction.

The new witness guides give the exact model, degree/period and source boundaries. Current bounded searches did not complete Google Scholar or MathSciNet citing-list coverage. Recent rectangular-Kostka initial-value-three work and generalized-hive integrality claims concern different statements.
