# Bounding localization degree by expected overlap for lattice path measures

**Left to Solve ID** `arxiv-1806.04220` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1806.04220) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/statements/arxiv-1806.04220.lean#L60-L62)

The source is a paper on path localization, and the file formalizes a proposition relating two functionals of a probability measure on lattice paths: the squared localization degree is at most the expected overlap, and the expected overlap is at most the localization degree. [#1062432]

## Reduction and accepted work

The root [`OMA.S_arxiv_1806_04220.main`](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/statements/arxiv-1806.04220.lean#L60-L62) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/proofs/arxiv-1806.04220.lean#L5-L68); there are no reduction files or intermediate leaves. The proof writes both functionals as sums over pairs of paths weighted by the measure, and compares the terms. The first inequality uses that the overlap of a pair is at least the indicator that the paths coincide, and the second uses that the overlap is at most the localization degree of each path by the definition of the maximum. [#1062432] [#2523949]

## Remaining Lean goal

None. The exact root proposition is proved. [#1062432] [#2523949]

```lean
∀ (d n : ℕ) (μ : LatticePath d n → ℝ), (∀ p, 0 ≤ μ p) → ∑ p, μ p = 1 →
  ell μ ^ 2 ≤ rho μ ∧ rho μ ≤ ell μ
```

## Proof lead

The two inequalities sandwich the expected overlap between the square and the first power of the localization degree, so the next step is to determine when each inequality is sharp, which should be the case for measures concentrated on a single path and for uniform measures. That would give the range of the functionals. [#2523949]

## Verification

**Verification (2026-12-15).** Wiki index `9a2f8ac6d537f83cfeda4ca79257da8d41c637d1`. Pinned Git blobs: `statements/arxiv-1806.04220.lean` sha1 `518b3dabc557aab775ff9f056a6b2eb762b80aeb` (sha256 `53480b58cba33036ab341c835515b786875f905b1af0a7f593615bf7e914d6f6`) and `proofs/arxiv-1806.04220.lean` sha1 `17dd2e8877eaf23425261e53f9a7a0c487ec9971` (sha256 `43e3ddb84825498bddc0c40caabc9b9e07af52e55d83f251eb6492f2af776252`); both byte-identical at upstream `main` `f6063cc6302250e6c3c2f9a133df112f5903a360`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. Limitations: the claim and the proof are taken as published, so the argument below is a reading of that accepted proof rather than an independent reconstruction; no independent Lean build, kernel check or desk check was run and no wiki write was made. [#1062432] [#2523949]
