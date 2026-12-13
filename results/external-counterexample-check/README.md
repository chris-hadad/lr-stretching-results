# An internal check of an external counterexample claim

**Source of the examples.** Y. Xin, *Counterexamples and prescribed coefficients in stretched Littlewood–Richardson polynomials*, Zenodo, version 1, 26 November 2026, [doi:10.5281/zenodo.24435502](https://doi.org/10.5281/zenodo.24435502). The examples, their construction and their proofs are the preprint's. This page records only what was checked in this project, by what means, and at what standing. The version read is the 159-page PDF with SHA-256 `c8659f2e9af623583e90c9c1ceff55e85668eefdab7edcafae44fca6c0b7a4b5`. The status of the claim is summarized under [Current status](../../README.md#current-status).

## What the preprint claims

Its Theorem 1 gives two triples whose stretched LR polynomial has a negative linear coefficient. If that is correct, the King–Tollu–Toumazet positivity conjecture is false. In this repository's convention (outer partition first, `P(t) = c^{tλ}_{tμ,tν}`; the preprint writes the outer partition as ν):

- λ has the 2m parts `3j+3, 3j+1` for j = m−1, …, 0, that is `(3m, 3m−2, 3m−3, 3m−5, …, 3, 1)`;
- μ has the 2m − 2 parts `3j, 3j` for j = m−1, …, 1;
- ν has three parts, and `|λ| − |μ| = 4m = |ν|`.

The skew shape λ/μ is m copies of the shape (3, 1) in disjoint rows and columns.

| Case | m | ν | Rows of λ | Linear coefficient (printed interval; decimal) |
|---|---|---|---|---|
| A | 186 | (357, 355, 32) | 372 | in (−33, −32); ≈ −32.1428763969 |
| B | 187 | (357, 357, 34) | 374 | in (−25, −24); ≈ −24.9116795119 |

Here the rank, the number of parts of λ and the number of rows of its diagram coincide: 372 and 374. The preprint prints both values as reduced fractions on its page 8. Its smallest claimed example has 73 rows, and it does not determine the least number of rows at which a negative coefficient occurs. Only Theorem 1 (§1, pp. 5–10) and two of the smaller examples below were checked in the verification work; the 84-row example's printed values are in its Appendix B (p. 78). Its Theorems 2–5, its other examples (including the 73-row one) and the rest of its appendices were not. *(Corrected 12 December 2026: this sentence said "Theorems 2–4"; the preprint states five theorems.)* For the 73-row example the counterexample search checked the shape, the dimension of its polytope and the sign of the value given in the files deposited with the preprint on Zenodo; it did not recompute that value.

## Two checks, two labels

Two checks were made in this project, and their records use different words.

- **The verification work** (Claude-based) records the claim as **"not confirmed here"**. Its rule, fixed before any result, confirms a coefficient value only when two programs built on materially different counting models rebuild it from the raw triple. Every program that reaches these two coefficients evaluates the preprint's kind of formula, and no program built on a different counting model reaches them. Its four readings of the preprint's proof were made by two model families (Opus and Codex).
- **The counterexample search** (Codex) records the claim as **"verified locally"**: two programs of its own regenerate both coefficients exactly.

Nothing computed in either check contradicts the claim. The sections below give what each record holds.

## The verification work

**Readings.** Four fresh internal AI readings of §1: one whole-proof reading and one lemma-by-lemma reading by each of two model families (Opus and Codex). None located a defect. One confirmed the proof with two conditions: the polynomiality of the stretched coefficient for every t ≥ 0, with P(0) = 1, is a cited theorem (Derksen–Weyman; Rassart), used in both of the preprint's routes; and the two printed values rest on one mathematical model, the Weyl-character signed sum with its closed-form kernel. One reader checked the preprint's formula for the whole polynomial against counts that do not use it: an independent GL₃ tensor-power count, lrcalc-rs on the raw triples for m ≤ 5 (195 of 195 values), and Case A's own triple at t = 1 and t = 2 (numbers of 132 and 204 digits). The two Codex readers did not themselves evaluate the two large sums.

**The two coefficients, in the preprint's model.** Three separately written programs reproduce both printed fractions exactly, as reduced fractions. All three evaluate the same kind of formula as the preprint, a Weyl-character sum. The one derived before the preprint's proof was read agrees with an independent LR-coefficient program (lrcalc-rs) on all 48 whole polynomials for m = 1, …, 4 (332 raw-triple values, no mismatch); its own record notes that its agreement with the preprint "checks arithmetic, not method", the two being of one model class. At both triples it gives P(1), a 132-digit and a 134-digit positive integer.

**A second counting model.** A further program applies the Littlewood–Richardson rule directly to the raw skew shape, as an exact transfer operator on three-row partitions, in formulations that share no formula with each other or with a Weyl-character expansion. It computes exact integers under a proved bound and polynomials by exact interpolation over a proved degree bound (3m − 5), with two further stretches checked each time. Where it reaches, it agrees with the character model:

- **at both claimed triples**, the counts P(1), …, P(7): all 14 integers equal;
- **on the exact ray of Case B** (m = 11j copies against ν = j·(21, 21, 2); Case B is j = 17), the linear coefficient at 11, 22 and 33 copies: three exact positive fractions, equal in both models;
- **whole polynomials** at every three-part content for 8 copies and fewer, and on bands near the wall up to 22 copies, every coefficient nonnegative.

It does not reach the linear coefficient at 186 or 187 copies; by its own estimate that would take about 1.1 × 10⁹ CPU-seconds. It was validated against lrcalc-rs and ehrcalc on 1,052 values and 89 whole polynomials at small sizes, with no mismatch. Its standing: computed, by one program written in this project, not independently read.

**The verdict under the rule.** Not confirmed here: the two printed fractions are reproduced in one mathematical model only, and in no other. No reading located a defect, and nothing computed contradicts the claim.

**A containment check.** A further internal check in December 2026, by two AI systems of different model families working separately, compared the four triples on this page, in all twelve count-preserving presentations of each, with the hypotheses of the positivity theorems stated on this repository's module pages and in its catalog at every rank or at unbounded rank, by arithmetic on the partitions and on explicit tableaux built from them; no coefficient was computed. Neither found any of the four in the class of a theorem whose conclusion a negative linear coefficient would contradict. The triples do fall under a result stated here about another coefficient, and in one of the two readings also under one about the geometry of the hive (each has a strictly decreasing outer partition); none of those results concerns the linear coefficient at these degrees. These are two readings, not the four of the project's rule. The preprint's other examples, including the 73-row one, were not compared, and triples with the same polynomial outside those presentations were not searched for.

## What the counterexample search recorded

The project's separate counterexample search, run in Codex, checked Theorem 1 separately and labels the result "Verified locally, 6 December 2026" ('locally' there means: by that search's own programs, without outside review). Its receipt states the scope as "Two exact coefficient reconstructions from the complete originals, with shared disjoint-skew and highest-weight identities. Local scientific verification of Theorem 1." and adds: "Additional theorems, full higher-grade polynomials, and external expert review have separate status."

