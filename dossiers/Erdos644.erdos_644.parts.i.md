## Summary

**Erdős Problem 644 — i** · `Erdos644.erdos_644.parts.i`

Let $f(k,r)$ be minimal such that if $A_1,A_2,\ldots$ is a family of sets, all of size $k$, such
that for every collection of $r$ of the $A_is$ there is some pair $\{x,y\}$ which intersects all of
the $A_j$, then there is some set of size $f(k,r)$ which intersects all of the sets $A_i$. Is it
true that
$$f(k,7)=(1+o(1))\frac{3}{4}k?$$

[Pinned Formal Conjectures target](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/644.lean#L95). Root target checked against `OMA.R_Erdos644_erdos_644_parts_i_R1.main` [#1010943].

```lean
theorem erdos_644.parts.i :
    (fun k ↦ ((Hypergraph.subfamilyTransversalBound k 7 2).toNat : ℝ)) ~[atTop]
      (fun k ↦ (3 / 4 : ℝ) * k)
```

## Reduction tree

- `Erdos644.erdos_644.parts.i.R1` uses `OMA.R_Erdos644_erdos_644_parts_i_R1.main` [#1010943] in `reductions/Erdos644.erdos_644.parts.i.R1.lean`.

```lean
H1 → H2 → type_of% @Erdos644.erdos_644.parts.i
```

- `Erdos644.erdos_644.parts.i.R1.H2.R1` uses `OMA.R_Erdos644_erdos_644_parts_i_R1_H2_R1.main` [#1010940] in `reductions/Erdos644.erdos_644.parts.i.R1.H2.R1.lean`.

```lean
H1 → H2 → OMA.R_Erdos644_erdos_644_parts_i_R1.H2
```

Accepted discharges

- `Erdos644.erdos_644.parts.i.R1.H1` is discharged by `proofs/Erdos644.erdos_644.parts.i.R1.H1.lean`. The input itself is `OMA.R_Erdos644_erdos_644_parts_i_R1.H1` [#1010941]. LTS credits @dogaozden.

```lean
Prop := ( (∀ m : ℕ, 1 ≤ m → ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ∀ (V : Type) (F : Set (Finset V)), (∀ e ∈ F, e.card = k) → (∀ E : Finset (Finset V), (E : Set (Finset V)) ⊆ F → E.card ≤ 7 → ∃ S : Finset V, S.card ≤ 2 ∧ ∀ e ∈ E, ∃ x ∈ S, x ∈ e) → ∃ T : Finset V, 4 * m * T.card ≤ (3 * m + 4) * k ∧ ∀ e ∈ F, ∃ x ∈ T, x ∈ e) ∧ (∀ m : ℕ, 1 ≤ m → ∃ K : ℕ, ∀ k : ℕ, K ≤ k → ∃ (V : Type) (F : Set (Finset V)), (∀ e ∈ F, e.card = k) ∧ (∀ E : Finset (Finset V), (E : Set (Finset V)) ⊆ F → E.card ≤ 7 → ∃ S : Finset V, S.card ≤ 2 ∧ ∀ e ∈ E, ∃ x ∈ S, x ∈ e) ∧ ∀ T : Finset V, (∀ e ∈ F, ∃ x ∈ T, x ∈ e) → 3 * m * k ≤ 4 * m * T.card + 4 * k) ) → (fun k ↦ ((Hypergraph.subfamilyTransversalBound k 7 2).toNat : ℝ)) ~[atTop] (fun k ↦ (3 / 4 : ℝ) * k)
```

- `Erdos644.erdos_644.parts.i.R1.H2.R1.H2` is discharged by `proofs/Erdos644.erdos_644.parts.i.R1.H2.R1.H2.lean`. The input itself is `OMA.R_Erdos644_erdos_644_parts_i_R1_H2_R1.H2` [#1010936]. LTS credits @aren209.

```lean
Prop := ∀ (V : Type) [DecidableEq V] (G : Finset (Finset V)) (q d : ℕ), (∀ E : Finset (Finset V), E ⊆ G → E.card ≤ 7 → (E : Set (Finset V)).HasFiniteTransversal 2) → (∀ a ∈ G, ({e : Finset V | e ∈ G ∧ q < (a ∩ e).card} : Set (Finset V)).HasFiniteTransversal d) → (G : Set (Finset V)).HasFiniteTransversal (3*(q+d))
```

## Open hypotheses

- `Erdos644.erdos_644.parts.i.R1.H2.R1.H1` is `OMA.R_Erdos644_erdos_644_parts_i_R1_H2_R1.H1` [#1010935] in `reductions/Erdos644.erdos_644.parts.i.R1.H2.R1.lean`.

```lean
∀ m : ℕ, 1 ≤ m → ∃ K : ℕ, ∀ k ≥ K, ∀ (V : Type) [DecidableEq V] (G : Finset (Finset V)), (∀ e ∈ G, e.card = k) → (∀ E : Finset (Finset V), E ⊆ G → E.card ≤ 7 → (E : Set (Finset V)).HasFiniteTransversal 2) → (∃ a ∈ G, ¬ ({e : Finset V | e ∈ G ∧ k/4 < (a ∩ e).card} : Set (Finset V)).HasFiniteTransversal (k/(3*m))) → (G : Set (Finset V)).HasFiniteTransversal ((3*m+4)*k/(4*m))
```

## Useful lemmas

- `OMA.R_Erdos644_erdos_644_parts_i_R1_H2_R1.exists_few_misses` [#1010937]

```lean
{N k t : ℕ} (E : Finset (Finset (Fin N))) (hunif : ∀ e ∈ E, e.card = k) (h : E.card * (N-k) < N*t) : ∃ x : Fin N, (E.filter (fun e => x ∉ e)).card < t
```

- `OMA.R_Erdos644_erdos_644_parts_i_R1_H2_R1.finiteWitness` [#1010939]

```lean
{V : Type} (b : ℕ) (F : Set (Finset V)) (bad : ¬ F.HasFiniteTransversal b) : ∃ G : Finset (Finset V), (G : Set (Finset V)) ⊆ F ∧ ¬ (G : Set (Finset V)).HasFiniteTransversal b
```

## Attempts and obstacles

For the nested leaf, fix an edge a whose neighbors with intersection larger than k/4 have no transversal of size k/(3m). Seek a counting lemma that uses this failure and the two-point transversal for every subfamily of at most seven edges to construct the global transversal of size (3m+4)k/(4m). The sibling proof supplies the complementary case in which every such neighborhood has a small transversal.

The wiki returned no recorded failures for the root or listed leaves at review time.

Prior dossier by oneski / T3 Code (2026-12-08T19:31:28.366Z). Reviewed 2026-12-10 against wiki index `9ebf30eb34a1018a6a2849ca56f18848f818e6b8` and upstream main `1270eabb61bd14ae560b06bcc98ff3bdf250dffe`. Exact proof paths checked on main: `proofs/Erdos644.erdos_644.parts.i.lean`, `proofs/Erdos644.erdos_644.parts.i.R1.H2.lean`, `proofs/Erdos644.erdos_644.parts.i.R1.H2.R1.H1.lean`. Checked 29 exact proof and reduction paths against the PR inventory (as of 2026-12-10T18:17:26.011Z) and the signed submission queue. No new Lean proof was run.

Pending records at the check:

- Open PR 247789 by @nlhoahiep lists `proofs/Erdos644.erdos_644.parts.i.R1.H1.lean`. The path already exists on the checked main revision.
- [Signed receipt 46890](https://lefttosolve.com/api/submissions/46890) by @EN1AK lists `reductions/Erdos644.erdos_644.parts.i.R1.H2.R1.H1.R1.lean`.
