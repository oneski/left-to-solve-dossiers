# Erdős Problem 332

**Left to Solve ID** `Erdos332.erdos_332`

Let $A\subseteq \mathbb{N}$ and $D(A)$ be the set of those numbers which occur infinitely often as $a_1 - a_2$ with $a_1, a_2\in A$. What conditions on $A$ are sufficient to ensure $D(A)$ has bounded gaps? The sufficient conditions are the unknown erdos_332.answer. In order to solve this problem one has to provide what the sufficient conditions are, and proof that they imply the desired condition. If the condition is a solution to the problem is up to human judgement. The exact problem statement is marked proved in the live frontier and is proved by the accepted proof result. [#157182]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos332.erdos_332) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L7-L54) [#157182]

## Reduction and accepted work

There are no reduction files and no statement file: the pinned tree contains only `proofs/Erdos332.erdos_332.lean`. The brief supplies the problem statement and Lean statement, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L7-L54) has status `proved`. The proof file also declares [`OMA.answer`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L5) alongside the closing result declaration at [line 8](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L8). The accepted proof file `proofs/Erdos332.erdos_332.lean` has 54 lines (the root namespace) and 2 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L7-L54) occupies lines 7–54. Tactics appearing in that closing proof region include `intro, rw, by_contra, obtain, have, induction, exact, omega, refine, dsimp`. Declarations visible in the closing proof term include [`OMA.answer`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L5). The proof file’s module documentation records: “Positive upper density implies D_A A has bounded gaps (Prikry, Stewart, Tijdeman).”.  In the pinned source the closing declaration has result status `proved` and the live frontier reports the problem as settled. [#157182]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:0, closed:true`. [#157182]

## Remaining Lean goal

None open. The frontier has zero leaves and the brief statement is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L7-L54).

```lean
erdos_332.answer A → HasBoundedGaps (D_A A)
```

The statement recorded in the brief features implication. The accepted declaration has recorded signature `Erdos332.erdos_332.answer = OMA.answer → type_of% @Erdos332.erdos_332`, and its source theorem type matches that recorded signature; the brief's Lean and statement metadata were checked for completeness and the result polarity was matched to the live frontier. [#157182]

## Proof lead

No proof work remains for the literal statement: it is proved by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L7-L54). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L7-L54) together with the brief Lean statement and the pinned proof file. The source-level helper landmarks to inspect first are [`OMA.answer`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/Erdos332.erdos_332.lean#L5); check their exact binder types before reuse. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#157182]

The formal scope is exactly the brief statement and the accepted proof declaration in `proofs/Erdos332.erdos_332.lean`; no semantic strengthening or weakening outside that type was checked, and no statement file or reduction file exists for this problem. [#157182]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `2d7e08e8f496e94fa5c41b790fac2a1101818efc` and upstream `main` `bb053066b60d23cca74093468881e8f01611d39e`. Exact accepted result path: `proofs/Erdos332.erdos_332.lean` lines 7–54 for the closing result declaration; no statement path or reduction path exists in the pinned tree. Pinned Git blobs: `proofs/Erdos332.erdos_332.lean` sha1 `2799dc4febc1bd049f1a56198ce2e4023a4d688d` (sha256 `8218279cc0a424be0663ac718f6c31d6c265c95e66899eb4b29cbc509ffe3562`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `bb053066b60d23cca74093468881e8f01611d39e`. The proof file was parsed and reviewed, the result name, type and polarity were matched to the source and brief, citations were matched to live declaration records, and the frontier was reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#157182]