Two programs written for that search, one by "tableau branching" and one by "Weyl numerator enumeration", read the literal partitions of both triples and computed each linear coefficient as an exact reduced fraction. At both triples the two fractions agree with each other and with the preprint's. The search's method notes state what the programs share: "The Weyl chamber formula agrees with Xin §1.3.1. The branching path uses the endpoint expansion in §1.4.1. Expanding its single-brick numerator gives the same six-term Weyl alternant. Both checks share the disjoint skew Schur factorization, highest-weight extraction and type-A stretching polynomiality." Its status page records that the two programs "reproduce the exact fractions within the shared character model". An internal AI review of those notes asked that they "distinguish an independent implementation check from an independent mathematical derivation" and observed that the agreement "checks the two Theorem 1 fractions under shared assumptions". Measured against this page's rule, the two programs are further implementations of the preprint's model, not a second model.

A third program in that record counts Littlewood–Richardson tableaux on the full skew shapes, a different counting model. At both triples it agrees with a character evaluation at stretches 1 and 2; it does not compute the linear coefficient.

## Two of the preprint's smaller examples

For two of the preprint's strip examples, one further program written in the verification work computes the whole polynomial: a transfer matrix over three letters for the strip's skew Schur function, from the Jacobi–Trudi determinant, with exact arithmetic; values are interpolated over a proved degree bound, given polynomiality, and the linear coefficient is recomputed by a second route that shares the same class table. **This is one program, not yet checked by a second method.**

| Rows of λ | λ | μ | ν | Linear coefficient |
|---|---|---|---|---|
| 84 | (337, 333, …, 5) | (332, 328, …, 4) | (292, 64, 64) | −20.7581431… |
| 96 | (385, 381, …, 5) | (380, 376, …, 4) | (334, 73, 73) | −643.5370469… |

Every value the preprint prints for these two examples on its pages 25–26 and 78 agrees: for 96 rows (its p. 26), the degree 186, the sign pattern (only the linear coefficient negative), the signs of P at 1/2048, 1/512, 1/128 and 1/64, exactly two positive real roots, both simple, their values and their ratio; for 84 rows (its p. 78), the degree 162, the linear coefficient in (−21, −20), `[t²](1 + 664t)P` in (−8, −7), and that only the linear coefficient is negative.

The program's transfer-matrix identity is proved within this project and not independently read. At these sizes its values rest on it alone: a row-by-row tableau count confirms P(1) and P(2) at both examples, while the linear coefficient depends on all values up to the degree. At small sizes it agrees with lrcalc-rs's whole polynomials, computed from the raw triples (by exact interpolation of its `coef` values over a proved degree bound, not from its `lr-stretch-hvector` output; see [R7.3](../research-record/README.md#r7-3)), on 319 cases (77, 85 + 28 and 129 at row lengths 3, 4 and 5), with barvinok's whole polynomials, a different model class, on 78 (71 + 7), and with the row-by-row count on 776 small checks. The only disagreements, four triples whose Littlewood–Richardson coefficient is 0, trace to a defect in this project's barvinok adapter, since fixed.

## What was not checked

- The preprint's second route (§1.4), its evaluation at one very large stretch, was not checked at Cases A and B.
- The interval-integral sum on p. 10, and its integration, were not checked term by term.
- The preprint's own code was not run or read.
- Polynomiality is a cited theorem, not re-proved.
- The preprint's Theorems 2–5, its other examples (including the 73-row one and those with a negative quadratic or cubic coefficient) and the rest of its appendices were not checked. *(Corrected 12 December 2026: this line said "Theorems 2–4"; the preprint states five theorems.)*
- The preprint's other pages were inventoried, not verified.
- The containment check did not compare the preprint's other examples with the theorems here, and did not search for triples with the same polynomial outside the twelve presentations of the four.
- No program built on a different counting model reaches the two linear coefficients, and no counting certificate was assembled for these triples.

## Standing

This is an internal check, made and reviewed inside this project only. It is not a proof, a formal verification or an external review, and it adds nothing to the preprint's mathematics. Its limits: at 372 and 374 rows the values rest on one mathematical model, and at 84 and 96 rows on one program, not yet checked by a second method. The results proved in this repository keep their stated scopes; the claimed examples lie far above rank six. No program, data file or proof is published with this page. If a later check changes this picture, the correction is dated under [Current status](../../README.md#current-status), which supersedes this page.
