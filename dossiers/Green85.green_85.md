# Green's Open Problem 85 — green 85

**Left to Solve ID** `Green85.green_85`

Suppose that $A$ is an open subset of $[0, 1]^2$ with measure $\alpha$. Are there four points in
$A$ determining an axis-parallel rectangle with area $\gt c \alpha^2$?

[Wiki problem](https://wiki.lefttosolve.com/api/problem/Green85.green_85) · [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/85.lean#L45).

## Reduction and accepted work

- [Green85.green_85.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green85.green_85.R1.lean). Its checked implication is `H1 → H2 → type_of% @Green85.green_85`; it composes hypotheses and is not a proof of the open input.
- [Green85.green_85.R1.H1.R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green85.green_85.R1.H1.R1.lean) — Row-sum form of the finite-grid rectangle step. Its checked implication is `H1 → H2 → OMA.R_Green85_green_85_R1.H1`; it composes hypotheses and is not a proof of the open input.
- Accepted sibling [Green85.green_85.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green85.green_85.R1.H2.lean): Prop := ∀ A : Set (ℝ × ℝ), IsOpen A → A ⊆ Icc (0 : ℝ) 1 ×ˢ Icc (0 : ℝ) 1 → ∀ r : ℝ, 0 ≤ r → r < (volume A).toReal → ∃ N : ℕ, 0 < N ∧ ∃ S : Finset (ℕ × ℕ), S ⊆ Finset.range N ×ˢ Finset.range N ∧ (∀ ij ∈ S, Icc ((ij.1 : ℝ) / N) (((ij.1 : ℝ) + 1) / N) ×ˢ Icc ((ij.2 : ℝ) / N) (((ij.2 : ℝ) + 1) / N) ⊆ A) ∧ r ≤ (S.card : ℝ) / (N : ℝ) ^ 2
- Accepted sibling [Green85.green_85.R1.H1.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Green85.green_85.R1.H1.R1.H2.lean): Upstream-proved bridge (`grid_card_eq_rows`, D6Grid, R1.lean:257): the finset
cardinality equals the sum of the row-filter cardinalities.

## Remaining Lean goal

[Exact Lean declaration](https://wiki.lefttosolve.com/api/decl/929717)

**`Green85.green_85.R1.H1.R1.H1`** — [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Green85.green_85.R1.H1.R1.lean#L26-L38) (`OMA.R_Green85_green_85_R1_H1_R1.H1`).

Open core: the finite-grid rectangle step with an explicit row-sum.

```lean
∃ K : ℕ, 0 < K ∧ ∀ N : ℕ, 0 < N → ∀ S : Finset (ℕ × ℕ), S.Nonempty → S ⊆ Finset.range N ×ˢ Finset.range N → (∃ i ∈ Finset.range N, ∃ j ∈ Finset.range N, ¬ ((Finset.range N).filter fun x => (i, x) ∈ S) ⊆ ((Finset.range N).filter fun x => (j, x) ∈ S) ∧ ¬ ((Finset.range N).filter fun x => (j, x) ∈ S) ⊆ ((Finset.range N).filter fun x => (i, x) ∈ S) ∧ ¬ Disjoint ((Finset.range N).filter fun x => (i, x) ∈ S) ((Finset.range N).filter fun x => (j, x) ∈ S)) → (∃ i ∈ Finset.range N, ∃ a b x : ℕ, (i, a) ∈ S ∧ (i, b) ∈ S ∧ a ≤ x ∧ x ≤ b ∧ (i, x) ∉ S) → ∃ i₁ i₂ j₁ j₂ : ℕ, i₁ ≤ i₂ ∧ j₁ ≤ j₂ ∧ (i₁, j₁) ∈ S ∧ (i₂, j₁) ∈ S ∧ (i₂, j₂) ∈ S ∧ (i₁, j₂) ∈ S ∧ (∑ i ∈ Finset.range N, ((Finset.range N).filter fun j => (i, j) ∈ S).card) ^ 2 ≤ K * N ^ 2 * (i₂ - i₁ + 1) * (j₂ - j₁ + 1)
```

The supplied frontier reports no ready reuse proof for this leaf. No adapted `OMA.solution` was proposed or downloaded, and `oma.sh check` was not run.

## Proof lead

Prove the large occupied rectangle lemma under the two explicit nondegeneracy assumptions on row supports. Use dyadic row/column intervals and double-count pairs of occupied corners; the required area is scaled by total mass squared/N^2 and K must be independent of N and S. This is a proposed route, not a verified proof or a checked published-result match.

## Verification

Checked 2026-12-07. Wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z); formal-conjectures source revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. The wiki dossier endpoint returned no dossier; no local dossier existed when this file was created. Used the shared throttled `get.py` for dossier and problem records.

Upstream main snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: checked exact paths `proofs/Green85.green_85.lean`, `proofs/Green85.green_85.R1.H1.R1.H1.lean` against the supplied proofs-tree listing; none was present. This is a path-presence check, not a source compilation or a pending-submission audit. Problem record returned 38 of 38 declarations; pinned declaration records above are the evidence used where full Lean sources were not downloaded. Desk availability and pending submissions were not checked.
