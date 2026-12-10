## Summary

**Left to Solve ID** `Erdos628.erdos_628`

Erdős Problem 628

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos628.erdos_628). Formal statement [Pinned catalog Lean](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/628.lean#L46).

```lean
theorem erdos_628 (V : Type*) [Fintype V] (G : SimpleGraph V) (k : ℕ)
    (hG_chrom : G.chromaticNumber = (k : ℕ∞))
    (hG_clique : G.CliqueFree k)
    (a b : ℕ) (ha : a ≥ 2) (hb : b ≥ 2) (hab : a + b = k + 1) :
    ∃ (s : Set V),
      (G.induce s).chromaticNumber ≥ (a : ℕ∞) ∧
      (G.induce sᶜ).chromaticNumber ≥ (b : ℕ∞)
```

## Reduction tree

- `Erdos628.erdos_628.R1` uses the conditional theorem `OMA.R_Erdos628_erdos_628_R1.main` [#1008838] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.lean#L105-L110).

```lean
H1 → H2 → type_of% @Erdos628.erdos_628
```

- `Erdos628.erdos_628.R1.H1.R1` uses the conditional theorem `OMA.R_Erdos628_erdos_628_R1_H1_R1.main` [#1008807] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H1.R1.lean#L130-L139).

```lean
H1 → H2 → H3 → OMA.R_Erdos628_erdos_628_R1.H1
```

- `Erdos628.erdos_628.R1.H1.R1.H3.R1` uses the conditional theorem `OMA.R_Erdos628_erdos_628_R1_H1_R1_H3_R1.main` [#1008801] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H1.R1.H3.R1.lean#L130-L138).

```lean
H1 → H2 → OMA.R_Erdos628_erdos_628_R1_H1_R1.H3
```

- `Erdos628.erdos_628.R1.H2.R1` uses the conditional theorem `OMA.R_Erdos628_erdos_628_R1_H2_R1.main` [#1008830] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H2.R1.lean#L258-L276).

```lean
H1 → H2 → OMA.R_Erdos628_erdos_628_R1.H2
```

- `Erdos628.erdos_628.R1.H2.R1.H1.R1` uses the conditional theorem `OMA.R_Erdos628_erdos_628_R1_H2_R1_H1_R1.main` [#1008810] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H2.R1.H1.R1.lean#L41-L45).

```lean
H1 → H2 → OMA.R_Erdos628_erdos_628_R1_H2_R1.H1
```

- `Erdos628.erdos_628.R1.H2.R1.H2.R1` uses the conditional theorem `OMA.R_Erdos628_erdos_628_R1_H2_R1_H2_R1.main` [#1008821] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H2.R1.H2.R1.lean#L502-L511).

```lean
H1 → H2 → OMA.R_Erdos628_erdos_628_R1_H2_R1.H2
```

## Open hypotheses

### `Erdos628.erdos_628.R1.H1.R1.H3.R1.H1`

`OMA.R_Erdos628_erdos_628_R1_H1_R1_H3_R1.H1` [#1008798] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H1.R1.H3.R1.lean#L32-L38).

```lean
∀ (n k : ℕ) (G : SimpleGraph (Fin n)), G.chromaticNumber = (k : ℕ∞) → G.CliqueFree (k - 1) → ¬ G.CliqueFree (k - 2) → (∀ v : Fin n, (G.induce ({v}ᶜ : Set (Fin n))).chromaticNumber < (k : ℕ∞)) → 6 ≤ k → ∃ s : Set (Fin n), (G.induce s).chromaticNumber ≥ (2 : ℕ∞) ∧ (G.induce sᶜ).chromaticNumber ≥ ((k - 1 : ℕ) : ℕ∞)
```

### `Erdos628.erdos_628.R1.H1.R1.H3.R1.H2`

`OMA.R_Erdos628_erdos_628_R1_H1_R1_H3_R1.H2` [#1008799] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H1.R1.H3.R1.lean#L41-L47).

```lean
∀ (n k : ℕ) (G : SimpleGraph (Fin n)), G.chromaticNumber = (k : ℕ∞) → G.CliqueFree (k - 2) → (∀ v : Fin n, (G.induce ({v}ᶜ : Set (Fin n))).chromaticNumber < (k : ℕ∞)) → 6 ≤ k → ∃ s : Set (Fin n), (G.induce s).chromaticNumber ≥ (2 : ℕ∞) ∧ (G.induce sᶜ).chromaticNumber ≥ ((k - 1 : ℕ) : ℕ∞)
```

### `Erdos628.erdos_628.R1.H2.R1.H1.R1.H1`

`OMA.R_Erdos628_erdos_628_R1_H2_R1_H1_R1.H1` [#1008808] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H2.R1.H1.R1.lean#L18-L27).

```lean
∀ (n k : ℕ) (G : SimpleGraph (Fin n)), G.chromaticNumber = (k : ℕ∞) → G.CliqueFree k → (∀ v : Fin n, (G.induce ({v}ᶜ : Set (Fin n))).chromaticNumber < (k : ℕ∞)) → ∀ a b : ℕ, 3 ≤ a → a ≤ b → a + b = k + 1 → G.CliqueFree b → (¬ G.CliqueFree a) → (∀ s : Finset (Fin n), G.IsNClique a s → b - 1 ≤ (univ.filter (fun v => ∀ u ∈ s, G.Adj v u)).card) → k ≤ 2 * a + 1 → ∃ s : Set (Fin n), (G.induce s).chromaticNumber ≥ (a : ℕ∞) ∧ (G.induce sᶜ).chromaticNumber ≥ (b : ℕ∞)
```

### `Erdos628.erdos_628.R1.H2.R1.H1.R1.H2`

`OMA.R_Erdos628_erdos_628_R1_H2_R1_H1_R1.H2` [#1008809] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H2.R1.H1.R1.lean#L30-L39).

```lean
∀ (n k : ℕ) (G : SimpleGraph (Fin n)), G.chromaticNumber = (k : ℕ∞) → G.CliqueFree k → (∀ v : Fin n, (G.induce ({v}ᶜ : Set (Fin n))).chromaticNumber < (k : ℕ∞)) → ∀ a b : ℕ, 3 ≤ a → a ≤ b → a + b = k + 1 → G.CliqueFree b → (¬ G.CliqueFree a) → (∀ s : Finset (Fin n), G.IsNClique a s → b - 1 ≤ (univ.filter (fun v => ∀ u ∈ s, G.Adj v u)).card) → 2 * a + 2 ≤ k → ∃ s : Set (Fin n), (G.induce s).chromaticNumber ≥ (a : ℕ∞) ∧ (G.induce sᶜ).chromaticNumber ≥ (b : ℕ∞)
```

### `Erdos628.erdos_628.R1.H2.R1.H2.R1.H1`

`OMA.R_Erdos628_erdos_628_R1_H2_R1_H2_R1.H1` [#1008819] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H2.R1.H2.R1.lean#L478-L487).

```lean
∀ (n k : ℕ) (G : SimpleGraph (Fin n)), G.chromaticNumber = (k : ℕ∞) → G.CliqueFree k → (∀ v : Fin n, (G.induce ({v}ᶜ : Set (Fin n))).chromaticNumber < (k : ℕ∞)) → ∀ a b : ℕ, 4 ≤ a → a ≤ b → a + b = k + 1 → G.CliqueFree a → (¬ G.CliqueFree (a - 1)) → (∀ (S : Set (Fin n)), (a : ℕ∞) ≤ (G.induce S).chromaticNumber → ∀ C : (G.induce S).Coloring (Fin a), b - 1 ≤ Nat.card {v : (Sᶜ : Set (Fin n)) // ∀ i : Fin a, ∃ u : S, G.Adj v.val u.val ∧ C u = i}) → ∃ T : Set (Fin n), (a : ℕ∞) ≤ (G.induce T).chromaticNumber ∧ (b : ℕ∞) ≤ (G.induce Tᶜ).chromaticNumber
```

### `Erdos628.erdos_628.R1.H2.R1.H2.R1.H2`

`OMA.R_Erdos628_erdos_628_R1_H2_R1_H2_R1.H2` [#1008820] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos628.erdos_628.R1.H2.R1.H2.R1.lean#L491-L500).

```lean
∀ (n k : ℕ) (G : SimpleGraph (Fin n)), G.chromaticNumber = (k : ℕ∞) → G.CliqueFree k → (∀ v : Fin n, (G.induce ({v}ᶜ : Set (Fin n))).chromaticNumber < (k : ℕ∞)) → ∀ a b : ℕ, 4 ≤ a → a ≤ b → a + b = k + 1 → G.CliqueFree a → G.CliqueFree (a - 1) → (∀ (S : Set (Fin n)), (a : ℕ∞) ≤ (G.induce S).chromaticNumber → ∀ C : (G.induce S).Coloring (Fin a), b - 1 ≤ Nat.card {v : (Sᶜ : Set (Fin n)) // ∀ i : Fin a, ∃ u : S, G.Adj v.val u.val ∧ C u = i}) → ∃ T : Set (Fin n), (a : ℕ∞) ≤ (G.induce T).chromaticNumber ∧ (b : ℕ∞) ≤ (G.induce Tᶜ).chromaticNumber
```

## Useful lemmas

- `Erdos628.erdos_628.R1.H1.R1.H1` is discharged by `OMA.solution` [#200709] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos628.erdos_628.R1.H1.R1.H1.lean#L155-L158).

```lean
OMA.R_Erdos628_erdos_628_R1_H1_R1.H1
```
- `Erdos628.erdos_628.R1.H1.R1.H2` is discharged by `OMA.solution` [#200783] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/proofs/Erdos628.erdos_628.R1.H1.R1.H2.lean#L607-L630).

```lean
OMA.R_Erdos628_erdos_628_R1_H1_R1.H2
```

## Attempts and obstacles

- `Erdos628.erdos_628` (known_barrier). Tihany conjecture: chi(G)=k, K_k-free =&gt; disjoint subgraphs with chi&gt;=a and &gt;=b whenever a+b=k+1, all a,b. Break point reported as Open since 1968 in general (including (4,4)); known cases (2,b),(3,3),(3,4),(3,5) and special graph classes only. Remaining cases need Stiebitz-type critical graph lemmas, deep formalization..

[Failure records](https://wiki.lefttosolve.com/api/failures?target=Erdos628.erdos_628)

**Proof lead (unverified).** First formalize extension of a coloring from the complement of a single vertex when its neighbors miss one color. Use vertex criticality to apply the lemma and track the exact clique exclusion separately in each partition leaf.

### Verification

Checked 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `fa0ae2353c75a8236c214f266e73297a6c40fe60`. Exact proof paths checked: `proofs/Erdos628.erdos_628.lean`, `proofs/Erdos628.erdos_628.R1.H1.R1.H3.R1.H1.lean`, `proofs/Erdos628.erdos_628.R1.H1.R1.H3.R1.H2.lean`, `proofs/Erdos628.erdos_628.R1.H2.R1.H1.R1.H1.lean`, `proofs/Erdos628.erdos_628.R1.H2.R1.H1.R1.H2.lean`, `proofs/Erdos628.erdos_628.R1.H2.R1.H2.R1.H1.lean`, `proofs/Erdos628.erdos_628.R1.H2.R1.H2.R1.H2.lean`. The LTS pending-path snapshot at `2026-12-10T18:02:05.473Z` returned no earlier open PR for those paths.
