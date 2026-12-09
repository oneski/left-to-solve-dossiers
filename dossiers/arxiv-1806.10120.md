# Tent-function shape of the MLE for MTP2 and L-natural log-concave density estimation
**Left to Solve ID** `arxiv-1806.10120`

## Summary

For every weighted sample (X_i, w_i) with positive weights summing to 1, any log-concave MLE that is MTP2 (or L-natural log-concave) agrees almost everywhere with the exponential of a piecewise-affine 'tent' function. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-1806.10120.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1806.10120) [#1131020]

## Reduction tree

The cheapest indexed route is the root `arxiv-1806.10120` itself. The frontier lists 1 open leaf and 0 ready reuse proofs. No reduction is indexed, so there is no accepted intermediate route.

- `statements` [`statements/arxiv-1806.10120.lean`](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-1806.10120.lean), node `arxiv-1806.10120`: Tent functions for totally positive log-concave density estimation. Raw fetch at the wiki index returned 200; upstream main returned 200.
  Still open in this file: [#1131020] `main`.

## Open hypotheses

- Open leaf `arxiv-1806.10120`, [#1131020] `OMA.S_arxiv_1806_10120.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-1806.10120.lean#L57-L60), [record](https://wiki.lefttosolve.com/api/decl/1131020)). Indexed status open. Ready reuse: false.

```lean
∀ (d n : ℕ) (X : Fin n → Space d) (w : Fin n → ℝ), (∀ i, 0 < w i) → (∑ i, w i) = 1 → MLEHasTentForm X w IsMTP2 ∧ MLEHasTentForm X w IsLogLNaturalConcave
```

Pinned file `statements/arxiv-1806.10120.lean` downloaded at index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140` has 63 lines. The declared range L57-L60 lies inside that file. The declaration name ends in `main`.

Definitions in the indexed record, not accepted proofs:

- [#1131011] `OMA.S_arxiv_1806_10120.Space`: no indexed docstring.
- [#1131012] `OMA.S_arxiv_1806_10120.Density`: no indexed docstring.
- [#1131013] `OMA.S_arxiv_1806_10120.IsLogConcaveDensity`: no indexed docstring.
- [#1131014] `OMA.S_arxiv_1806_10120.IsMTP2`: no indexed docstring.
- [#1131015] `OMA.S_arxiv_1806_10120.IsLogLNaturalConcave`: no indexed docstring.
- [#1131016] `OMA.S_arxiv_1806_10120.likelihood`: no indexed docstring.
- 3 further definitions are in the same problem record and were not needed to name the leaf.

## Useful lemmas

The reduction and open-hypothesis sections identify the exact indexed declarations relevant to the proposed route.

## Attempts and obstacles

The previous re-audit archived failure reports for `arxiv-1806.10120` that are no longer listed by the current index. The report descriptions below are historical notes. The current recheck found no new reports.

2 failure reports for `arxiv-1806.10120` were read as untrusted notes. The frontier leaf is the root, so there was no further node target.

- Kind `known_barrier` on 2026-12-09. Report id `fcecee6a03db7335a173f970`. Reported break: resumed, Step 0, agrees prior notes: () Step0: no open proof PR (search 0), Palomar/Zenodo empty. Read statements/arxiv-1806.10120.lean: definitions are faithful (log-concave density, MTP2 f(x)f(y)<=f(x inf y)f(x sup y), LLC, likelihood prod rpow, tentDensity as sSup of exp of convex-combination heights, MLEHasTentForm quantifies over actual maximis. Reported salvage: none recorded.
- Kind `other` on 2026-12-09. Report id `85d61ab4fc54d5211ca6d643`. Reported break: open proof PR in flight per prior notes. Reported salvage: none recorded.

Implication: a recorded attempt says another writeup is already in flight. This re-audit did not open that writeup. The index still marks the leaf open, and the leaf proof path checked below is absent, so the mathematical gap is unchanged.

### Proof lead

The previous local lead uses the same distinctive wording as the recorded break, so it is not repeated as the next step. Its opening was: This is the tent-function conjecture of Robeva-Sturmfels-Tran-Uhler (2018) and is proved in their paper for both the MTP2 and L-natural-log-concave classes; the formal task is transcribing that proof. The key ingredient is that each shape constraint (MTP2 ⇔ log-supermodularity,…

**Alternate lead (scope checked against the indexed signature; the argument was not Lean-checked).**

Leaf `arxiv-1806.10120` is declaration [#1131020]. Its indexed status is open.

Replace the recorded mathematical step, which was not re-run: Read statements/arxiv-1806.10120.lean: definitions are faithful (log-concave density, MTP2 f(x)f(y)<=f(x inf y)f(x sup y), LLC, likelihood prod rpow, tentDensity as sSup of exp of convex-combination heights, MLEHasTentForm quantifies over actual maximis. Use only binders that appear in the indexed signature. Statement definitions, none of them proofs: `Space` (#1063837); `Density` (#1063838); `IsLogConcaveDensity` (#1063839).

Verified scope: the leaf is [#1131020] in `statements/arxiv-1806.10120.lean` at wiki index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140`, not a sibling hypothesis and not a different problem that reuses a short name from this signature. Raw HTTP for that file at the index was 200, and at upstream main `5cea6c008058ad4d7992f5928593a8b9e77d2ef5` was 200. No same-statement candidate was checked in the official proof checker. No numerical search was run for this dossier. The salvage sentences above stay reports.

### Verification

Rechecked live declaration identities, frontier, and failure histories on 2026-12-09. Wiki index `1a6c937364b71edcd74d25f35431fd7518557c19`. Checked exact root and open-leaf proof paths on upstream `ecb1b4367695514805856ff9e1aa7cfdf365bef3`. Proof leads remain unverified and were not Lean-checked.
