## Summary

**Left to Solve ID** `wp-finding-a-function-to-model-n-step-self-avoiding-walks`. The root asks for the growth constant and the power-law exponent of planar self-avoiding walks. [#1305750]

```lean
∃ μ : ℝ, 1 < μ ∧ Tendsto (fun n : ℕ => Real.log (walkCount n : ℝ) / (n : ℝ)) atTop (nhds (Real.log μ)) ∧ Tendsto (fun n : ℕ => (Real.log (walkCount n : ℝ) - (n : ℝ) * Real.log μ) / Real.log (n : ℝ)) atTop (nhds (11 / 32 : ℝ))
```

## Reduction tree

- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1` derives the root from `H1` [#1134658] and `H2` [#1134659]. [#1134668]
- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1` derives `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1` from `H1` [#1134644] and `H2` [#1134645]. [#1134646]
- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H2.R1` derives `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H2` from `H1` [#1134641] and `H2` [#1134642]. [#1134643]
- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H2.R1` derives `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H2` from `H1` [#1134655] and `H2` [#1134656]. [#1134657]
- The accepted `OMA.solution` for `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H1` in `proofs/wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H1.lean` has type `OMA.R_wp_finding_a_function_to_model_n_step_self_avoiding_walks_R1_H1_R1.H1`. [#1134644] [#881337]

## Open hypotheses

- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H2.R1.H1` [#1134641]

```lean
∃ N : ℕ, ∀ n : ℕ, N ≤ n → (n : ℝ) ^ (11 * 3 - 32) * Real.exp (sInf { x : ℝ | ∃ k : ℕ, 0 < k ∧ x = Real.log (walkCount k : ℝ) / (k : ℝ) }) ^ (32 * 3 * n) ≤ (walkCount n : ℝ) ^ (32 * 3)
```

- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H2.R1.H2` [#1134642]

```lean
∀ m : ℕ, 4 ≤ m → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → (n : ℝ) ^ (11 * m - 32) * Real.exp (sInf { x : ℝ | ∃ k : ℕ, 0 < k ∧ x = Real.log (walkCount k : ℝ) / (k : ℝ) }) ^ (32 * m * n) ≤ (walkCount n : ℝ) ^ (32 * m)
```

- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H2.R1.H1` [#1134655]

```lean
sInf { x : ℝ | ∃ k : ℕ, 0 < k ∧ x = Real.log (walkCount k : ℝ) / (k : ℝ) } ≤ Real.log 3 → ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in Filter.atTop, ((Finset.univ.filter fun w : Fin n → Fin 4 => Function.Injective (vertex w) ∧ ((vertex w (Fin.last n)).1.natAbs + (vertex w (Fin.last n)).2.natAbs) ^ 4 ≤ n ^ 3).card : ℝ) ≤ (n : ℝ) ^ ((11 / 32 : ℝ) + ε) * Real.exp ((n : ℝ) * sInf { x : ℝ | ∃ k : ℕ, 0 < k ∧ x = Real.log (walkCount k : ℝ) / (k : ℝ) })
```

- `wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H2.R1.H2` [#1134656]

```lean
sInf { x : ℝ | ∃ k : ℕ, 0 < k ∧ x = Real.log (walkCount k : ℝ) / (k : ℝ) } ≤ Real.log 3 → ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in Filter.atTop, ((Finset.univ.filter fun w : Fin n → Fin 4 => Function.Injective (vertex w) ∧ n ^ 3 < ((vertex w (Fin.last n)).1.natAbs + (vertex w (Fin.last n)).2.natAbs) ^ 4).card : ℝ) ≤ (n : ℝ) ^ ((11 / 32 : ℝ) + ε) * Real.exp ((n : ℝ) * sInf { x : ℝ | ∃ k : ℕ, 0 < k ∧ x = Real.log (walkCount k : ℝ) / (k : ℝ) })
```

## Useful lemmas

Translate the two eventual lower bounds into logarithmic inequalities without changing their exponents. For the two upper bounds, separate walks by the exact fourth-power endpoint test and seek counting estimates for both subfamilies at the exponent 11/32 plus epsilon. A connective-constant limit alone leaves the polynomial bounds open. This is a proposed proof route. [#1134641] [#1134642] [#1134655] [#1134656]

## Attempts and obstacles

- Report `6fed784922d1e29a8a9685a3` on `wp-finding-a-function-to-model-n-step-self-avoiding-walks`: The triage deferred to the reduction and pending steps without establishing a walk-count bound.
- Report `a85c08a0de0be3e69f8fd635` on `wp-finding-a-function-to-model-n-step-self-avoiding-walks`: The direct attempt distinguished the classical connective-constant limit from the conjectured exponent. The first limit does not control the second.
- Report `673e4b2dbb655773b6830592` on `wp-finding-a-function-to-model-n-step-self-avoiding-walks`: The counting audit matched injective square-lattice walks and noted that exponential-error estimates are too coarse for the proposed polynomial factor. [#1134641] [#1134642] [#1134655] [#1134656]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-finding-a-function-to-model-n-step-self-avoiding-walks.lean`, `proofs/wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H2.R1.H1.lean`, `proofs/wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H1.R1.H2.R1.H2.lean`, `proofs/wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H2.R1.H1.lean`, `proofs/wp-finding-a-function-to-model-n-step-self-avoiding-walks.R1.H2.R1.H2.lean`. No independent Lean build was run.
