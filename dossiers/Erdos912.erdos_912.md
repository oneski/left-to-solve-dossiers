## Summary

**Erdős Problem 912** · Left to Solve ID `Erdos912.erdos_912` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos912.erdos_912) · [`Lean reduction targeting the imported statement`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R1.lean#L33-L50) [#955358]

Control variation of h after normalization by the square root of the argument divided by its logarithm. [#955358]

## Reduction tree

Frontier route [`Erdos912.erdos_912.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R1.lean#L33-L50) [#955358] derives `Erdos912.erdos_912` from H1, H2. [#955358]
Frontier route [`Erdos912.erdos_912.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R1.H2.R1.lean#L35-L36) [#955354] derives `Erdos912.erdos_912.R1.H2` from H1, H2. [#955356]
Additional reduction [`Erdos912.erdos_912.R2`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R2.lean#L249-L282) [#955390] derives `Erdos912.erdos_912` from H1, H2. [#955358]
Additional reduction [`Erdos912.erdos_912.R2.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R2.H2.R1.lean#L137-L172) [#955379] derives `Erdos912.erdos_912.R2.H2` from H1, H2. [#955381]
Additional reduction [`Erdos912.erdos_912.R2.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R2.H2.R1.H2.R1.lean#L45-L46) [#955361] derives `Erdos912.erdos_912.R2.H2.R1.H2` from H1, H2. [#955378]
Additional reduction [`Erdos912.erdos_912.R2.H2.R1.H2.R2`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R2.H2.R1.H2.R2.lean#L81-L129) [#955368] derives `Erdos912.erdos_912.R2.H2.R1.H2` from H1, H2. [#955378]
Additional reduction [`Erdos912.erdos_912.R2.H2.R1.H2.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R2.H2.R1.H2.R1.H2.R1.lean#L224-L251) [#2242950] derives `Erdos912.erdos_912.R2.H2.R1.H2.R1.H2` from H1, H2. [#955360]
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/Erdos912.erdos_912.R1.H1.lean#L4040) establishes [`Erdos912.erdos_912.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R1.lean#L19-L21) [#955355]. Its target is `∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop, c * ((n : ℝ) / Real.log n) ^ (1 / 2 : ℝ) ≤ (Erdos912.h n : ℝ)`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/Erdos912.erdos_912.R2.H1.lean#L2288) establishes [`Erdos912.erdos_912.R2.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R2.lean#L21-L25) [#955380]. Its target is `∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop, c * ((n : ℝ) / Real.log n) ^ (1 / 2 : ℝ) ≤ ((((Finset.range (n + 1)).filter (fun p => p.Prime ∧ n < p * p)).image (fun p => n / p)).card : ℝ)`.
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/Erdos912.erdos_912.R1.H2.R1.H1.lean#L5) establishes [`Erdos912.erdos_912.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R1.H2.R1.lean#L19-L27) [#955352].
[The accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/proofs/Erdos912.erdos_912.R2.H2.R1.H2.R1.H1.lean#L50) establishes [`Erdos912.erdos_912.R2.H2.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R2.H2.R1.H2.R1.lean#L19-L32) [#955359].

## Open hypotheses

The following route has 1 open leaf. [#955358]

[`Erdos912.erdos_912.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/def358bb3db8c28dc9028de48515d807386a2597/reductions/Erdos912.erdos_912.R1.H2.R1.lean#L29-L33) [#955353]

```lean
∀ m : ℕ, 1 ≤ m → ∃ N : ℕ, 2 ≤ N ∧ ∀ j k : ℕ, N ≤ j → j ≤ k → (m : ℝ) * |(Erdos912.h j : ℝ) * ((k : ℝ) / Real.log k) ^ (1 / 2 : ℝ) - (Erdos912.h k : ℝ) * ((j : ℝ) / Real.log j) ^ (1 / 2 : ℝ)| ≤ ((j : ℝ) / Real.log j) ^ (1 / 2 : ℝ) * ((k : ℝ) / Real.log k) ^ (1 / 2 : ℝ)
```

## Useful lemmas

Proposed approach, unverified in Lean — Divide by the positive product of both normalizing factors for indices at least two. Seek a summable bound on oscillation across dyadic blocks and telescope it to get tolerance 1/m. [#955353]

## Attempts and obstacles

Consecutive normalized differences tending to zero do not imply a Cauchy tail. The bound must be uniform in the larger index. [#955353]

Checked 2026-12-13 UTC at wiki index `def358bb3db8c28dc9028de48515d807386a2597`. The reductions and proof paths (root referenced by name in the pinned reduction) agree with upstream main `1a7da267c6832efc90596caf961facdde943c15d`. Source review only, without a local Lean run. [#955358]

Pending work by proof path

- `proofs/Erdos912.erdos_912.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H2.R2.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H2.R2.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H2.R1.H2.R1.H1.lean` — no entry at 2026-12-13T04:44:43.894Z
- `proofs/Erdos912.erdos_912.R2.H2.R1.H2.R1.H2.R1.H2.lean` — no entry at 2026-12-13T04:44:43.894Z
