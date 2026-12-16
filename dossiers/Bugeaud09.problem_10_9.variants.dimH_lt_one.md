# Bugeaud Collection of Conjectures and Open Questions: Mahler's Z-numbers — dimH lt one

**Left to Solve ID** `Bugeaud09.problem_10_9.variants.dimH_lt_one`

Flatto, Lagarias, and Pollington [FLP95] proved that the set of Z-numbers has Hausdorff dimension strictly less than $1$. The exact problem statement is marked proved in the live frontier and is proved by the accepted proof result. [#10540]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud09.problem_10_9.variants.dimH_lt_one) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) [#10540]

## Reduction and accepted work

There are no reduction files and no statement file: the pinned tree contains only `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean`. The brief supplies the problem statement and Lean statement, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) has status `proved`. The proof file contains only the closing result declaration at [line 7](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7). The accepted proof file `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean` has 20 lines (the root namespace) and 1 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) occupies lines 7–20. Tactics appearing in that closing proof region include `let, refine, intro, by_contra, field_simp, simp`. No other local declaration name is visibly invoked by the closing proof term. The proof file’s module documentation records: “Mahler: for a Z-number each floor of x * (3 / 2) ^ n determines the next one, so the first floor determines the Z-number. The set is countable, hence of Hausdorff dimension zero.”.  In the pinned source the closing declaration has result status `proved` and the live frontier reports the problem as settled. [#10540]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:0, closed:true`. [#10540]

## Remaining Lean goal

None open. The frontier has zero leaves and the brief statement is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20).

```lean
dimH {ξ : ℝ | IsZNumber ξ} < 1
```

The statement recorded in the brief features strict inequality. The accepted declaration has recorded signature `type_of% @Bugeaud09.problem_10_9.variants.dimH_lt_one`, and its source theorem type matches that recorded signature; the brief's Lean and statement metadata were checked for completeness and the result polarity was matched to the live frontier. [#10540]

## Proof lead

No proof work remains for the literal statement: it is proved by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) together with the brief Lean statement and the pinned proof file. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#10540]

The formal scope is exactly the brief statement and the accepted proof declaration in `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean`; no semantic strengthening or weakening outside that type was checked, and no statement file or reduction file exists for this problem. [#10540]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `2d7e08e8f496e94fa5c41b790fac2a1101818efc` and upstream `main` `bb053066b60d23cca74093468881e8f01611d39e`. Exact accepted result path: `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean` lines 7–20 for the closing result declaration; no statement path or reduction path exists in the pinned tree. Pinned Git blobs: `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean` sha1 `d15a94b83e852f268afb3fc3e8194ad68194eab7` (sha256 `67f13fb0d8d6e73120dfb0b9edcce112e45d32ed8a61d3b4400edd53e8cbbb62`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `bb053066b60d23cca74093468881e8f01611d39e`. The proof file was parsed and reviewed, the result name, type and polarity were matched to the source and brief, citations were matched to live declaration records, and the frontier was reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#10540]
