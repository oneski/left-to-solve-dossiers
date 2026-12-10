# Erdős Problem 19 — large n

**Left to Solve ID** `Erdos19.erdos_19.variants.large_n`

## Summary

The large-n variant formalizes the eventual Erdős–Faber–Lovász coloring theorem.

[Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/19.lean#L248) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos19.erdos_19.variants.large_n)

```lean
theorem erdos_19.variants.large_n :
    ∀ᶠ n in atTop, ∀ (V : Type) (C : EFLConfig V n), C.graph.chromaticNumber = n
```

## Reduction tree

The selected leaves ask for exact intersection colorings in bounded-block, intermediate-block and two large-block regimes. Each has its own eventual threshold in n.

- `Erdos19.erdos_19.variants.large_n.R1` uses `H1 → H2 → type_of% @Erdos19.erdos_19.variants.large_n`. [#989004] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.lean#L127-L137)
- `Erdos19.erdos_19.variants.large_n.R1.H1.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_variants_large_n_R1.H1`. [#988956] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H1.R1.lean#L412-L459)
- `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_variants_large_n_R1_H1_R1.H1`. [#988932] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.lean#L271-L291)
- `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_variants_large_n_R1_H1_R1_H1_R1.H2`. [#988922] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H2.R1.lean#L147-L165)
- `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_variants_large_n_R1_H1_R1.H2`. [#988935] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H2.R1.lean#L49-L56)
- `Erdos19.erdos_19.variants.large_n.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_variants_large_n_R1.H2`. [#988998] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H2.R1.lean#L353-L397)
- `Erdos19.erdos_19.variants.large_n.R1.H2.R1.H1.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_variants_large_n_R1_H2_R1.H1`. [#988984] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H1.R1.lean#L42-L46)
- `Erdos19.erdos_19.variants.large_n.R1.H2.R1.H2.R1` uses `H1 → H2 → OMA.R_Erdos19_erdos_19_variants_large_n_R1_H2_R1.H2`. [#988987] [Pinned reduction](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H2.R1.lean#L44-L48)

## Open hypotheses

- `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H2.R1.H2` is open. [#988921] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H2.R1.lean#L140-L145)

```lean
∀ R : ℕ, ∃ q : ℕ, 2 ≤ q ∧ ∀ᶠ n in atTop, ∀ L : Finset (Finset (Fin n)), (∀ A ∈ L, 2 ≤ A.card ∧ A.card ≤ R) → (∀ A ∈ L, ∀ B ∈ L, A ≠ B → (A ∩ B).card ≤ 1) → nearFull q L → meetingLarge L → ¬ commonPoint L → ∃ c : Finset (Fin n) → Fin n, ∀ A ∈ L, ∀ B ∈ L, A ≠ B → (A ∩ B).Nonempty → c A ≠ c B
```
- `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H2.R1.H1` is open. [#988933] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H2.R1.lean#L20-L27)

```lean
∀ R : ℕ, ∀ᶠ n in Filter.atTop, ∀ K L : Finset (Finset (Fin n)), (∀ A ∈ K, 2 ≤ A.card ∧ A.card * A.card ≤ n) → (∀ i j : Fin n, i ≠ j → ∃! B, B ∈ K ∧ i ∈ B ∧ j ∈ B) → L ⊆ K → (∃ A ∈ L, R < A.card) → (∃ A ∈ L, 3 ≤ A.card) → (∃ A ∈ L, A.card * A.card < n) → ∃ c : Finset (Fin n) → Fin n, ∀ X ∈ L, ∀ Y ∈ L, X ≠ Y → (X ∩ Y).Nonempty → c X ≠ c Y
```
- `Erdos19.erdos_19.variants.large_n.R1.H2.R1.H1.R1.H1` is open. [#988982] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H1.R1.lean#L20-L30)

```lean
∀ᶠ n : ℕ in Filter.atTop, ∀ K : Finset (Finset (Fin n)), (∀ A ∈ K, 2 ≤ A.card) → (∃ L ∈ K, n < L.card * L.card ∧ n ≤ 2 * L.card) → (∀ i j : Fin n, i ≠ j → ∃! A, A ∈ K ∧ i ∈ A ∧ j ∈ A) → ∀ S ⊆ K, (∃ A ∈ S, A.card * A.card < n) → (∀ A ∈ S, n ≤ ((S.erase A).filter fun B => (A ∩ B).Nonempty).card) → (∀ A ∈ S, A.card = 2 → 2 ≤ ((S.erase A).filter fun B => (A ∩ B).Nonempty ∧ B.card = 2).card) → ∃ c : Finset (Fin n) → Fin n, ∀ A ∈ S, ∀ B ∈ S, A ≠ B → (A ∩ B).Nonempty → c A ≠ c B
```
- `Erdos19.erdos_19.variants.large_n.R1.H2.R1.H2.R1.H1` is open. [#988985] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/df2f84311089e48341b6b83fdcdb3197eba3479e/reductions/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H2.R1.lean#L21-L32)

## Useful lemmas

- [Accepted proof of `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H1.lean) establishes `OMA.R_Erdos19_erdos_19_variants_large_n_R1_H1_R1_H1_R1.H1`.
- [Accepted proof of `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H2.R1.H1.lean) establishes `OMA.R_Erdos19_erdos_19_variants_large_n_R1_H1_R1_H1_R1_H2_R1.H1`.
- [Accepted proof of `Erdos19.erdos_19.variants.large_n.R1.H1.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H2.R1.H2.lean) establishes `OMA.R_Erdos19_erdos_19_variants_large_n_R1_H1_R1_H2_R1.H2`.
- [Accepted proof of `Erdos19.erdos_19.variants.large_n.R1.H2.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H1.R1.H2.lean) establishes `OMA.R_Erdos19_erdos_19_variants_large_n_R1_H2_R1_H1_R1.H2`.
- [Accepted proof of `Erdos19.erdos_19.variants.large_n.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36/proofs/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H2.R1.H2.lean) establishes `OMA.R_Erdos19_erdos_19_variants_large_n_R1_H2_R1_H2_R1.H2`.

## Attempts and obstacles

The queried root and exact selected histories contained no failure report for these branches.

[Failure history](https://wiki.lefttosolve.com/api/failures?target=Erdos19.erdos_19.variants.large_n)

### Proof lead

Kang, Kelly, Kühn, Methuku and Osthus prove that every sufficiently large linear n-vertex hypergraph has chromatic index at most n. Identify the finite block family as a linear hypergraph and build the Lean bridge to a proper coloring of intersecting blocks. For leaf-level adaptation, preserve the exact cardinality constraints in each regime. [A proof of the Erdős–Faber–Lovász conjecture](https://arxiv.org/abs/2101.04698)

### Verification

Checked on 2026-12-10 against wiki index `df2f84311089e48341b6b83fdcdb3197eba3479e` and upstream main `ddd8b8bc0d07fee29f72a2d32f641b12f38a7c36`. Exact proof paths checked on main and in the pending snapshot at 2026-12-10T17:46:21.098Z include `proofs/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H1.R1.H2.R1.H2.lean` `proofs/Erdos19.erdos_19.variants.large_n.R1.H1.R1.H2.R1.H1.lean` `proofs/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H1.R1.H1.lean` `proofs/Erdos19.erdos_19.variants.large_n.R1.H2.R1.H2.R1.H1.lean` `proofs/Erdos19.erdos_19.variants.large_n.lean`. No new Lean proof or computation was run. The exact root, frontier and accepted certificate paths were rechecked on upstream main `8640438361e71381fbbd6eb797d06ba0fa470f5c`.
