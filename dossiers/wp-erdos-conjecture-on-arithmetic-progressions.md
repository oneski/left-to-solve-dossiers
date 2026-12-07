# wp-erdos-conjecture-on-arithmetic-progressions

**Left to Solve ID** `wp-erdos-conjecture-on-arithmetic-progressions`

The problem asks whether divergence of reciprocal sums forces arbitrarily long arithmetic progressions. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/wp-erdos-conjecture-on-arithmetic-progressions.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-erdos-conjecture-on-arithmetic-progressions)

Root assertion: `∀ A : Set ℕ, 0 ∉ A → ¬ Summable (fun a : A => (a.val : ℝ)⁻¹) → ∀ k : ℕ, ∃ a d : ℕ, 0 < d ∧ ∀ i : Fin k, a + i.val * d ∈ A`.

## Reduction and accepted work

R1 separates the length-three case from all lengths at least four, always assuming divergence of the reciprocal sum and exclusion of zero. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-erdos-conjecture-on-arithmetic-progressions.R1.lean)

The selected route lists its open inputs below.

The indexed route records [OMA.R_wp_erdos_conjecture_on_arithmetic_progressions_R1.small_case](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-erdos-conjecture-on-arithmetic-progressions.R1.lean#L42-L56): An infinite set of naturals contains nonconstant progressions of every length `k ≤ 2`.

## Remaining Lean goal

- `wp-erdos-conjecture-on-arithmetic-progressions.R1.H1` · [Lean declaration 1022229](https://wiki.lefttosolve.com/api/decl/1022229). [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-erdos-conjecture-on-arithmetic-progressions.R1.lean#L25-L27). Divergence of the reciprocal sum forces a nonconstant progression of length three.

```lean
∀ A : Set ℕ, 0 ∉ A → ¬ Summable (fun a : A => (a.val : ℝ)⁻¹) → ∃ a d : ℕ, 0 < d ∧ ∀ i : Fin 3, a + i.val * d ∈ A
```

- `wp-erdos-conjecture-on-arithmetic-progressions.R1.H2` · [Lean declaration 1022230](https://wiki.lefttosolve.com/api/decl/1022230). [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-erdos-conjecture-on-arithmetic-progressions.R1.lean#L30-L32). Divergence of the reciprocal sum forces nonconstant progressions of every length `k ≥ 4`.

```lean
∀ A : Set ℕ, 0 ∉ A → ¬ Summable (fun a : A => (a.val : ℝ)⁻¹) → ∀ k : ℕ, 4 ≤ k → ∃ a d : ℕ, 0 < d ∧ ∀ i : Fin k, a + i.val * d ∈ A
```

## Proof lead

Develop the contrapositive: a set avoiding k-term progressions must have summable reciprocal counting measure. H1 concerns length three and H2 every length at least four. A density-zero conclusion or qualitative finite Szemerédi theorem is insufficient; the needed counting bound must be strong enough to sum over dyadic intervals. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/wp-erdos-conjecture-on-arithmetic-progressions.lean`, `proofs/wp-erdos-conjecture-on-arithmetic-progressions.R1.H1.lean`, `proofs/wp-erdos-conjecture-on-arithmetic-progressions.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths; they do not establish desk availability or absence of pending submissions. No Lean proof was compiled or computation certified for this dossier. [Frontier](https://wiki.lefttosolve.com/api/frontier/wp-erdos-conjecture-on-arithmetic-progressions)
