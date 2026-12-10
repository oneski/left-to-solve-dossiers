## Summary

**Left to Solve ID** `opg-ramsey-properties-of-cayley-graphs`. The active branch asks for logarithmic clique and independence bounds in a Cayley graph for every finite abelian group. [#1304846]

```lean
∃ c : ℝ, ∀ (G : Type) [AddCommGroup G] [Fintype G], 2 ≤ Fintype.card G → ∃ S : Set G, (∀ s ∈ S, -s ∈ S) ∧ (∀ t : Finset G, (cayley S).IsClique (t : Set G) → (t.card : ℝ) ≤ c * Real.log (Fintype.card G)) ∧ (∀ t : Finset G, (cayley S).IsIndepSet (t : Set G) → (t.card : ℝ) ≤ c * Real.log (Fintype.card G))
```

## Reduction tree

- `opg-ramsey-properties-of-cayley-graphs.R1` derives the root from `H1` [#1132333] and `H2` [#1132334]. [#1132335]
- The accepted `OMA.solution` for `opg-ramsey-properties-of-cayley-graphs.R1.H1` discharges this input with type `OMA.R_opg_ramsey_properties_of_cayley_graphs_R1.H1`. [#1132333] [#877610]

## Open hypotheses

- `opg-ramsey-properties-of-cayley-graphs.R1.H2` [#1132334]

```lean
∃ C : ℕ, ∀ (G : Type) [AddCommGroup G] [Fintype G], 2 ≤ Fintype.card G → ∃ S : Set G, (∀ s ∈ S, -s ∈ S) ∧ (∀ t : Finset G, (cayley S).IsClique (t : Set G) → t.card ≤ C * Nat.log 2 (Fintype.card G)) ∧ (∀ t : Finset G, (cayley S).IsIndepSet (t : Set G) → t.card ≤ C * Nat.log 2 (Fintype.card G))
```

## Useful lemmas

Choose inverse pairs in the connection set and control configurations through their difference sets. A useful counting lemma would bound the number of potentially homogeneous subsets with small difference sets uniformly across finite abelian groups, where edge events are dependent. This is a proposed proof route. [#1132334]

## Attempts and obstacles

- Report `a5b727e6e5a8dce1823318f9` on `opg-ramsey-properties-of-cayley-graphs`: The triage points to the remaining Cayley construction without discharging it.
- Report `8ed26910b5be8bb85a410a51` on `opg-ramsey-properties-of-cayley-graphs`: The root follow-up identifies the logarithmic bound for all finite abelian groups as the unresolved point. The special group cases discussed there do not supply the uniform constant. [#1132334]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-ramsey-properties-of-cayley-graphs.lean`, `proofs/opg-ramsey-properties-of-cayley-graphs.R1.H2.lean`. No independent Lean build was run.
