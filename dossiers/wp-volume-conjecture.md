# wp-volume-conjecture

**Left to Solve ID** `wp-volume-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-volume-conjecture)

## Summary

Relate the exponential growth of the colored Jones evaluations to the volume invariant. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/statements/wp-volume-conjecture.lean#L139-L151) [#1221386]

## Reduction tree

The split is on strand count of the given braid presentation. [wp-volume-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-volume-conjecture.R1.lean#L169-L187) [#1061067] derives its target conditionally from `H1 → H2`. [wp-volume-conjecture.R2](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-volume-conjecture.R2.lean#L235-L252) [#2609602] derives its target conditionally from `H1 → H2 → H3`.

## Open hypotheses

- [`wp-volume-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-volume-conjecture.R1.lean#L132-L148) [#1061065]

  `∀ (strands : ℕ) (word : Word), 0 < strands → strands ≤ 2 → (∀ crossing ∈ word, crossing.1 + 1 < strands) → (strands = 1 → word = [] ∧ ∀ n, IsReducedJones 1 [] (n + 2) 1 ∧ jonesGrowth 1 (n + 2) = 1) → ∀ tube : TubeDomain → Sphere, Topology.IsOpenEmbedding tube → coreImage tube = braidClosure strands word → ∀ z : SingularChains ℤ (TopCat.of (Exterior tube)) 3, IsFundamental (exteriorBoundary tube) z → 0 ≤ simplicialVolume (exteriorBoundary tube) z → simplicialVolume (exteriorBoundary tube) z ≤ (z.mapRange (fun a : ℤ => (a : ℝ)) (by simp)).sum (fun _ a => |a|) → (SupportedIn (exteriorBoundary tube) z → simplicialVolume (exteriorBoundary tube) z = 0) → ∃ J : ℕ → Laurent, (∀ n, IsReducedJones strands word (n + 2) (J n)) ∧ Tendsto (fun n => jonesGrowth (J n) (n + 2)) atTop (𝓝 (Real.exp (regularIdealTetrahedronVolume * simplicialVolume (exteriorBoundary tube) z / (2 * Real.pi))))`
- [`wp-volume-conjecture.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-volume-conjecture.R1.lean#L152-L167) [#1061066]

  `∀ (strands : ℕ) (word : Word), 3 ≤ strands → (∀ crossing ∈ word, crossing.1 + 1 < strands) → ∀ tube : TubeDomain → Sphere, Topology.IsOpenEmbedding tube → coreImage tube = braidClosure strands word → ∀ z : SingularChains ℤ (TopCat.of (Exterior tube)) 3, IsFundamental (exteriorBoundary tube) z → 0 ≤ simplicialVolume (exteriorBoundary tube) z → simplicialVolume (exteriorBoundary tube) z ≤ (z.mapRange (fun a : ℤ => (a : ℝ)) (by simp)).sum (fun _ a => |a|) → (SupportedIn (exteriorBoundary tube) z → simplicialVolume (exteriorBoundary tube) z = 0) → ∃ J : ℕ → Laurent, (∀ n, IsReducedJones strands word (n + 2) (J n)) ∧ Tendsto (fun n => jonesGrowth (J n) (n + 2)) atTop (𝓝 (Real.exp (regularIdealTetrahedronVolume * simplicialVolume (exteriorBoundary tube) z / (2 * Real.pi))))`

## Useful lemmas

The selected route uses `wp-volume-conjecture.R1`. Other indexed declarations include [H1 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-volume-conjecture.R2.lean#L193-L198) [#2609599], [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-volume-conjecture.R2.lean#L201-L215) [#2609600], [H3 (open)](https://github.com/lefttosolve2/open-math-agents/blob/43885c27ab565053f384acc175de5dd836a3c983/reductions/wp-volume-conjecture.R2.lean#L219-L233) [#2609601]. [#1221386] [#1061067] [#2609602]

## Attempts and obstacles

Proposed approach, unverified. In the two-strand case reduce the word to a signed power of the generator and use the knot condition to restrict its parity. For larger presentations check invariance of both normalizations under stabilization before reducing to representatives. [#1061065] [#1061066]

Reviewed 2026-12-15 UTC at wiki index `43885c27ab565053f384acc175de5dd836a3c983`. The source inventory and Git blobs agree with upstream main `2c37cbee85446ef5222c6693b037c0a76794b07c`. Checked `proofs/wp-volume-conjecture.lean`, `proofs/wp-volume-conjecture.R1.H1.lean`, `proofs/wp-volume-conjecture.R1.H2.lean`. No pending match for these paths at 2026-12-15T16:13:08.684Z. Source review only, without local Lean execution.
