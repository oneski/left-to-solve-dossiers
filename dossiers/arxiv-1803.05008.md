# Bandwidth of the inverse source problem is bounded by the Bessel-Y zero index
**Left to Solve ID** `arxiv-1803.05008`

## Summary

For every k > 0 and radii 0 < sourceRadius <= measurementRadius, there exist naturals `bandwidth` and `upperBound` which are the least elements of the two defined sets, with `bandwidth <= upperBound`. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-1803.05008.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1803.05008) [#1130741]

## Reduction tree

The cheapest indexed route is the root `arxiv-1803.05008` itself. The frontier lists 1 open leaf and 0 ready reuse proofs. No reduction is indexed, so there is no accepted intermediate route.

- `statements` [`statements/arxiv-1803.05008.lean`](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-1803.05008.lean), node `arxiv-1803.05008`: Explicit tight bounds on the stably recoverable information for the inverse source problem. Raw fetch at the wiki index returned 200; upstream main returned 200.
  Still open in this file: [#1130741] `main`.

## Open hypotheses

- Open leaf `arxiv-1803.05008`, [#1130741] `OMA.S_arxiv_1803_05008.main` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-1803.05008.lean#L53-L60), [record](https://wiki.lefttosolve.com/api/decl/1130741)). Indexed status open. Ready reuse: false.

```lean
∀ k sourceRadius measurementRadius : ℝ, 0 < k → 0 < sourceRadius → sourceRadius ≤ measurementRadius → ∃ bandwidth upperBound : ℕ, IsLeast (decreasingTailStarts k sourceRadius measurementRadius) bandwidth ∧ IsLeast {m : ℕ | k * sourceRadius ≤ firstPositiveYZero m} upperBound ∧ bandwidth ≤ upperBound
```

Pinned file `statements/arxiv-1803.05008.lean` downloaded at index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140` has 63 lines. The declared range L53-L60 lies inside that file. The declaration name ends in `main`.

Definitions in the indexed record, not accepted proofs:

- [#1130736] `OMA.S_arxiv_1803_05008.besselJ`: The integer-order Bessel function J, using NIST DLMF 10.9.2.
- [#1130737] `OMA.S_arxiv_1803_05008.besselY`: The integer-order Bessel function Y for positive arguments, using NIST DLMF 10.9.7.
- [#1130738] `OMA.S_arxiv_1803_05008.firstPositiveYZero`: The first positive zero of the integer-order Bessel function Y.
- [#1130739] `OMA.S_arxiv_1803_05008.angularSingularValue`: The angular singular value at order m in Lemma 1. The Lommel integral rewrites the squared source factor as twice the integral below divided by the squared dim….
- [#1130740] `OMA.S_arxiv_1803_05008.decreasingTailStarts`: The candidate starting indices from the bandwidth definition in the paper.

## Useful lemmas

The reduction and open-hypothesis sections identify the exact indexed declarations relevant to the proposed route.

## Attempts and obstacles

The previous re-audit archived failure reports for `arxiv-1803.05008` that are no longer listed by the current index. The report descriptions below are historical notes. The current recheck found no new reports.

2 failure reports for `arxiv-1803.05008` were read as untrusted notes. The frontier leaf is the root, so there was no further node target.

- Kind `known_barrier` on 2026-12-09. Report id `e2928466ee1d72ab4bebb908`. Reported break: Hankel ratio monotonicity analytic core. Reported salvage: none recorded. Reported closeness: none.
- Kind `known_barrier` on 2026-12-09. Report id `41985493057cc6fc9f713298`. Reported break: Released after triage (not attempted). The remaining analytic barriers named in prior notes (#720549) are (1) monotonicity in z of the consecutive Hankel squared-value ratio via Nicholson's integral and an opposite-order covariance inequality, (2) W_{m+1}*Lommel(m+1) < W_m*Lommel(m) descent up to the first positive Y_m zero with pointwise integrand comparison already known to fail near the endpoint (m=10), and (3) e…. Reported salvage: none recorded.

Implication: the next proof has to change the recorded break. Repeating that step on the same leaf is the obstacle these reports exist to prevent.

### Proof lead

The previous local lead uses the same distinctive wording as the recorded break, so it is not repeated as the next step. Its opening was: Formalize Karamehmedović's Lemma 1: the angular singular value sequence is eventually strictly decreasing and is controlled by `besselJ m (k*R0)^2 + besselY m (k*R0)^2`, which is monotone once `m` exceeds the first Y-zero index. Key Mathlib bridges needed: the Lommel integral `∫…

**Alternate lead (scope checked against the indexed signature; the argument was not Lean-checked).**

Leaf `arxiv-1803.05008` is declaration [#1130741]. Its indexed status is open.

The indexed goal only compares least elements. Show each named set is nonempty, take those least elements, and deduce the inequality from membership. Do not rebuild this recorded analytic step: The remaining analytic barriers named in prior notes (#720549) are (1) monotonicity in z of the consecutive Hankel squared-value ratio via Nicholson's integral and an opposite-order covariance inequality, (2) W_{m+1}*Lommel(m+1) < W_m*Lomm….

Verified scope: the leaf is [#1130741] in `statements/arxiv-1803.05008.lean` at wiki index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140`, not a sibling hypothesis and not a different problem that reuses a short name from this signature. Raw HTTP for that file at the index was 200, and at upstream main `5cea6c008058ad4d7992f5928593a8b9e77d2ef5` was 200. No same-statement candidate was checked in the official proof checker. No numerical search was run for this dossier. The salvage sentences above stay reports.

### Verification

Rechecked live declaration identities, frontier, and failure histories on 2026-12-09. Wiki index `1a6c937364b71edcd74d25f35431fd7518557c19`. Checked exact root and open-leaf proof paths on upstream `ecb1b4367695514805856ff9e1aa7cfdf365bef3`. Proof leads remain unverified and were not Lean-checked.
