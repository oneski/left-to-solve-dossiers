# No fixed power saving for the guaranteed subset size

**Left to Solve ID** `Erdos790.erdos_790.parts.iii` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos790.erdos_790.parts.iii)

## Summary

Let l(n) be the largest size guaranteed in every n-element integer set for a subset where no member is a sum of at least two distinct others. The proposed eventual upper bound l(n) < n^(1−c) for some c > 0 is false. [#201868]

```lean
theorem erdos_790.parts.iii :
    ∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop,
      (l n : ℝ) < (n : ℝ) ^ (1 - c)
```

## Reduction tree

[`OMA.R_Erdos790_erdos_790_parts_iii_R1.main`](https://github.com/lefttosolve2/open-math-agents/blob/9f82d28d1e7a422348e2dae3b236487c5d76e852/reductions/Erdos790.erdos_790.parts.iii.R1.lean#L29-L30) [#953024] takes the 2 premises in order. For each positive c the disproof bounds (log n)² by n^c/1024 eventually and obtains the opposite inequality n^(1−c) ≤ l(n). The separate reduction would deduce the false claim from a family of power-saving examples. [#201868] [#953022] [#953023] [#953024]

`Erdos790.erdos_790.parts.iii.R1.H1` · [`OMA.R_Erdos790_erdos_790_parts_iii_R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/9f82d28d1e7a422348e2dae3b236487c5d76e852/reductions/Erdos790.erdos_790.parts.iii.R1.lean#L12-L18) [#953022] · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/9f82d28d1e7a422348e2dae3b236487c5d76e852/proofs/Erdos790.erdos_790.parts.iii.R1.H1.lean#L5) — The bridge takes c = 1/m from the hypothetical strict bound on the mth power of every admissible subset size.

## Open hypotheses

No active leaf remains. The direct result [`OMA.disproof`](https://github.com/lefttosolve2/open-math-agents/blob/9f82d28d1e7a422348e2dae3b236487c5d76e852/proofs/Erdos790.erdos_790.parts.iii.lean#L338-L359) [#201868] refutes the statement. Unsolved premises in the separate reduction are inactive.

## Useful lemmas

The imported statement is in `FormalConjectures/ErdosProblems/790.lean#L81-L83` at Formal Conjectures revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, blob `514ed9c7ff8f24d169dc00b184225c5b5cae9137`. [#201868] [#953022] [#953023] [#953024]

## Attempts and obstacles

Proposed follow-up, unverified in Lean. [#201868] [#953022] [#953023] [#953024]

To refute that example family directly, specialize the eventual lower bound at 1/m and choose n beyond both thresholds. Use a guaranteed subset and compare its mth power with n^(m−1).

**Verification (2026-12-20).** Checked brief, frontier and declarations at wiki index `9f82d28d1e7a422348e2dae3b236487c5d76e852` against GitHub main `5f5b789b358f971bfd00e647aa6c739ba26edda2`. Both trees contain `reductions/Erdos790.erdos_790.parts.iii.R1.lean` (blob `b869807a11694e8455266f698ad5b2cf7ae33dc8`), `proofs/Erdos790.erdos_790.parts.iii.R1.H1.lean` (blob `6def28a6bfc73df204b8ad9e8eb4687a598a70b1`), `proofs/Erdos790.erdos_790.parts.iii.lean` (blob `47b4f4ba062a04f7eae46054c8b4410382a04fca`). No independent Lean build. [#201868] [#953022] [#953023] [#953024]
