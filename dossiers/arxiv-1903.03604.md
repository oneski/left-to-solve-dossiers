# A Fokker–Planck-type differential identity from Weng's non-abelian zeta paper

**Left to Solve ID** `arxiv-1903.03604`

Lin Weng, arXiv:1903.03604, Section 5.1, states an elementary lemma before the averaged Fokker–Planck theorem. Its first identity says that for any `C²` function `Φ` on `ℝⁿ`, `Σ_{a,b} ∂_a(Y_a ∂_b(Y_b Φ)) = n² Φ + (2n+1) Σ_a Y_a ∂_a Φ + Σ_{a,b} Y_a Y_b ∂_a ∂_b Φ`. The paper states it for a specific kernel. The indexed statement proves it for every `C²` function. It is **proved**.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-1903.03604) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/arxiv-1903.03604.lean#L33-L38) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/arxiv-1903.03604.lean#L19-L66)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_1903_03604.main` [#3183619] is solved by `OMA.solution` [#3183243]. The proof uses the auxiliary lemmas `OMA.aux_1903_03604_pd_mul` [#3183241] (product rule for `pd`) and `OMA.aux_1903_03604_pd_coord` [#3183242] (derivative of a coordinate), with differentiability of `pd b Φ` from `ContDiff ℝ 2`.

## Remaining Lean goal

There is no open leaf. `pd a g Y` [#3183618] is `fderiv ℝ g Y (Pi.single a 1)`, and the mixed derivative is `pd a (pd b Φ)`. The statement quantifies over all `n`, all `Φ` with `ContDiff ℝ 2 Φ` and all `Y : Fin n → ℝ`.

## Proof lead

The first identity is closed. The module doc says the other identities of the same lemma were left out. The natural next statement is the companion identity in the same lemma, using the same `pd` definition and helper lemmas. The draft did not re-read the paper to transcribe that identity, so it should be copied exactly from Section 5.1 before stating it. The averaged Fokker–Planck theorem itself needs Weng's specific theta-type kernel and its Fourier transform, which would be a larger project.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T03:21:15.254Z). Evidence: `/api/brief/arxiv-1903.03604`, `/api/problem/arxiv-1903.03604` (files: `statements/arxiv-1903.03604.lean`, `proofs/arxiv-1903.03604.lean`; 5 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-1903.03604` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3183619`, `/api/decl/3183243`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/arxiv-1903.03604` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
