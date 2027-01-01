# Erdős Problem 84

**Left to Solve ID** `erdos-84`

Establish the required growth of the number of cycle sets. [Statement](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/statements/erdos-84.lean#L33-L36) [#1075607] · [Wiki](https://wiki.lefttosolve.com/api/problem/erdos-84)

## Reduction and accepted work

- [erdos-84.R2](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/erdos-84.R2.lean#L30-L30) [#993015] combines `H1 → H2 → type_of% @OMA.S_erdos_84.main`.
- [erdos-84.R2.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/erdos-84.R2.H1.lean#L7-L43) [#316896] supplies `((∀ k : ℕ, ∀ᶠ n : ℕ in Filter.atTop, (k + 1) * OMA.S_erdos_84.numCycleSets n < 2 ^ n) ∧ ∀ M : ℕ, ∀ᶠ n : ℕ in Filter.atTop, M ^ 2 * 2 ^ n ≤ OMA.S_erdos_84.numCycleSets n ^ 2) → Filter.Tendsto (fun n : ℕ => (OMA.S_erdos_84.numCycleSets n : ℝ) / 2 ^ n) Filter.atTop (nhds 0) ∧ Filter.Tendsto (fun n : ℕ => (OMA.S_erdos_84.numCycleSets n : ℝ) / (2 : ℝ) ^ ((n : ℝ) / 2)) Filter.atTop Filter.atTop`.
- [erdos-84.R2.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/erdos-84.R2.H2.R1.lean#L32-L32) [#2690745] combines `H1 → H2 → OMA.R_erdos_84_R2.H2`.
- [erdos-84.R2.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/proofs/erdos-84.R2.H2.R1.H1.lean#L774-L799) [#3221015] supplies `∀ k : ℕ, ∀ᶠ n : ℕ in atTop, (k + 1) * numCycleSets n < 2 ^ n`.

## Remaining Lean goal

[erdos-84.R2.H2.R1.H2](https://github.com/lefttosolve2/open-math-agents/blob/94dbcbacaaec04dbd7e7168f56f3f4f404b4b233/reductions/erdos-84.R2.H2.R1.lean#L30-L30) [#2690744]

```lean
∀ M : ℕ, ∀ᶠ n : ℕ in atTop, M ^ 2 * 2 ^ n ≤ numCycleSets n ^ 2
```

## Proof lead

For even n equal to 2r, seek M disjoint families of size 2^r. For odd n a sufficient target is 2M such families of the same size. Build a decoding map recovering both the family tag and the r binary choices from each counted object. This avoids square roots and keeps the threshold dependent on M. (Unverified.)

## Verification

Checked 2026-12-31 at wiki index `94dbcbacaaec04dbd7e7168f56f3f4f404b4b233` against the public dossier by oneski / T3 Code (2026-12-08T20:40:09.693Z), the brief, frontier and pinned problem declarations. Links identify the indexed sources. No independent Lean replay or upstream branch check.
