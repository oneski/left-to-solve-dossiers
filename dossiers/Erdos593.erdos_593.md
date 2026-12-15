# The classification of obligatory triple systems for Erdős Problem 593

**Left to Solve ID** `Erdos593.erdos_593` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos593.erdos_593) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/50a8d8fba500f536fddcce7a52060ac51768c12d/proofs/Erdos593.erdos_593.lean#L6021-L6229)

The file proves the classification conjectured for Erdős Problem 593: a finite 3-uniform hypergraph is obligatory, meaning it appears as a subhypergraph of every 3-uniform hypergraph of chromatic number greater than aleph zero, exactly when after removing isolated vertices it is linear, every triple is incident to a bridge of the incidence graph, and every Berge cycle has even length. [#180686]

## Reduction and accepted work

No reduction files or intermediate leaves are recorded for this problem. The root proposition is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/50a8d8fba500f536fddcce7a52060ac51768c12d/proofs/Erdos593.erdos_593.lean#L6021-L6229) in `proofs/Erdos593.erdos_593.lean`, whose type is `type_of% @Erdos593.erdos_593`. The proof adapts the classification and the accompanying Lean development of Eric Li. It builds a host representation for triple systems, develops the intrinsic conditions on the incidence graph, shows that uncountable chromatic number forces every obligatory system to satisfy them, and conversely constructs an uncountably chromatic host avoiding any system that fails one of the conditions. The nonlinear obstruction uses the triangle system from an earlier accepted proof. [#180686]

## Remaining Lean goal

None. The exact root proposition is proved by the accepted result. [#180686]

## Proof lead

A concrete next step is to remove the reliance on the adapted external development by reproving the host construction inside this repository. The intrinsic-condition machinery is the reusable part. [#180686]

## Verification

**Verification (2026-12-15).** Wiki index `50a8d8fba500f536fddcce7a52060ac51768c12d`. Pinned Git blob `proofs/Erdos593.erdos_593.lean` sha1 `8d62f5e860aca207c0bed842b2785699e36aedd2` (sha256 `b4be62b94c4e40cd60df5cf5f7bb1bfe2121c45d21cf4981f204c8ed850d7af3`), byte-identical at upstream `main` `8ed4f9adb96231169ceac18897ef67211b5f1341` and at the served declaration revision. Brief and frontier checked live; problem record title and Lean statement consulted. Accepted proof read through its full declaration structure and the principal steps of the final argument; No independent Lean build or desk check was run and no wiki write was made. [#180686]
