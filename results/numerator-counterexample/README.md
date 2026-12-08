# A negative LR stretching numerator

For the **outer** partition λ=(4,4,3,3,2,2,1,1) and inner partitions μ=(3,3,2,2,1,1), ν=(2,2,2,1,1), the complete stretching polynomial is

```math
P(t)=\binom{t+4}{4}\frac{t^2+5t+30}{30},\qquad
\sum_{t\ge0}P(t)z^t=\frac{1-z+z^2}{(1-z)^7}.
```

Every ordinary coefficient of P is positive. The numerator has a negative coefficient, so this is a counterexample to the **KTT numerator conjecture**, separate from the ordinary-coefficient KTT conjecture. For the status of the ordinary-coefficient conjecture, see [Current status](../../README.md#current-status). No global minimum-rank claim is made.

The same triple, first published here in the commit of 5 November 2026 (`e81b1d3`), also appears as a counterexample to PH3 (the preprint's name for the numerator conjecture) in Appendix A.2 (pp. 62–64) of Y. Xin, *Counterexamples and prescribed coefficients in stretched Littlewood–Richardson polynomials* (Zenodo, version 1, 26 November 2026, [doi:10.5281/zenodo.24435502](https://doi.org/10.5281/zenodo.24435502)).

The [proof and exact degree certificate](PROOF.md) give dimension six and six lattice points at stretch one. The [raw certificate](anc/rank8-dimension-certificate.json) and two independently written models make the entire polynomial reproducible:

```sh
python3 -B results/numerator-counterexample/reproduce.py
```

Python 3.11 or later and the standard library suffice. The command regenerates all 84 hive inequalities and their saturated affine chart, checks the degree certificate, counts LR tableaux and hive points from the raw partitions at t=0,...,12, and reconstructs the exact coefficients. Values 0,...,6 determine the polynomial under the proved degree bound; values 7,...,12 are unused checks. The two counters share only the raw partitions. The retained historical checker has a narrower scope documented in [ancillary notes](anc/README.log).

The numerator itself was already published in matrix semi-invariant theory: see [Makam, Section 6](https://arxiv.org/pdf/1510.08420) and [Domokos–Drensky](https://arxiv.org/pdf/1101.3178). The review manuscript explains its LR identification. A bounded search found no earlier explicit LR/KTT refutation, but Google Scholar/MathSciNet coverage is incomplete and worldwide novelty is not asserted.

The older [corrected census statement](anc/census-statement.log) is reported context only. Its ranks and bounds apply to reduced forms, it distinguishes G1 from full-numerator coverage, and its large spools are outside this minimal package. No large census was repeated for this update, and no census is a premise of the witness.

A rank-twelve triple with the same reduced numerator, outer partition (4³,3⁶,2³) and both inner partitions (3³,2³,1³), has $P(t)=\binom{t+8}{8}\frac{t^2+9t+90}{90}$, with every ordinary coefficient positive and $P(1)=10$. It was computed by two engines from the raw triple; its reproduction package is held in the research archive and is not part of this module. [Results table](../../RESULTS.md#numerator-and-classical-type-counterexamples)

The [research record](../research-record/README.md#r1-19) states, at one internal reading with its recorded weaknesses, that the conjecture fails Horn-strictly at every rank from eight, with `h*₁` unbounded below (R1.19).

The rank-eight witness above has an exact computer-assisted certificate and hand argument, with independent AI review recorded separately. It is not a Lean proof or an assertion of external human review. The rank-twelve predecessor was recorded in the project's Astra002 session; the smaller example and initial hand certificate came from the Claude-assisted workflow. The present raw-input reconstruction and exposition were prepared with GPT-6 Astra under Chris Hadad's direction.
