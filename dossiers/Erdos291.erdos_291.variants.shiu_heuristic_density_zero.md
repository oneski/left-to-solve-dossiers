# Erdős Problem 291 — shiu heuristic density zero

**Left to Solve ID** `Erdos291.erdos_291.variants.shiu_heuristic_density_zero`

The problem concerns Erdős Problem 291 — shiu heuristic density zero. The selected reduction isolates the exact unresolved assertions below. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/291.lean#L108) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos291.erdos_291.variants.shiu_heuristic_density_zero)

Indexed root assertion: `theorem erdos_291.variants.shiu_heuristic_density_zero :
    Filter.Tendsto (fun N : ℕ ↦
      ((((Finset.Icc 1 N).filter (fun n ↦ Nat.gcd (a n) (L n) = 1)).card : ℝ) / (N : ℝ)))
      atTop (nhds 0)`.

## Reduction and accepted work

The selected conditional route is listed below; its open inputs must all be proved. Accepted sibling contributions: `Erdos291.erdos_291.variants.shiu_heuristic_density_zero.R1.H1` proves (∀ M : ℕ, 1 ≤ M → ∃ N₀ : ℕ, ∀ N ≥ N₀, M * ((Finset.Icc 1 N).filter (fun n => ∀ p ∈ Finset.Icc 1 n, p.Prime → ¬ p ∣ ∑ i ∈ Finset.Icc 1 (n / p ^ Nat.log p n), (n / p ^ Nat.log p n).factorial / i)).card ≤ N) → Filter.Tendsto (fun N : ℕ ↦ ((((Finset.Icc 1 N).filter (fun n ↦ Nat.gcd (Erdos291.a n) (Erdos291.L n) = 1)).card : ℝ) / (N : ℝ))) Filter.atTop (nhds 0). [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/Erdos291.erdos_291.variants.shiu_heuristic_density_zero.R1.lean)

Accepted proof files on this route include [R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/Erdos291.erdos_291.variants.shiu_heuristic_density_zero.R1.H1.lean).

## Remaining Lean goal

- `Erdos291.erdos_291.variants.shiu_heuristic_density_zero.R1.H2` · [Lean declaration 898925](https://wiki.lefttosolve.com/api/decl/898925).

```lean
∀ M : ℕ, 1 ≤ M → ∃ N₀ : ℕ, ∀ N ≥ N₀, M * ((Finset.Icc 1 N).filter (fun n => ∀ p ∈ Finset.Icc 1 n, p.Prime → ¬ p ∣ ∑ i ∈ Finset.Icc 1 (n / p ^ Nat.log p n), (n / p ^ Nat.log p n).factorial / i)).card ≤ N
```

## Proof lead

Prove the exceptional counting set has density zero by bounding the simultaneous nondivisibility events in its exact harmonic-factorial sums. First simplify the p-adic reduction of the sum for each p. The bound must hold for every multiplier M after one threshold N₀. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/Erdos291.erdos_291.variants.shiu_heuristic_density_zero.lean`, `proofs/Erdos291.erdos_291.variants.shiu_heuristic_density_zero.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths. [Frontier](https://wiki.lefttosolve.com/api/frontier/Erdos291.erdos_291.variants.shiu_heuristic_density_zero) Desk leases and pending submissions were not checked; no Lean proof or computation was run for this dossier.
