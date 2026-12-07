# arxiv-2407.05827

**Left to Solve ID** `arxiv-2407.05827`

arxiv-2407.05827. The remaining obligations are the exact conditional leaves below, rather than a proof of the title alone. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/arxiv-2407.05827.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2407.05827)

## Reduction and accepted work

The selected route reduces the root to the listed inputs; these are conditional implications, not proofs of the open leaves. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2407.05827.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `arxiv-2407.05827.R1.H1` · [Lean declaration 956531](https://wiki.lefttosolve.com/api/decl/956531).

```lean
∀ (n b : ℕ) (D : Fin n → Fin n → Prop) (U : Finset (Fin n)), (∀ x ∈ U, ∀ y ∈ U, ¬ (D x y ∧ D y x)) → ((b = 2 ∧ geometricDegree D ≤ 2) ∨ (b = 3 ∧ geometricDegree D ≤ 4 ∧ U.card ≤ 12) ∨ (4 ≤ b ∧ U.card + 1 < 5*b)) → (∃ (c : Fin n → Fin b) (r : Fin n → ℤ), ∀ i ∈ U, ∀ j ∈ U, D i j → c i = c j → r i < r j)
```
- `arxiv-2407.05827.R1.H2` · [Lean declaration 956532](https://wiki.lefttosolve.com/api/decl/956532).

```lean
∀ (n b : ℕ) (D : Fin n → Fin n → Prop) (U : Finset (Fin n)), 3 ≤ b → (∀ v, ¬ D v v) → (∀ x ∈ U, ∀ y ∈ U, x ≠ y → D x y ∨ D y x) → (∃ part : Fin n → Bool, ∀ x ∈ U, ∀ y ∈ U, D x y → D y x → part x ≠ part y) → (∃ x ∈ U, ∃ y ∈ U, D x y ∧ D y x) → (∀ v ∈ U, (b : ℝ) * (((U.filter (D v)).card : ℝ) + ((U.filter fun w => D w v).card : ℝ)) ≤ (b : ℝ)^2 + (2*(b : ℝ)-3)^2) → (∃ (c : Fin n → Fin b) (r : Fin n → ℤ), ∀ i ∈ U, ∀ j ∈ U, D i j → c i = c j → r i < r j)
```
- `arxiv-2407.05827.R1.H3` · [Lean declaration 956533](https://wiki.lefttosolve.com/api/decl/956533).

```lean
∀ (n : ℕ) (D : Fin n → Fin n → Prop), (∀ v, ¬ D v v) → (((∃ v w, D v w ∧ D w v) ∧ ¬ ((∀ x y, x ≠ y → D x y ∨ D y x) ∧ (∃ part : Fin n → Bool, ∀ x y, D x y → D y x → part x ≠ part y))) ∨ ∃ U : Finset (Fin n), U.Nonempty ∧ ∀ v ∈ U, 4 ≤ (U.filter fun w => w ≠ v ∧ ¬ D v w ∧ ¬ D w v).card) → ∃ k : ℕ, (k : ℤ) ≤ Int.ceil ((geometricDegree D + 1 + (bicliqueNumber D : ℝ)) / 2) ∧ ∃ c : Fin n → Fin k, IsDicoloring D c
```

## Proof lead

Construct acyclic color classes with integer topological ranks. Handle the small b cases by finite structural lemmas, then prove the dense bidirected exception has a compatible bipartition; the final leaf needs a decomposition that achieves the stated ceiling bound on colors. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/arxiv-2407.05827.lean`, `proofs/arxiv-2407.05827.R1.H1.lean`, `proofs/arxiv-2407.05827.R1.H2.lean`, `proofs/arxiv-2407.05827.R1.H3.lean`. The checks cover the indexed declarations and exact proof paths using the supplied upstream tree snapshot. No Lean computation or oma.sh check was run; proposed computations have no tested range. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/arxiv-2407.05827)
