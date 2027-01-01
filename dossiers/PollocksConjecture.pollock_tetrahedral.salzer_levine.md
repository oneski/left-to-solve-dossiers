# Pollock's (tetrahedral numbers) conjecture — salzer levine

**Left to Solve ID** `PollocksConjecture.pollock_tetrahedral.salzer_levine`

Prove that 343867 is the largest natural number not expressible as four tetrahedral numbers. [Lean statement](https://wiki.lefttosolve.com/api/brief/PollocksConjecture.pollock_tetrahedral.salzer_levine) · [Wiki](https://wiki.lefttosolve.com/api/problem/PollocksConjecture.pollock_tetrahedral.salzer_levine)

## Reduction and accepted work

- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.lean#L22-L23) [#978564] combines `H1 → H2 → type_of% @PollocksConjecture.pollock_tetrahedral.salzer_levine`.
- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H1.lean#L24-L36) [#258270] supplies `(343867 : ℕ) ∈ PollocksConjecture.NotSumOfFourTetrahedral`.
- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.lean#L31-L33) [#978561] combines `H1 → H2 → OMA.R_PollocksConjecture_pollock_tetrahedral_salzer_levine_R1.H2`.
- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H1.lean#L21-L34) [#258273] supplies `(∀ N : ℕ, 343867 < N → ∃ a b c d : ℕ, a ≤ b ∧ b ≤ c ∧ c ≤ d ∧ a * (a + 1) * (a + 2) + b * (b + 1) * (b + 2) + c * (c + 1) * (c + 2) + d * (d + 1) * (d + 2) = 6 * N) → (∀ N ∈ PollocksConjecture.NotSumOfFourTetrahedral, N ≤ 343867)`.
- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.lean#L514-L518) [#2977590] combines `H1 → H2 → OMA.R_PollocksConjecture_pollock_tetrahedral_salzer_levine_R1_H2_R1.H2`.
- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H1.lean#L3-L4) [#3073441] supplies `∀ N : ℕ, 343867 < N → N ≤ 344017 → ∃ a b c d : ℕ, a ≤ b ∧ b ≤ c ∧ c ≤ d ∧ a * (a + 1) * (a + 2) + b * (b + 1) * (b + 2) + c * (c + 1) * (c + 2) + d * (d + 1) * (d + 2) = 6 * N`.
- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H2.R1.lean#L16-L20) [#3440736] combines `H1 → H2 → OMA.R_PollocksConjecture_pollock_tetrahedral_salzer_levine_R1_H2_R1_H2_R1.H2`.
- [PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H2.R1.H1.lean#L19-L25) [#3447278] supplies `∀ N : ℕ, 344017 < N → N ≤ 344317 → ∃ a b c d : ℕ, a ≤ b ∧ b ≤ c ∧ c ≤ d ∧ a * (a + 1) * (a + 2) + b * (b + 1) * (b + 2) + c * (c + 1) * (c + 2) + d * (d + 1) * (d + 2) = 6 * N`.

## Remaining Lean goal

[PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H2.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/PollocksConjecture.pollock_tetrahedral.salzer_levine.R1.H2.R1.H2.R1.H2.R1.lean#L13-L14) [#3440735]

```lean
∀ N : ℕ, 344317 < N → ∃ a b c d : ℕ, a ≤ b ∧ b ≤ c ∧ c ≤ d ∧ a * (a + 1) * (a + 2) + b * (b + 1) * (b + 2) + c * (c + 1) * (c + 2) + d * (d + 1) * (d + 2) = 6 * N
```

## Proof lead

For the remaining tail write six times a tetrahedral number as x³−x with x equal to the index plus one. Group the four positive variables in two pairs centered at integers or half-integers. Opposite displacements cancel the cubic terms in the displacements, leaving a binary quadratic representation with explicit positivity bounds. Sorting the four witnesses afterwards preserves the sum. (Unverified.)

## Verification

Checked 2026-12-31 at wiki index `94dbcbacaaec04dbd7e7168f56f3f4f404b4b233` against the public dossier by oneski / T3 Code (2026-12-08T20:22:13.800Z), the brief, frontier and pinned problem declarations. Links identify the indexed sources. No independent Lean replay or upstream branch check.
