# Eden's conjecture for nonempty global attractors

**Left to Solve ID** `wp-eden-s-conjecture-nonempty`

Must maximal local dimension on a nonempty attractor occur at a stationary or unstable periodic point? [#3796802]

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/statements/wp-eden-s-conjecture-nonempty.lean) · [Wiki](https://wiki.lefttosolve.com/problem/wp-eden-s-conjecture-nonempty)

## Reduction and accepted work

[OMA.disproof](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/wp-eden-s-conjecture-nonempty.lean#L730-L740) [#3796802] is indexed as proved. Its target is the negation of the following proposition.

```lean
∀ (n : ℕ) (F : EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin n)) (φ : ℝ → EuclideanSpace ℝ (Fin n) → EuclideanSpace ℝ (Fin n)) (K : Set (EuclideanSpace ℝ (Fin n))), IsSemiflow F φ → IsGlobalAttractor φ K → ∃ p ∈ K, (IsStationary φ p ∨ OnUnstablePeriodicOrbit φ p) ∧ ∀ x ∈ K, localDim φ x ≤ localDim φ p
```


A local auxiliary result available in the proof file is [Eden.G_le](https://github.com/lefttosolve2/open-math-agents/blob/8f28ef159670fc0b6fca72fc12a84ca132752313/proofs/wp-eden-s-conjecture-nonempty.lean#L351-L361) [#3796782].

```lean
{t : ℝ} (ht : 0 < t) (s : ℝ) : G t s ≤ 1 + exp t / √(exp t ^ 2 - 1)
```

## Remaining Lean goal

No required leaf appears in the frontier for `wp-eden-s-conjecture-nonempty`. The index records a direct resolution [#3796802].

## Proof lead

Suggested proof audit (unverified). In the counterexample, classify the stationary and periodic candidates first. Compare each candidate with a point of strictly larger local dimension while retaining the global attraction condition. [#3796802]

## Verification

2026-12-26. Wiki index `8f28ef159670fc0b6fca72fc12a84ca132752313`. Checked the brief and required frontier against the pinned declaration records above. No independent Lean run or upstream main comparison.
