# Minimum-rank negative coefficients

**Final edition, December 2026. Accepted in the proof campaign's record. It rests on the rank-six theorem, whose standing it inherits, and on a cited classical factorization.**

## Statement

Let P(t) be a whole ordinary stretched LR polynomial, with λ outer; let n be its maximum trimmed rank and d its actual degree. Physical stretching, the saturated counting lattice, zeros, ties and all boundary strata remain part of the statement. If any such polynomial has a negative coefficient, choose one of minimum rank. Then:

1. its rank is at least seven: n ≥ 7;
2. it has no proper multiplicity-one essential Horn factorization.

## Argument

By the rank-six theorem, every ordinary coefficient at rank at most six is nonnegative, so n ≥ 7. A proper multiplicity-one essential Horn factorization would write P as a product of complete ordinary LR polynomials of lower rank. By minimality their coefficients are nonnegative, and a product of polynomials with nonnegative coefficients has nonnegative coefficients, so P would have no negative coefficient. A minimum-rank witness therefore has no such factorization.

## Premises

- **The rank-six theorem:** [whole ordinary rank at most six](../rank-six-positivity/README.md). This page inherits its standing, as stated there.
- **The factorization on a proper multiplicity-one essential Horn facet:** Ressayre, *Reductions for branching coefficients*, section 4.1, Theorem 5, equation (16), as cited, with its conditions, in the row "Whole-count Horn factorization" of [the classical inputs](../../REFERENCE-NOTES.md#classical-inputs). The [finite-box paper](../../papers/finite-box.md) uses the same factorization as an operation.
- **Products:** a product of polynomials with nonnegative coefficients has nonnegative coefficients.

## Limit

The argument uses the factorization of the polynomial only. It does not assume that the original polytope itself factors as a product on such a facet; that statement for the polytope is open.

## Standing

Accepted in the proof campaign's record. No finite certificate and no other result of the campaign is used.
