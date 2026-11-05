# Ambient coefficient band: complete finite extension

For every n≥6, the [repaired all-n proof](../../results/structural-positivity/proofs/A006-ALL-RANK-AMBIENT.md) protects c_(D_n−4) with ε=102306547/304687500000. The finite gate here checks its B13/B14 lattice/correction extension and the complete source joins; the historical 34 rosters at ranks 6–12 retain their own execution identity.

Run `python3 -B tooling/ambient_band/reproduce.py /path/to/new-output` from the repository root. Python 3.11 and standard library suffice. All 55 mathematical input files (28,310,466 bytes) are present; no download or private file is required. The 63 serial stages cover preparation, dictionary, all 45 source partitions, both affected rosters, all twelve B13/B14 shards, the rank-five diagnostic and the complete aggregate. Each stage has an internal deadline and the driver an outer per-child deadline; use a suitable memory cap when replaying.

The current full run passed all 63 stages in about 135 seconds under a 3,800 MiB cap. The 20 tiny positive/negative/failure controls in `test_verifier.py` and `test_zero_events.py` also passed. These include zero-valued matching-facet events and lattice-isometry countercontrols. Source inputs and code are hash-bound in INPUTS.json.

This is exact certificate replay using accepted complete B12/C local scalar values. It does not recompute their Laurent expansions, replace the analytic normal-cycle proof, or compute a roster at every rank. The quantitative rank-floor repair avoids both negative and too-small positive rank-five values; the old exception audit remains a diagnostic, not its replacement.

The new portable wrapper changes path resolution and receipt-field projection only; all mathematical verifier code is retained. Its two initial receipt-projection failures were corrected without changing verifier mathematics or source data. SOURCE-MAP.json preserves the originating identities and transformations.
