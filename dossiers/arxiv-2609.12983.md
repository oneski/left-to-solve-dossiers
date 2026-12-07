# Rowmotion orbit invariance for alternate Tamari lattices

**Left to Solve ID** `arxiv-2609.12983`

Two alternate Tamari lattice structures on the same path should have conjugate rowmotion permutations with equal orbit sums of down-degree. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2609.12983)

## Reduction and accepted work

The wiki record contains only `statements/arxiv-2609.12983.lean`: no indexed reduction or accepted proof contributes an intermediate result. The root itself remains open.

## Remaining Lean goal

- `arxiv-2609.12983` · [exact Lean declaration](https://wiki.lefttosolve.com/api/decl/1036199).

```lean
∀ (w : List Step) (δ₁ δ₂ : ℕ → ℕ), IsIncrement w δ₁ → IsIncrement w δ₂ → ∀ (L₁ L₂ : Type) [Fintype L₁] [Fintype L₂] [Lattice L₁] [Lattice L₂] (e₁ : L₁ ≃ Dyck w) (e₂ : L₂ ≃ Dyck w), (∀ a b : L₁, a ≤ b ↔ AltLE δ₁ (e₁ a) (e₁ b)) → (∀ a b : L₂, a ≤ b ↔ AltLE δ₂ (e₂ a) (e₂ b)) → ∃ (r₁ : Equiv.Perm L₁) (r₂ : Equiv.Perm L₂) (f : L₁ ≃ L₂), IsRowmotion r₁ ∧ IsRowmotion r₂ ∧ (∀ x : L₁, f (r₁ x) = r₂ (f x)) ∧ ∀ x : L₁, (∑ y ∈ orbit r₁ x, downDegree y) = ∑ y ∈ orbit r₁ x, downDegree (f y)
```

Definition context: [`OMA.S_arxiv_2609_12983.Step`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L7-L10); [`OMA.S_arxiv_2609_12983.northCount`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L12-L12); [`OMA.S_arxiv_2609_12983.eastAfter`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L14-L16); [`OMA.S_arxiv_2609_12983.IsIncrement`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L18-L19); [`OMA.S_arxiv_2609_12983.Dyck`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L21-L23); [`OMA.S_arxiv_2609_12983.altitude`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L25-L29); [`OMA.S_arxiv_2609_12983.Rotation`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L31-L38); [`OMA.S_arxiv_2609_12983.AltLE`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L40-L42); [`OMA.S_arxiv_2609_12983.Covers`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L44-L45); [`OMA.S_arxiv_2609_12983.Label`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L47-L48); [`OMA.S_arxiv_2609_12983.IsRowmotion`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L50-L51); [`OMA.S_arxiv_2609_12983.downDegree`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L53-L54); [`OMA.S_arxiv_2609_12983.orbit`](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/arxiv-2609.12983.lean#L56-L58).

## Proof lead

Construct rowmotion through the join-irreducible labels in `IsRowmotion`, then seek a common path encoding for both increment functions. A conjugacy alone is insufficient: prove that the down-degree difference is a telescoping coboundary along each orbit, which would give the required sum identity. This is an unverified research lead; no numerical range or Lean proof was checked, and no reuse proof is asserted.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The wiki dossier endpoint reported no existing dossier and the problem endpoint reported an open root. In the complete pinned upstream `main` proof tree at `480c335ac5c68105c151e2b5664104e475baa8d5`, the exact root and leaf path `proofs/arxiv-2609.12983.lean` is absent (root and leaf coincide). Statement and definition details above use indexed declaration records; full source bodies were not independently checked. Pending submissions and desk availability were not checked.
