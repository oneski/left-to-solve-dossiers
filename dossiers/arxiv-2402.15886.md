# arxiv-2402.15886

**Left to Solve ID** `arxiv-2402.15886`

## Summary

Show that the specified Borwein polynomial sum has nonnegative coefficients under explicit parameter inequalities.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2402.15886) · [Root Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/statements/arxiv-2402.15886.lean#L31-L39)

## Reduction tree

- `OMA.R_arxiv_2402_15886_R1.main` [#1055952] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/arxiv-2402.15886.R1.lean#L561-L578)) derives `arxiv-2402.15886` from `arxiv-2402.15886.R1.H1`, `arxiv-2402.15886.R1.H2`.

## Open hypotheses

- `arxiv-2402.15886.R1.H2` is open. `OMA.R_arxiv_2402_15886_R1.H2` [#1055951] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/arxiv-2402.15886.R1.lean#L552-L559))

```lean
∀ K i N M alphaK betaK alphaI betaI : ℕ, 4 ≤ K → 0 < i → i < K → 1 ≤ N → 1 ≤ M → alphaI * K = alphaK * i → betaI * K = betaK * i → K ≤ alphaK + betaK → alphaK + betaK ≤ K * (K - 1) → (K = 4 → i = 2 → K < alphaK + betaK ∧ alphaK + betaK < K * (K - 1)) → let gap := (K : ℤ) * ((N : ℤ) - (M : ℤ) + (i : ℤ)) (betaK : ℤ) ≤ gap → gap + (alphaK : ℤ) ≤ (K : ℤ) ^ 2 → ∀ d : ℕ, 0 ≤ (OMA.S_arxiv_2402_15886.borweinSum K i N M alphaK betaK alphaI betaI).coeff d
```

## Useful lemmas

- `OMA.solution` [#322478] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/proofs/arxiv-2402.15886.R1.H1.lean#L1171-L1225)) discharges `arxiv-2402.15886.R1.H1` by proving `OMA.R_arxiv_2402_15886_R1.H1`.

## Attempts and obstacles

The failure queries returned no reports for the exact root or the displayed open leaves. [`arxiv-2402.15886`](https://wiki.lefttosolve.com/api/failures?target=arxiv-2402.15886) · [`arxiv-2402.15886.R1.H2`](https://wiki.lefttosolve.com/api/failures?target=arxiv-2402.15886.R1.H2)

**Unverified proof lead.** Translate the integer gap bounds into the precise range of summation indices in borweinSum. Seek a coefficient preserving injection pairing negative signed terms with positive terms, checking the exceptional K=4,i=2 strict bounds separately.

### Verification

Checked 2026-12-10 UTC at wiki index `cbca7557de8ea4239ee3de83b0393f888fadec57` and upstream `main` `cf01a3d665d6dc3209120c5681638d40dc83bb86`. Compared the pinned declaration files by Git blob ID. The exact proof and reduction inventory checked for pending work was `proofs/arxiv-2402.15886.R1.H1.lean`, `proofs/arxiv-2402.15886.R1.H2.lean`, `proofs/arxiv-2402.15886.lean`, `reductions/arxiv-2402.15886.R1.H1.R1.lean`, `reductions/arxiv-2402.15886.R1.H1.R2.lean`, `reductions/arxiv-2402.15886.R1.H1.R3.lean`, `reductions/arxiv-2402.15886.R1.H1.R4.lean`, `reductions/arxiv-2402.15886.R1.H2.R1.lean`, `reductions/arxiv-2402.15886.R1.H2.R2.lean`, `reductions/arxiv-2402.15886.R1.H2.R3.lean`, `reductions/arxiv-2402.15886.R1.H2.R4.lean`, `reductions/arxiv-2402.15886.R1.lean`, `reductions/arxiv-2402.15886.R2.lean`, `reductions/arxiv-2402.15886.R3.lean`, `reductions/arxiv-2402.15886.R4.lean`, `statements/arxiv-2402.15886.lean`. The query returned no matches.
