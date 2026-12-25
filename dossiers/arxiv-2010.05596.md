# Gauss-curve examples in topological recursion and uncoupled BPS structures

**Left to Solve ID** `arxiv-2010.05596`

Section 2.2 of Iwaki and Kidwai, "Topological recursion and uncoupled BPS structures I" (arXiv:2010.05596), contains the Gauss curve and degenerate Gauss curve examples, quoting Iwaki–Koike–Takei. The indexed statement verifies explicit rational-function identities for these spectral curves. It assumes nonzero mass parameters `m₀, m₁, m_∞`, writes `s² = ∏(m₀ ± m₁ ± m_∞)`, and excludes four special values of `z`.
[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2010.05596) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/statements/arxiv-2010.05596.lean#L42-L59) · [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/7fb0f6d227202f1c09580199866a508570c2cd4b/proofs/arxiv-2010.05596.lean#L67-L68)

## Reduction and accepted work

There is no reduction file. The root `OMA.S_arxiv_2010_05596.main` [#3334441] is solved by `OMA.solution` [#3332632], a two-line proof term that refers to helper lemmas. The problem has six declarations.

## Remaining Lean goal

There is no open leaf. The frontier reports `openNeeded 0` and `settled true`. The identities are algebraic identities in `ℂ` under explicit nonvanishing hypotheses. Topological recursion and BPS invariants do not appear.

## Proof lead

The algebraic verification is closed. The paper's main claims, that the topological-recursion free energies match BPS invariants for these curves, are not formalized. The next formal target would be the genus-0 free energy `F₀` of the Gauss curve as an explicit function of the masses. Unverified: it should follow from the same parametrization by residue calculus, which Mathlib does not have for meromorphic differentials on curves.

## Verification

Checked 2026-12-24 against wiki index commit `7fb0f6d227202f1c09580199866a508570c2cd4b` (`/api/info` snapshots before and after the evidence fetch, built 2026-12-25T02:44:12.340Z). Evidence: `/api/brief/arxiv-2010.05596`, `/api/problem/arxiv-2010.05596` (files: `statements/arxiv-2010.05596.lean`, `proofs/arxiv-2010.05596.lean`; 6 declarations; progress open 0, solved 1, closed true), `/api/frontier/arxiv-2010.05596` (openNeeded 0, settled true, disproved false), and declaration records `/api/decl/3334441`, `/api/decl/3332632`. Declaration URLs are pinned at `7fb0f6d227202f1c09580199866a508570c2cd4b`. `GET /api/dossier/arxiv-2010.05596` returned HTTP 404. Upstream `main` was not fetched. No Lean compilation and no `oma.sh check` were run. This file is a local draft only.
