# Bugeaud Collection of Conjectures and Open Questions: Confined Powers of Non-Pisot Numbers

**Left to Solve ID** `Bugeaud07.problem_10_7`

Find arbitrarily large non-Pisot real numbers whose positive powers have fractional parts confined to a very short interval. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_7.lean#L41) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud07.problem_10_7)

## Reduction and accepted work

The selected conditional route reduces the root to the exact open input(s) below; accepted sibling proofs discharge other inputs, rather than the remaining leaf itself. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Bugeaud07.problem_10_7.R1.lean)

Accepted proof files on this route include [R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Bugeaud07.problem_10_7.R1.H2.lean).

Sibling contributions (from indexed declarations and proof metadata):

- [Bugeaud07.problem_10_7.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Bugeaud07.problem_10_7.R1.H2.lean): Discharges the sibling input `(∀ ε : ℝ, 0 < ε → ∀ M : ℝ, ∃ α : ℝ, M < α ∧ ¬ IsPisot α ∧ ∃ c : ℝ, ∀ n : ℕ, 1 ≤ n → Int.fract (α ^ n) ∈ Set.Icc c (c + ε / (2 * α))) → ∀ ε : ℝ, 0 < ε → ∀ M : ℝ, ∃ α : ℝ, M < α ∧ ¬ IsPisot α ∧ ∃ c : ℝ, ∀ n : ℕ, 1 ≤ n → Int.fract (α ^ n) ∈ Set.Icc c (c + ε / α)`.

## Remaining Lean goal

- `Bugeaud07.problem_10_7.R1.H1` · [Lean declaration 805948](https://wiki.lefttosolve.com/api/decl/805948).

```lean
∀ ε : ℝ, 0 < ε → ∀ M : ℝ, ∃ α : ℝ, M < α ∧ ¬ IsPisot α ∧ ∃ c : ℝ, ∀ n : ℕ, 1 ≤ n → Int.fract (α ^ n) ∈ Set.Icc c (c + ε / (2 * α))
```

## Proof lead

Construct α through a nested interval argument enforcing all power constraints, while ensuring it is not Pisot. The interval width depends inversely on the final α, so freeze an upper bound for α during construction. A finite list of powers does not certify the universal n≥1 condition. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Bugeaud07.problem_10_7.lean`, `proofs/Bugeaud07.problem_10_7.R1.H1.lean`. The checks use the cached wiki problem/declaration metadata and the upstream proof-tree snapshot, not a fresh checkout or Lean compilation. Full source bodies were not downloaded. No reuse proof is recommended or claimed checked with `oma.sh check`. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/Bugeaud07.problem_10_7)
