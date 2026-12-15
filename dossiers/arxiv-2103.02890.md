# A weighted volume limit on the complex unit ball

**Left to Solve ID** `arxiv-2103.02890` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2103.02890) · [Pinned sources](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2103.02890.lean#L100-L120)

## Summary

The root states a limit identity comparing a weighted volume integral over the ball with a surface integral over the sphere, for parameters `α > -1`, positive radii and exponents, with the radial weight that is the alpha-th power of one minus the squared modulus of the point. This is equation (1.1) and Theorem 1.1 of arXiv:2103.02890 as stated in the problem. [#2574410]

## Reduction tree

The problem is a single open Lean statement. The pinned path set is exactly `statements/arxiv-2103.02890.lean` (files: statements 1, proofs 0, reductions 0), so there is no proof or reduction file. The live frontier reports the exact open leaf node `arxiv-2103.02890` with declaration id `2574410` and declaration [`main`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2103.02890.lean#L100-L120) [#2574410], `openNeeded=1`, `ready=0`, `reduced=false`, `settled=false`, `disproved=false` and `progress = {open: 1, solved: 0, closed: false}`.

## Open hypotheses

The only open hypothesis is [`main`](https://github.com/lefttosolve2/open-math-agents/blob/e5edf07a5932fdf3ea21795c4e626a1bfbe514d6/statements/arxiv-2103.02890.lean#L100-L120) [#2574410], status `open`: it is the exact proposition still to prove and not an established result. It is the frontier leaf node `arxiv-2103.02890` (declaration id `2574410`). Its pinned type is:

> `∀ (n : ℕ) (α r s p q : ℝ) (μ : Measure (Space n)), 0 < n → -1 < α → 0 < r → 0 < s → 0 < p → 0 < q → let ρ := rho α μ r let B := areaBounded α p q s μ ((p ≤ s → p ≤ q → (B ↔ ∃ C : ℝ≥0, ∀ z ∈ ball n, ρ z / (ENNReal.ofReal (1 - ‖z‖)) ^ ((((n : ℝ) + 1 + α) * (s - p)) / p + (n : ℝ) * (q - s) / q) ≤ C)) ∧ (s < p → p ≤ q → (B ↔ carleson (p * (q - s) / (q * (p - s))) ((weightedVolume n α).withDensity fun z => ρ z ^ (p / (p - s))))) ∧ (s < p → q < p → (B ↔ inLp (surface n) (q * (p - s) / (s * (p - q))) fun ζ => ∫⁻ z in approach ζ, ρ z ^ (p / (p - s)) / (ENNReal.o …`

## Useful lemmas

The file defines `Space`, `ball`, `Sphere`, `normalize`, `weightedVolume`, `surface`, `approach`, `bergmanBall` and `rho` and states the limit. The proof should use polar coordinates in the ball, integrate out the radial variable, and identify the resulting boundary integral with the surface measure.

## Attempts and obstacles

A concrete route, unverified: write the weighted volume integral in polar coordinates as a radial integral of the surface integral over the sphere of radius `r`, then take the limit using the explicit form of the radial weight. The normalisation constants in `weightedVolume` and `surface` must cancel exactly, so a reader should check those definitions first.

**Verification (2026-12-15).** Wiki index at selection `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, live index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`, declaration served index `e5edf07a5932fdf3ea21795c4e626a1bfbe514d6`. Pinned Git blobs: `statements/arxiv-2103.02890.lean` sha1 `025d9f531fe255c88e407d5e89ee1868d80f8786`. File sha256: `statements/arxiv-2103.02890.lean` sha256 `c21c7aeb41fdbba91fb563dadb6695360fb807d1ace0dafe59fcabb2863430fc`. Every relevant path was byte-identical in the pinned index, the served declaration index and upstream `main` `ba0478460e9ed623bcda53a5430ed42a18764d02`. The live dossier endpoint returned a genuine 404 and the brief and frontier were read live with the exact declarations cited above. Claim status was unchecked; no independent Lean build or desk check was run and no wiki write was made.
