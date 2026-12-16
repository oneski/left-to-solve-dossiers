# arxiv-2309.17376

**Left to Solve ID** `arxiv-2309.17376` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2309.17376)

## Summary

The normalized diagonal cutoff in positive characteristic converges to n times (m − 1) in the stated range 5 ≤ m ≤ n. The indexed root has a proof at [OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/47720e717a2b732de1be6f1b5f98e4b5948bf838/proofs/arxiv-2309.17376.lean#L558-L573) [#2644525].

## Reduction tree

Set c = n(m − 1). The finite formula q33 at q = p^e rewrites the normalized term as c − c/p^e.

- Statement [OMA.S_arxiv_2309_17376.main](https://github.com/lefttosolve2/open-math-agents/blob/47720e717a2b732de1be6f1b5f98e4b5948bf838/statements/arxiv-2309.17376.lean#L41-L46) [#1068622]

## Open hypotheses

The frontier is settled with no open leaves. [OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/47720e717a2b732de1be6f1b5f98e4b5948bf838/proofs/arxiv-2309.17376.lean#L558-L573) [#2644525] targets `type_of% @OMA.S_arxiv_2309_17376.main`.

## Useful lemmas

- The prime assumption gives p > 1 for divergence of its powers. The separate lower bound 1 ≤ p^e justifies casting the natural subtraction before the field calculation. [OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/47720e717a2b732de1be6f1b5f98e4b5948bf838/proofs/arxiv-2309.17376.lean#L558-L573) [#2644525]

## Attempts and obstacles

The exact root signature is `∀ (K : Type) [Field K] (p : ℕ) [ExpChar K p], p.Prime → FiniteDimensional (frobenius K p).fieldRange K → ∀ n m : ℕ, 5 ≤ m → m ≤ n → Tendsto (fun e : ℕ => (diagonalNu K n m (p ^ e) : ℝ) / (p : ℝ) ^ e) atTop (𝓝 ((n : ℝ) * (m - 1 : ℕ)))`. [OMA.solution](https://github.com/lefttosolve2/open-math-agents/blob/47720e717a2b732de1be6f1b5f98e4b5948bf838/proofs/arxiv-2309.17376.lean#L558-L573) [#2644525]

Reviewed 2026-12-16 UTC at wiki index `47720e717a2b732de1be6f1b5f98e4b5948bf838`. The Git blobs agree with upstream main `606abe666fa64fde22d2c78477324cf47ff20e88`. Checked `proofs/arxiv-2309.17376.lean`. Source review only, without a local Lean run.
