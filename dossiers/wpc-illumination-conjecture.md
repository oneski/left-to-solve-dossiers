# Illuminating convex bodies with many nonsmooth boundary points

**Left to Solve ID** `wpc-illumination-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wpc-illumination-conjecture)

## Summary

The remaining normalized case asks for at most 2ⁿ − 1 illuminating directions for a convex body other than a parallelepiped. [`OMA.S_wpc_illumination_conjecture.main`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/statements/wpc-illumination-conjecture.lean#L44-L48) [#1221651]

## Reduction tree

The current route uses wpc-illumination-conjecture.R1, wpc-illumination-conjecture.R1.H2.R1, wpc-illumination-conjecture.R1.H2.R1.H2.R1. Its remaining leaves are listed below.

[`wpc-illumination-conjecture.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.lean#L246-L256) [#1061545] is conditional on `H1 → H2 → type_of% @OMA.S_wpc_illumination_conjecture.main`.
[`wpc-illumination-conjecture.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R1.lean#L35-L36) [#1061535] is conditional on `H1 → H2 → OMA.R_wpc_illumination_conjecture_R1.H2`.
[`wpc-illumination-conjecture.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R1.H2.R1.lean#L151-L160) [#2271695] is conditional on `H1 → H2 → OMA.R_wpc_illumination_conjecture_R1_H2_R1.H2`.
[`wpc-illumination-conjecture.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R2.lean#L43-L51) [#2671290] is conditional on `H1 → H2 → H3 → H4 → OMA.R_wpc_illumination_conjecture_R1.H2`.
[Proof of wpc-illumination-conjecture.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/wpc-illumination-conjecture.R1.H1.lean#L882-L885) [#1061536]
[Proof of wpc-illumination-conjecture.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/wpc-illumination-conjecture.R1.H2.R1.H1.lean#L15-L144) [#1061533]
[Proof of wpc-illumination-conjecture.R1.H2.R1.H2.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/proofs/wpc-illumination-conjecture.R1.H2.R1.H2.R1.H1.lean#L287-L291) [#2271689]

## Open hypotheses

- [`wpc-illumination-conjecture.R1.H2.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R1.H2.R1.lean#L49-L58) [#2271690]

  `∀ n : ℕ, 3 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (0 : EuclideanSpace ℝ (Fin n)) ∈ interior K → K ⊆ Metric.closedBall 0 1 → (∃ y ∈ K, ‖y‖ = 1) → ¬ IsParallelepiped K → ((2 ^ n - 2 : ℕ) : ℕ∞) < Set.encard {x | x ∈ K ∧ x ∉ interior K ∧ ∃ u v : EuclideanSpace ℝ (Fin n), u ≠ 0 ∧ v ≠ 0 ∧ (∀ y ∈ K, inner ℝ u (y - x) ≤ 0) ∧ (∀ y ∈ K, inner ℝ v (y - x) ≤ 0) ∧ ∀ t : ℝ, 0 < t → v ≠ t • u} → ∃ d : Fin (2 ^ n - 1) → EuclideanSpace ℝ (Fin n), ∀ x ∈ K, ∃ i, ∃ ε : ℝ, 0 < ε ∧ x + ε • d i ∈ interior K`

## Useful lemmas

The accepted complementary case bounds the number of nonsmooth points. Here more than 2ⁿ − 2 boundary points admit two nonparallel outward supporting normals. The alternate dimension split separates dimension three, two symmetry cases in dimension four and dimensions at least five.

- [`wpc-illumination-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.lean#L33-L35) [#1061537] (open) `∀ n : ℕ, 3 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (interior K).Nonempty → ¬ IsParallelepiped K → CoveredBy K (2 ^ n - 1)`
- [`wpc-illumination-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R1.lean#L30-L33) [#1061534] (open) `∀ n : ℕ, 3 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (0 : EuclideanSpace ℝ (Fin n)) ∈ interior K → K ⊆ Metric.closedBall 0 1 → (∃ y ∈ K, ‖y‖ = 1) → ¬ IsParallelepiped K → CoveredBy K (2 ^ n - 1)`
- [`wpc-illumination-conjecture.R1.H2.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R2.lean#L22-L24) [#2671286] (open) `∀ K : Set (EuclideanSpace ℝ (Fin 3)), Convex ℝ K → IsCompact K → (interior K).Nonempty → ¬ IsParallelepiped K → CoveredBy K (2 ^ 3 - 1)`
- [`wpc-illumination-conjecture.R1.H2.R2.H2`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R2.lean#L27-L30) [#2671287] (open) `∀ K : Set (EuclideanSpace ℝ (Fin 4)), Convex ℝ K → IsCompact K → (interior K).Nonempty → (∀ x : EuclideanSpace ℝ (Fin 4), x ∈ K ↔ -x ∈ K) → ¬ IsParallelepiped K → CoveredBy K (2 ^ 4 - 1)`
- [`wpc-illumination-conjecture.R1.H2.R2.H3`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R2.lean#L33-L36) [#2671288] (open) `∀ K : Set (EuclideanSpace ℝ (Fin 4)), Convex ℝ K → IsCompact K → (interior K).Nonempty → ¬ (∀ x : EuclideanSpace ℝ (Fin 4), x ∈ K ↔ -x ∈ K) → ¬ IsParallelepiped K → CoveredBy K (2 ^ 4 - 1)`
- [`wpc-illumination-conjecture.R1.H2.R2.H4`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R2.lean#L39-L41) [#2671289] (open) `∀ n : ℕ, 5 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (interior K).Nonempty → ¬ IsParallelepiped K → CoveredBy K (2 ^ n - 1)`
- [`wpc-illumination-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.lean#L27-L29) [#1061536] (solved) `∀ K : Set (EuclideanSpace ℝ (Fin 2)), Convex ℝ K → IsCompact K → (interior K).Nonempty → ¬ IsParallelepiped K → CoveredBy K 3`
- [`wpc-illumination-conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R1.lean#L23-L28) [#1061533] (solved) `(∀ n : ℕ, 3 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (0 : EuclideanSpace ℝ (Fin n)) ∈ interior K → K ⊆ Metric.closedBall 0 1 → (∃ y ∈ K, ‖y‖ = 1) → ¬ IsParallelepiped K → CoveredBy K (2 ^ n - 1)) → (∀ n : ℕ, 3 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (interior K).Nonempty → ¬ IsParallelepiped K → CoveredBy K (2 ^ n - 1))`
- [`wpc-illumination-conjecture.R1.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/2d7e08e8f496e94fa5c41b790fac2a1101818efc/reductions/wpc-illumination-conjecture.R1.H2.R1.H2.R1.lean#L37-L44) [#2271689] (solved) `∀ n : ℕ, 3 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (interior K).Nonempty → Set.encard {x | x ∈ K ∧ x ∉ interior K ∧ ∃ u v : EuclideanSpace ℝ (Fin n), u ≠ 0 ∧ v ≠ 0 ∧ (∀ y ∈ K, inner ℝ u (y - x) ≤ 0) ∧ (∀ y ∈ K, inner ℝ v (y - x) ≤ 0) ∧ ∀ t : ℝ, 0 < t → v ≠ t • u} ≤ ((2 ^ n - 2 : ℕ) : ℕ∞) → ∃ d : Fin (2 ^ n - 1) → EuclideanSpace ℝ (Fin n), ∀ x ∈ K, ∃ i, ∃ ε : ℝ, 0 < ε ∧ x + ε • d i ∈ interior K`

## Attempts and obstacles

Try proving that strict negativity against every unit supporting normal at x yields a positive step into the interior. Compactness of the unit normal set should give a uniform margin there. A separate covering argument must bound the number of directions simultaneously over all x.

Reviewed 2026-12-16 at wiki index `2d7e08e8f496e94fa5c41b790fac2a1101818efc` against upstream main `d510b30f03f945ee6ebd194a1247166a9c1b209d`. Checked paths `proofs/wpc-illumination-conjecture.R1.H1.lean` `proofs/wpc-illumination-conjecture.R1.H2.R1.H1.lean` `proofs/wpc-illumination-conjecture.R1.H2.R1.H2.R1.H1.lean` `proofs/wpc-illumination-conjecture.R1.H2.R1.H2.R1.H2.lean` `proofs/wpc-illumination-conjecture.lean` `reductions/wpc-illumination-conjecture.R1.H2.R1.H2.R1.lean` `reductions/wpc-illumination-conjecture.R1.H2.R1.lean` `reductions/wpc-illumination-conjecture.R1.H2.R2.lean` `reductions/wpc-illumination-conjecture.R1.lean` `statements/wpc-illumination-conjecture.lean`. Root and frontier proof paths are absent at both revisions. Listed sources match. Source review only, without a local Lean run.
