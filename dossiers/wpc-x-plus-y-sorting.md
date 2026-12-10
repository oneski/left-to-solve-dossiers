## Summary

**Left to Solve ID** `wpc-x-plus-y-sorting`. The problem asks for an asymptotically faster algorithm in the indexed machine model for sorting the sums of two sorted lists. [#1307326]

```lean
∃ (P : List Instr) (c : ℕ) (T : ℕ → ℕ), SortsXY P c T ∧ (fun n : ℕ => (T n : ℝ)) =o[Filter.atTop] (fun n : ℕ => (n : ℝ) ^ 2 * Real.log n)
```

## Reduction tree

- `wpc-x-plus-y-sorting.R1` derives the root from `H1` [#1136991] and `H2` [#1136992]. [#1136993]
- The accepted `OMA.solution` for `wpc-x-plus-y-sorting.R1.H1` in `proofs/wpc-x-plus-y-sorting.R1.H1.lean` has type `OMA.R_wpc_x_plus_y_sorting_R1.H1`. [#1136991] [#886611]

## Open hypotheses

- `wpc-x-plus-y-sorting.R1.H2` [#1136992]

```lean
∃ (P : List Instr) (c : ℕ) (T : ℕ → ℕ), (∀ (n : ℕ) (X Y : Fin n → ℝ), Monotone X → Monotone Y → ∃ s : State, run P (c * (Nat.log 2 n + 1)) X Y (T n) (init n) = some s ∧ s.out.Perm (List.product (List.range n) (List.range n)) ∧ s.out.Pairwise (fun p q => readIn X p.1 + readIn Y p.2 ≤ readIn X q.1 + readIn Y q.2)) ∧ (fun n : ℕ => (T n : ℝ)) =o[Filter.atTop] (fun n : ℕ => (n : ℝ) ^ 2 * Real.log n)
```

## Useful lemmas

Represent the merge of the monotone rows as an explicit instruction sequence and prove the permutation and ordering invariants against the interpreter. The remaining issue is bounding the execution by T(n)=o(n² log n), including word-level access and output costs in the exact instruction model. This is a proposed proof route. [#1136992]

## Attempts and obstacles

- Report `8fd642fd384b7a6bb3e06f73` on `wpc-x-plus-y-sorting`: The machine-model audit checked word truncation and load/store behavior and found no shortcut. The unresolved requirement is the subquadratic-logarithmic time bound with correct output under that model. [#1136992]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wpc-x-plus-y-sorting.lean`, `proofs/wpc-x-plus-y-sorting.R1.H2.lean`. No independent Lean build was run.
