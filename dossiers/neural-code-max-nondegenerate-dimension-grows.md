# Does one more neuron always allow a code of larger non-degenerate embedding dimension?

**Left to Solve ID** `neural-code-max-nondegenerate-dimension-grows`

Produce a code on one additional neuron with strictly larger minimal nondegenerate realization dimension. [Wiki](https://wiki.lefttosolve.com/problem/neural-code-max-nondegenerate-dimension-grows) · [Lean root record](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/statements/neural-code-max-nondegenerate-dimension-grows.lean#L34-L38) [#3976463]

## Reduction and accepted work

The direct proof [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-max-nondegenerate-dimension-grows.lean#L1161-L1162) [#4017418] has indexed type `type_of% @OMA.S_neural_code_max_nondegenerate_dimension_grows.main`. A local step to inspect is [`OMA.S_neural_code_max_nondegenerate_dimension_grows.interpolateFull`](https://github.com/lefttosolve2/open-math-agents/blob/8ad46a3beab31dd65a6bb4f24442e97f2b657bf8/proofs/neural-code-max-nondegenerate-dimension-grows.lean#L322-L347) [#4017370] with signature `(hr : 2 ≤ r) (p : Fin (r + 1) → Space d) : ∃ F : Space r →ᵃ[ℝ] Space d, ∀ j, ∃ v, ‖v‖ = 1 ∧ F v = p j`.

## Remaining Lean goal

No open leaves remain in the indexed frontier. Indexed statement or extract [#3976463] 

```lean
∀ (n : ℕ) (hn : 2 ≤ n) (C : Set (Finset (Fin n))) (hC : ∅ ∈ C) (d : ℕ), IsLeast {k | RealizableIn C k} d → ∃ (D : Set (Finset (Fin (n + 1)))) (e : ℕ), ∅ ∈ D ∧ d < e ∧ IsLeast {k | RealizableIn D k} e
```

## Proof lead

Independent verification idea (unverified) — Check both the open and closed atom witnesses in the proposed construction. For the lower bound seek a slice of any low-dimensional realization recovering the original code in one fewer dimension. Verify closure commutes with slicing at each relevant set before invoking minimality.

## Verification

2026-12-28 · Wiki index `8ad46a3beab31dd65a6bb4f24442e97f2b657bf8`. Checked the brief and frontier against pinned declaration records only. No source replay or Lean compilation.
