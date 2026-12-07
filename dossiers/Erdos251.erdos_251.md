# Erdős Problem 251

**Left to Solve ID** `Erdos251.erdos_251`

Is $\sum_{n=1}^\infty \frac{p_n}{2^n}$ irrational? Here $p_n$ is the $n$-th prime ($p_1=2, p_2=3, \dots$). [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/251.lean#L34) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos251.erdos_251)

## Reduction and accepted work

The selected conditional route is shown below; its reduction theorems require the remaining inputs, rather than asserting them unconditionally. [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/Erdos251.erdos_251.R1.lean)

The selected route lists its open inputs below.

## Remaining Lean goal

- `Erdos251.erdos_251.R1.H1` · [Lean declaration 897958](https://wiki.lefttosolve.com/api/decl/897958).

```lean
∀ B : ℕ, 0 < B → ∃ n s z : ℕ, let P := ∑ i ∈ Finset.range n, (Nat.nth Nat.Prime i : ℝ) / 2 ^ i let E := 34 * (((n : ℝ) + 2)^2 + 2 * (n + 2) + 3) / 2 ^ n let w := (B : ℝ) * 2 ^ s let v := (B : ℝ) * z v < w * P + 1 ∧ w * (P + E) < v + 1
```
- `Erdos251.erdos_251.R1.H2` · [Lean declaration 897959](https://wiki.lefttosolve.com/api/decl/897959).

```lean
∀ B : ℕ, 0 < B → ∃ n s z : ℕ, let P := ∑ i ∈ Finset.range n, (Nat.nth Nat.Prime i : ℝ) / 2 ^ i let E := 34 * (((n : ℝ) + 2)^2 + 2 * (n + 2) + 3) / 2 ^ n let w := (B : ℝ) * 3 * 2 ^ s let v := (B : ℝ) * (3 * (z : ℝ) + 1) v < w * P + 1 ∧ w * (P + E) < v + 1
```

## Proof lead

Construct rational interval certificates for the prime-weighted series, with the displayed explicit tail error E. The dyadic scaling and integer separation must hold for every positive B, so finite numerical evidence is insufficient. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The wiki reported no existing dossier. Upstream revision `1e99b5a3aec37484f26b0f846707cc3bc7f14151` has no file at `proofs/Erdos251.erdos_251.lean`, `proofs/Erdos251.erdos_251.R1.H1.lean`, `proofs/Erdos251.erdos_251.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. Full Lean source bodies were not downloaded for this dossier; the linked pinned declarations and indexed signatures supply the goal evidence. No Lean compilation, new numerical experiment, pending-submission audit, or desk-availability check was performed. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos251.erdos_251)
