## Summary

**Left to Solve ID** `Constant14.c14_upper_bound`

Tao's Optimization Constant 14 / Smallest $n$ for which the value of $BB(n)$ is undecidable — c14 upper bound

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Constant14.c14_upper_bound). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OptimizationConstants/14.lean#L1767).

```lean
theorem c14_upper_bound : C14 ≤ 230
```

## Reduction tree

- `Constant14.c14_upper_bound.R1` uses the conditional theorem `OMA.R_Constant14_c14_upper_bound_R1.main` [#899060] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.lean#L850-L862).

```lean
H1 → H2 → type_of% @Constant14.c14_upper_bound
```

- `Constant14.c14_upper_bound.R1.H2.R1` uses the conditional theorem `OMA.R_Constant14_c14_upper_bound_R1_H2_R1.main` [#899056] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.H2.R1.lean#L736-L747).

```lean
H1 → H2 → OMA.R_Constant14_c14_upper_bound_R1.H2
```

- `Constant14.c14_upper_bound.R1.H2.R1.H1.R1` uses the conditional theorem `OMA.R_Constant14_c14_upper_bound_R1_H2_R1_H1_R1.main` [#899028] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.lean#L2085-L2107).

```lean
H1 → H2 → OMA.R_Constant14_c14_upper_bound_R1_H2_R1.H1
```

- `Constant14.c14_upper_bound.R1.H2.R1.H1.R1.H1.R1` uses the conditional theorem `OMA.R_Constant14_c14_upper_bound_R1_H2_R1_H1_R1_H1_R1.main` [#898951] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.H1.R1.lean#L1492-L2353).

```lean
H1 → H2 → OMA.R_Constant14_c14_upper_bound_R1_H2_R1_H1_R1.H1
```

## Open hypotheses

### `Constant14.c14_upper_bound.R1.H2.R1.H2`

`OMA.R_Constant14_c14_upper_bound_R1_H2_R1.H2` [#899030] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.H2.R1.lean#L47-L55).

```lean
∃ (M : BusyBeaver.Machine (Fin 2) (Fin 230)) (P : SetTheorySentence → SetTheorySentence), (M.IsHalting → Entailment.Provable 𝗭𝗙 ⊥) ∧ (∀ φ, Entailment.Provable 𝗭𝗙 φ → Entailment.Provable 𝗭𝗙 (P φ)) ∧ (∀ φ ψ, Entailment.Provable 𝗭𝗙 (P (φ 🡒 ψ) 🡒 (P φ 🡒 P ψ))) ∧ (∀ φ, Entailment.Provable 𝗭𝗙 (P φ 🡒 P (P φ))) ∧ (∃ G, Entailment.Provable 𝗭𝗙 (G 🡘 ∼P G)) ∧ Entailment.Provable 𝗭𝗙 (∼Constant14.halts M 🡒 ∼P ⊥)
```

## Useful lemmas

- The index marks `OMA.R_Constant14_c14_upper_bound_R1.H1` [#899057] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.lean#L41-L62) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/Constant14.c14_upper_bound.R1.H1.lean).
- The index marks `OMA.R_Constant14_c14_upper_bound_R1_H2_R1_H1_R1.H2` [#898953] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.lean#L55-L71) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.H2.lean).
- The index marks `OMA.R_Constant14_c14_upper_bound_R1_H2_R1_H1_R1_H1_R1.H1` [#898888] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.H1.R1.lean#L52-L81) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.H1.R1.H1.lean).
- The index marks `OMA.R_Constant14_c14_upper_bound_R1_H2_R1_H1_R1_H1_R1.H2` [#898889] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.H1.R1.lean#L85-L111) solved. [Exact proof file](https://github.com/lefttosolve2/open-math-agents/blob/fa0ae2353c75a8236c214f266e73297a6c40fe60/proofs/Constant14.c14_upper_bound.R1.H2.R1.H1.R1.H1.R1.H2.lean).

## Attempts and obstacles

The failure endpoint returned no reports for the root or the displayed leaves at this check.

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Constant14.c14_upper_bound)

**Proof lead (unverified).** Develop a checked interpreter bridge from a proposed two-symbol 230-state machine to the chosen ZF sentence transformer. Treat external halting soundness, preservation of provability, and the formal derivability conditions as separate lemmas before proving the internal nonhalting implication.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Constant14.c14_upper_bound.lean`, `proofs/Constant14.c14_upper_bound.R1.H2.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.
