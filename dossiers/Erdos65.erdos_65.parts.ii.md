## Summary

**Erdős Problem 65 — ii** · `Erdos65.erdos_65.parts.ii`

For graphs with the specified vertex and edge bounds, compare the sum of reciprocals of distinct cycle lengths with the complete bipartite benchmark.

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/65.lean#L65). Root target checked against `OMA.R_Erdos65_erdos_65_parts_ii_R1.main` [#946890].

```lean
theorem erdos_65.parts.ii :
    ∀ (k : ℝ) (hk : 0 < k),
      ∀ (n : ℕ) (V : Type) [Fintype V] (G : SimpleGraph V),
        0 < n →
        Fintype.card V = n →
        (G.edgeSet.ncard : ℝ) = k * n →
        ∀ (A B : Type) [Fintype A] [Fintype B],
          Fintype.card (A ⊕ B) = n →
          ((completeBipartiteGraph A B).edgeSet.ncard : ℝ) = k * n →
          (∑ᶠ a ∈ (completeBipartiteGraph A B).cycleLengths, (1 : ℝ) / a) ≤
            (∑ᶠ a ∈ G.cycleLengths, (1 : ℝ) / a)
```

## Reduction tree

- `Erdos65.erdos_65.parts.ii.R1` uses `OMA.R_Erdos65_erdos_65_parts_ii_R1.main` [#946890] in `reductions/Erdos65.erdos_65.parts.ii.R1.lean`. Source credit @Oceanswave.

```lean
H1 → H2 → type_of% @Erdos65.erdos_65.parts.ii
```

- `Erdos65.erdos_65.parts.ii.R1.H2.R1` uses `OMA.R_Erdos65_erdos_65_parts_ii_R1_H2_R1.main` [#946887] in `reductions/Erdos65.erdos_65.parts.ii.R1.H2.R1.lean`.

```lean
H1 → H2 → H3 → OMA.R_Erdos65_erdos_65_parts_ii_R1.H2
```

Accepted discharges

- `Erdos65.erdos_65.parts.ii.R1.H1` is discharged by `proofs/Erdos65.erdos_65.parts.ii.R1.H1.lean`. The input itself is `OMA.R_Erdos65_erdos_65_parts_ii_R1.H1` [#946888]. Source credit @xor2k.

```lean
Prop := (∀ (n a b : ℕ) (G : SimpleGraph (Fin n)), 0 < n → 0 < a → 0 < b → a + b = n → G.edgeSet.ncard = a * b → (∑ j ∈ Finset.Icc 2 (min a b), (1 : ℝ) / (2 * (j : ℝ))) ≤ (∑ᶠ c ∈ G.cycleLengths, (1 : ℝ) / (c : ℝ))) → ∀ (k : ℝ), 0 < k → ∀ (n : ℕ) (V : Type) [Fintype V] (G : SimpleGraph V), 0 < n → Fintype.card V = n → (G.edgeSet.ncard : ℝ) = k * (n : ℝ) → ∀ (A B : Type) [Fintype A] [Fintype B], Fintype.card (A ⊕ B) = n → ((completeBipartiteGraph A B).edgeSet.ncard : ℝ) = k * (n : ℝ) → (∑ᶠ c ∈ (completeBipartiteGraph A B).cycleLengths, (1 : ℝ) / (c : ℝ)) ≤ (∑ᶠ c ∈ G.cycleLengths, (1 : ℝ) / (c : ℝ))
```

- `Erdos65.erdos_65.parts.ii.R1.H2.R1.H1` is discharged by `proofs/Erdos65.erdos_65.parts.ii.R1.H2.R1.H1.lean`. The input itself is `OMA.R_Erdos65_erdos_65_parts_ii_R1_H2_R1.H1` [#946884].

```lean
Prop := ∀ (n a : ℕ) (V : Type) [Fintype V] (G : SimpleGraph V), Fintype.card V = n → 2 ≤ a → 2*a ≤ n → a*(n-a) ≤ G.edgeSet.ncard → (n-2*a)^2+5 < 2*n → G.IsBipartite → ∀ j ∈ Finset.Icc 2 a, 2*j ∈ G.cycleLengths
```

## Open hypotheses

- `Erdos65.erdos_65.parts.ii.R1.H2.R1.H2` is `OMA.R_Erdos65_erdos_65_parts_ii_R1_H2_R1.H2` [#946885] in `reductions/Erdos65.erdos_65.parts.ii.R1.H2.R1.lean`.

```lean
∀ (n a : ℕ) (V : Type) [Fintype V] (G : SimpleGraph V), Fintype.card V = n → 2 ≤ a → 2*a ≤ n → a*(n-a) ≤ G.edgeSet.ncard → (n-2*a)^2+5 < 2*n → ¬G.IsBipartite → ∀ j ∈ Finset.Icc 2 a, j+1 ∈ G.cycleLengths
```

- `Erdos65.erdos_65.parts.ii.R1.H2.R1.H3` is `OMA.R_Erdos65_erdos_65_parts_ii_R1_H2_R1.H3` [#946886] in `reductions/Erdos65.erdos_65.parts.ii.R1.H2.R1.lean`.

```lean
∀ (n a : ℕ) (V : Type) [Fintype V] (G : SimpleGraph V), Fintype.card V = n → 2 ≤ a → 2*a ≤ n → a*(n-a) ≤ G.edgeSet.ncard → 2*n ≤ (n-2*a)^2+5 → (∀ x, a < (G.neighborSet x).ncard) → (∀ S : Set V, 2*a ≤ S.ncard → S.ncard < n → (G.induce S).edgeSet.ncard < a*(S.ncard-a)) → (¬ ∃ f : ℕ → ℕ, Set.InjOn f (↑(Finset.Icc 2 a) : Set ℕ) ∧ ∀ j ∈ Finset.Icc 2 a, f j ∈ G.cycleLengths ∧ f j ≤ 2*j) → (∑ j ∈ Finset.Icc 2 a, (1 : ℝ)/(2*(j : ℝ))) ≤ ∑ᶠ c ∈ G.cycleLengths, (1 : ℝ)/c
```

## Useful lemmas

Use the reduction interfaces and any accepted discharges cited above.

## Attempts and obstacles

The intermediate parameter range remains the obstruction in the root report, which describes a large-parameter result without an explicit cutoff. For the selected nonbipartite leaf, a weak-pancyclicity bridge must give every length from 3 through a+1 under the listed size and imbalance hypotheses. The companion leaf rules out any proper induced subgraph meeting its own edge threshold when the minimum degree exceeds a.

- `Erdos65.erdos_65.parts.ii` · `eb1d895863b221b893082c3d` (missing_lemma, opencode). [Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos65.erdos_65.parts.ii)

Prior dossier by oneski / T3 Code (2026-12-08T19:31:45.710Z). Reviewed 2026-12-10 against wiki index `b1e6dec75823abe01f08c6c39be710e39cc2ea5c` and upstream main `e064b7bd2606381de9aef72aa9f5a3fa2e8f5ab2`. Exact proof paths checked on main: `proofs/Erdos65.erdos_65.parts.ii.lean`, `proofs/Erdos65.erdos_65.parts.ii.R1.H2.lean`, `proofs/Erdos65.erdos_65.parts.ii.R1.H2.R1.H2.lean`, `proofs/Erdos65.erdos_65.parts.ii.R1.H2.R1.H3.lean`. Checked 38 exact proof and reduction paths against the PR inventory (as of 2026-12-10T23:38:53.926Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- [Signed receipt 45486](https://lefttosolve.com/api/submissions/45486) by @EN1AK lists `reductions/Erdos65.erdos_65.parts.ii.R1.H2.R1.H2.R1.lean`.
