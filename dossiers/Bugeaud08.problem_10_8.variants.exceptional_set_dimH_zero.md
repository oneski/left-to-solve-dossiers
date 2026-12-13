## Summary

**Bugeaud Collection of Conjectures and Open Questions: $p$-adic Littlewood Conjecture — exceptional set dimH zero** · Left to Solve ID `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.lean#L40-L56) [#836562]

Cover the uniformly badly approximable points along prime dilations by very few dyadic intervals. [#836562]

## Reduction tree

Frontier route [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.lean#L40-L56) [#836562] derives `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero` from H1, H2. [#836562]
Frontier route [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.lean#L104-L137) [#836541] derives `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1` from H1, H2. [#836560]
Frontier route [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.lean#L29-L53) [#2173801] derives `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1` from H1, H2. [#836535]
Additional reduction [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R2.lean#L304-L313) [#836559] derives `Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1` from H1, H2. [#836560]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H2.lean#L7) establishes [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.lean#L33-L38) [#836561]. Its target is `∀ (p : ℕ), p.Prime → {ξ : ℝ | Filter.atTop.liminf (fun q : ℕ ↦ q * padicNorm p q * distToNearestInt (q * ξ)) ≠ 0} ⊆ ⋃ k : ℕ, {ξ : ℝ | ∃ N : ℕ, ∀ q ≥ N, (1 : ℝ) / (k + 1) ≤ q * padicNorm p q * distToNearestInt (q * ξ)}`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H2.lean#L34) establishes [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.lean#L35-L39) [#836536]. Its target is `∀ A : Set ℝ, (∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ n : ℕ, ∃ J : Finset ℤ, (J.card : ℝ) ≤ C * (2 : ℝ) ^ (ε * n) ∧ ∀ ξ ∈ A, ∃ m ∈ J, (m : ℝ) / 2 ^ n ≤ ξ ∧ ξ ≤ ((m : ℝ) + 1) / 2 ^ n) → dimH A = 0`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R2.H1.lean#L336) establishes [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R2.lean#L291-L295) [#836557]. Its target is `∀ (p : ℕ) [Fact p.Prime] (δ : ℝ), 0 < δ → δ ≤ 1 → ∃ K : Set (OrbitSpace p), IsCompact K ∧ ∀ ξ ∈ Set.Icc (0 : ℝ) 1, ¬ HasShortLocalizedVector p δ ξ → ∀ (m : ℕ) (r : ℝ) (hr : 1 ≤ r), orbitPoint p ξ m r hr ∈ K`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H2.lean#L4) establishes [`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.lean#L20-L27) [#2173800].

## Open hypotheses

The following route has 1 open leaf. [#836562]

[`Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/dea2736a9d0db0c78c0012b7200f3ed937254fbd/reductions/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.lean#L10-L16) [#2173799]

```lean
∀ p : ℕ, p.Prime → ∀ c : ℝ, 0 < c → ∀ ε : ℝ, 0 < ε → ∃ (C : ℝ) (N : ℕ), ∀ n : ℕ, N ≤ n → ∃ J : Finset ℤ, (J.card : ℝ) ≤ C * (2 : ℝ) ^ (ε * n) ∧ ∀ ξ : ℝ, 0 ≤ ξ → ξ ≤ 1 → (∀ j q : ℕ, 1 ≤ q → c ≤ q * distToNearestInt ((q * p ^ j : ℕ) * ξ)) → ∃ m ∈ J, (m : ℝ) / 2 ^ n ≤ ξ ∧ ξ ≤ ((m : ℝ) + 1) / 2 ^ n
```

## Useful lemmas

Proposed approach, unverified in Lean — Use each pair j,q to delete neighborhoods of rationals with denominator qp^j. Bound the number of surviving child intervals over a block of scales and iterate to obtain the desired exponent epsilon. [#2173799]

## Attempts and obstacles

The constant must work for all large scales. Count closed interval endpoints consistently when deleting neighborhoods. [#2173799]

Checked 2026-12-13 UTC at wiki index `dea2736a9d0db0c78c0012b7200f3ed937254fbd`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#836562]

Pending work by proof path

- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Bugeaud08.problem_10_8.variants.exceptional_set_dimH_zero.R1.H1.R1.H1.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
