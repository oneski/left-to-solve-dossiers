# Bugeaud Collection of Conjectures and Open Questions: Mahler's Z-numbers — dimH lt one

**Left to Solve ID** `Bugeaud09.problem_10_9.variants.dimH_lt_one` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud09.problem_10_9.variants.dimH_lt_one) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20)

## Summary

Flatto, Lagarias, and Pollington [FLP95] proved that the set of Z-numbers has Hausdorff dimension strictly less than $1$. The exact problem statement is marked proved in the live frontier and is proved by the accepted proof result. [#10540]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud09.problem_10_9.variants.dimH_lt_one) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) [#10540]

## Reduction tree

The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) proves `Bugeaud09.problem_10_9.variants.dimH_lt_one` directly. Its type is `type_of% @Bugeaud09.problem_10_9.variants.dimH_lt_one`. The brief lists no reductions. [#10540]

## Open hypotheses

None open. The frontier has zero leaves and the brief statement is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20).

```lean
dimH {ξ : ℝ | IsZNumber ξ} < 1
```

The statement recorded in the brief features strict inequality. The accepted declaration has recorded signature `type_of% @Bugeaud09.problem_10_9.variants.dimH_lt_one`, and its source theorem type matches that recorded signature; the brief's Lean and statement metadata were checked for completeness and the result polarity was matched to the live frontier. [#10540]

## Useful lemmas

There are no reduction files and no statement file: the pinned tree contains only `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean`. The brief supplies the problem statement and Lean statement, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) has status `proved`. The proof file contains only the closing result declaration at [line 7](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7). The accepted proof file `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean` has 20 lines (the root namespace) and 1 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) occupies lines 7–20. Tactics appearing in that closing proof region include `let, refine, intro, by_contra, field_simp, simp`. No other local declaration name is visibly invoked by the closing proof term. The proof file’s module documentation records: “Mahler: for a Z-number each floor of x * (3 / 2) ^ n determines the next one, so the first floor determines the Z-number. The set is countable, hence of Hausdorff dimension zero.”.  In the pinned source the closing declaration has result status `proved` and the live frontier reports the problem as settled. [#10540]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:0, closed:true`. [#10540]

## Attempts and obstacles

No proof work remains for the literal statement: it is proved by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) together with the brief Lean statement and the pinned proof file. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#10540]

The formal scope is exactly the brief statement and the accepted proof declaration in `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean`; no semantic strengthening or weakening outside that type was checked, and no statement file or reduction file exists for this problem. [#10540]

**Verification (2026-12-17).** The wiki brief and frontier show a settled root with no open leaves. The index at `0b5fa447066414543d811398f06b6af6aba9c49f` lists one proof file and no separate statement file. The accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/0b5fa447066414543d811398f06b6af6aba9c49f/proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean#L7-L20) has type `type_of% @Bugeaud09.problem_10_9.variants.dimH_lt_one`. Checked `proofs/Bugeaud09.problem_10_9.variants.dimH_lt_one.lean` (Git blob `d15a94b83e852f268afb3fc3e8194ad68194eab7`, SHA-256 `67f13fb0d8d6e73120dfb0b9edcce112e45d32ed8a61d3b4400edd53e8cbbb62`) against the index and upstream `main` `bdd68ff2dd82249adfa67924c3d3d951b9bc7056`. No independent Lean build or desk check. [#10540]
