# Six-neuron code A.2 (9)

**Left to Solve ID** `neural-code-six-neurons-6max-9`

Verify an open convex realization of the ninth code in the six-facet list. [#3956504]

[Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/c3ce0bbdbc81ec097c346099b708980ee8be1d12/statements/neural-code-six-neurons-6max-9.lean#L34-L35) · [Wiki problem](https://wiki.lefttosolve.com/problem/neural-code-six-neurons-6max-9)

## Reduction and accepted work

The index records [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/c3ce0bbdbc81ec097c346099b708980ee8be1d12/proofs/neural-code-six-neurons-6max-9.lean#L525-L528) [#3950132] as proved. Its exact target is

> `type_of% @OMA.S_neural_code_six_neurons_6max_9.main`


## Remaining Lean goal

The frontier marks `neural-code-six-neurons-6max-9` settled. No open leaf remains. The indexed target [`OMA.S_neural_code_six_neurons_6max_9.main`](https://github.com/lefttosolve2/open-math-agents/blob/c3ce0bbdbc81ec097c346099b708980ee8be1d12/statements/neural-code-six-neurons-6max-9.lean#L34-L35) [#3956504] reads

> `IsConvexCode code`

## Proof lead

Suggested proof audit (unverified). Build the atom table using the source-to-Lean shift from labels 1 through 6 to 0 through 5. For each facet intersection distinguish membership in the downward closure from existence of a point outside every inactive set, including the all-inactive atom. [#3956504]

## Verification

2026-12-28 · Wiki index `c3ce0bbdbc81ec097c346099b708980ee8be1d12`. Compared the [brief](https://wiki.lefttosolve.com/api/brief/neural-code-six-neurons-6max-9) and [frontier](https://wiki.lefttosolve.com/api/frontier/neural-code-six-neurons-6max-9). Evidence is limited to indexed declarations. Binder excerpts ending mid-expression continue in the pinned source. No independent Lean replay.
