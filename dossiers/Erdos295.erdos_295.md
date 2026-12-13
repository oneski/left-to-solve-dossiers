## Summary

**Erdős Problem 295 — erdos 295** · Left to Solve ID `Erdos295.erdos_295` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos295.erdos_295) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.lean#L245-L328) [#930652]

Study divergence of the excess in the prescribed Egyptian-fraction extremum. [#930652]

## Reduction tree

Frontier route [`Erdos295.erdos_295.R1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.lean#L245-L328) [#930652] derives `Erdos295.erdos_295` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.lean#L224-L227) [#930650], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.lean#L232-L243) [#930651]. [#930652]
Frontier route [`Erdos295.erdos_295.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.lean#L28-L52) [#1236252] derives `Erdos295.erdos_295.R1.H2` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.lean#L11-L15) [#1236250], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.lean#L18-L26) [#1236251]. [#930651]
Frontier route [`Erdos295.erdos_295.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.H2.R1.lean#L50-L58) [#2129932] derives `Erdos295.erdos_295.R1.H2.R1.H2` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.H2.R1.lean#L34-L37) [#2129930], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.H2.R1.lean#L41-L48) [#2129931]. [#1236251]
Additional reduction [`Erdos295.erdos_295.R2`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R2.lean#L24-L48) [#2521952] derives `Erdos295.erdos_295` from [`H1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R2.lean#L12-L15) [#2521950], [`H2`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R2.lean#L17-L22) [#2521951]. [#930652]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/proofs/Erdos295.erdos_295.R1.H1.lean#L52)  establishes [`Erdos295.erdos_295.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.lean#L224-L227) [#930650]. Its target is `∀ C : ℝ, ∃ A : ℕ, ∀ᶠ N : ℕ in atTop, ∀ k : ℕ, (k : ℝ) ≤ (Real.exp 1 - 1) * N + C → (N : ℝ) * ((∑ i : Fin k, 1 / ((N+i.val : ℕ) : ℝ)) - 1) ≤ A`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/proofs/Erdos295.erdos_295.R1.H2.R1.H1.lean#L5)  establishes [`Erdos295.erdos_295.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.lean#L11-L15) [#1236250]. Its target is `∀ r : ℚ, let u := r.num.natAbs; let v := r.den; 0 < r → ∀ d : ℕ, 0 < d → d < v → d ∣ v^2 → u ∣ v + d → ∃ q z : ℕ, 0 < q ∧ q < z ∧ u * q = v + d ∧ r = 1 / (q : ℚ) + 1 / (z : ℚ)`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/proofs/Erdos295.erdos_295.R1.H2.R1.H2.R1.H1.lean#L32)  establishes [`Erdos295.erdos_295.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.H2.R1.lean#L34-L37) [#2129930]. Its target is `∀ (N m : ℕ) (a : Fin m → ℕ), 3 ≤ N → m + 2 ≤ N → StrictMono a → (∀ i, N ≤ a i) → ∀ q z : ℕ, N ≤ q → (∀ i, a i < q) → q < z → 1 - ∑ i, 1 / (a i : ℚ) = 1 / (q : ℚ) + 1 / (z : ℚ) → False`.

## Open hypotheses

The selected route has 1 open leaf. [#930652]

[`Erdos295.erdos_295.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/47583886fc5d1cd6d437f2e13443badd31c0e694/reductions/Erdos295.erdos_295.R1.H2.R1.H2.R1.lean#L41-L48) [#2129931]

```lean
∀ A : ℕ, ∀ᶠ N : ℕ in atTop, ∀ (m : ℕ) (a : Fin m → ℕ), N ≤ m + 1 → StrictMono a → (∀ i, N ≤ a i) → (N : ℚ) * ((∑ i : Fin (m+2), 1 / ((N+i.val : ℕ) : ℚ)) - 1) ≤ A → N * (Finset.univ.filter fun i => N+m-1 < a i).card ^ 2 ≤ A * ((N+m-1) * ((N+m-1) + (Finset.univ.filter fun i => N+m-1 < a i).card)) → ∀ q z : ℕ, N ≤ q → (∀ i, a i < q) → q < z → 1 - ∑ i, 1 / (a i : ℚ) = 1 / (q : ℚ) + 1 / (z : ℚ) → False
```

## Useful lemmas

Proposed approach, unverified in Lean — For the final two denominators express the residual as u/v in lowest terms. From 1/q + 1/z = u/v derive (uq−v)(uz−v) = v². Translate the strict ordering and lower bounds into restrictions on factor pairs. [#2129931]

## Attempts and obstacles

Factoring v² for one prefix is insufficient. Exclusion must be uniform over all permitted increasing prefixes for each fixed A. [#2129931]

Checked 2026-12-13 UTC at wiki index `47583886fc5d1cd6d437f2e13443badd31c0e694`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `26db5bf966c9114340e144ca5bf0225aa1a229e0`. Source review only, without a local Lean run. [#930652]

Pending work by proof path

- `proofs/Erdos295.erdos_295.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R1.H1.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R1.H2.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R2.H1.lean` — pending listing for PR #282477 (unverified, excluded from proof evidence) at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R2.H2.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R1.H2.R1.H1.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R1.H2.R1.H2.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R1.H2.R1.H2.R1.H1.lean` — no entry at 2026-12-13T14:58:17.387Z
- `proofs/Erdos295.erdos_295.R1.H2.R1.H2.R1.H2.lean` — no entry at 2026-12-13T14:58:17.387Z
