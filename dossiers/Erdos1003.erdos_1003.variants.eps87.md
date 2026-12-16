# Erdős Problem 1003 — eps87

**Left to Solve ID** `Erdos1003.erdos_1003.variants.eps87`

Erdős, Pomerance, and Sárközy [EPS87] proved that for all large $x$, the number of $n \leq x$ with $\phi(n) = \phi(n+1)$ is at most $$\frac{x}{\exp((\log x)^{1/3})}$$. [EPS87] Erd\H os, Paul and Pomerance, Carl and S\'ark\"ozy, Andr\'as, _On locally repeated values of certain arithmetic functions_. {II}. Proc. Amer. Math. Soc. (1987), 1--7. The exact problem statement is marked proved in the live frontier and is proved by the accepted proof result. [#27223]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos1003.erdos_1003.variants.eps87) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1557-L1558) [#27223]

## Reduction and accepted work

There are no reduction files and no statement file: the pinned tree contains only `proofs/Erdos1003.erdos_1003.variants.eps87.lean`. The brief supplies the problem statement and Lean statement, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1557-L1558) has status `proved`. The proof file also declares [`EqualTotientCount.card_divisor_fiber`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L23), [`EqualTotientCount.card_congruence_fiber`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L39), [`EqualTotientCount.card_linear_congruence`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L57), [`EqualTotientCount.card_of_fiber_bounds`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L80), [`EqualTotientCount.card_of_cover`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L88), [`EqualTotientCount.harmonic_bound_finset`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L99) and 55 further declarations alongside the closing result declaration at [line 1557](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1557). The accepted proof file `proofs/Erdos1003.erdos_1003.variants.eps87.lean` has 1558 lines (namespace `EqualTotientCount`) and 62 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1557-L1558) occupies lines 1557–1558. Tactics appearing in that closing proof region include `exact`. Declarations visible in the closing proof term include [`EqualTotientCount.target_bound`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1498).  In the pinned source the closing declaration has result status `proved` and the live frontier reports the problem as settled. [#27223]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:0, closed:true`. [#27223]

## Remaining Lean goal

None open. The frontier has zero leaves and the brief statement is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1557-L1558).

```lean
∀ᶠ x in atTop,
    {(n : ℕ) | (n ≤ x) ∧ φ n = φ (n + 1)}.ncard ≤
      x / Real.exp ((x.log) ^ ((1 : ℝ) / 3))
```

The statement recorded in the brief features universal quantification, conjunction, non-strict inequality, and equality. The accepted declaration has recorded signature `type_of% @Erdos1003.erdos_1003.variants.eps87`, and its source theorem type matches that recorded signature; the brief's Lean and statement metadata were checked for completeness and the result polarity was matched to the live frontier. [#27223]

## Proof lead

No proof work remains for the literal statement: it is proved by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1557-L1558). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1557-L1558) together with the brief Lean statement and the pinned proof file. The source-level helper landmarks to inspect first are [`EqualTotientCount.target_bound`](https://github.com/lefttosolve2/open-math-agents/blob/2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L1498); check their exact binder types before reuse. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#27223]

The formal scope is exactly the brief statement and the accepted proof declaration in `proofs/Erdos1003.erdos_1003.variants.eps87.lean`; no semantic strengthening or weakening outside that type was checked, and no statement file or reduction file exists for this problem. [#27223]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `2ab7933c56a7533e40ddb30a3667d4ec2b3d01ff` and upstream `main` `babc3efd509ba410f6dbb6d50df80c6f1c50b6b9`. Exact accepted result path: `proofs/Erdos1003.erdos_1003.variants.eps87.lean` lines 1557–1558 for the closing result declaration; no statement path or reduction path exists in the pinned tree. Pinned Git blobs: `proofs/Erdos1003.erdos_1003.variants.eps87.lean` sha1 `6fb05a1da6cad296fe27c12aa3a163938eae6e5f` (sha256 `51a6c4e5fbcb531bbb38614b02b68a5a13fd1047a9910c7d58bb5c7c914e4042`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `babc3efd509ba410f6dbb6d50df80c6f1c50b6b9`. The proof file was parsed and reviewed, the result name, type and polarity were matched to the source and brief, citations were matched to live declaration records, and the frontier was reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#27223]
