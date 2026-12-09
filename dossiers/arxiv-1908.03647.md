# The boundary conjecture for doubly stochastic spectra

**Left to Solve ID** `arxiv-1908.03647`

## Summary

The boundary conjecture for doubly stochastic spectra.

## Reduction and accepted work

The cheapest indexed route goes through `arxiv-1908.03647.R1`. It still needs 2 open leaves and has 0 ready reuse proofs. A reduction derives its parent from the remaining hypotheses; it does not prove the root by itself.

- `statements` [`statements/arxiv-1908.03647.lean`](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/statements/arxiv-1908.03647.lean), node `arxiv-1908.03647`: The boundary conjecture for doubly stochastic spectra. Raw fetch at the wiki index returned 200; upstream main returned 200.
  Still open in this file: [#1065067] `main`.
- `reductions` [`reductions/arxiv-1908.03647.R1.lean`](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/reductions/arxiv-1908.03647.R1.lean), node `arxiv-1908.03647.R1`: arxiv-1908.03647.R1. Raw fetch at the wiki index returned 200; upstream main returned 200.
  Conditional or local declaration with indexed status proved: [#1303785] `OMA.R_arxiv_1908_03647_R1.spectrum_vec`. This does not close the root.
  Still open in this file: [#1303790] `H1`, [#1303791] `H2`.

## Remaining Lean goal

- Open leaf `arxiv-1908.03647.R1.H1`, [#1303790] `OMA.R_arxiv_1908_03647_R1.H1` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/reductions/arxiv-1908.03647.R1.lean#L95-L95), [record](https://wiki.lefttosolve.com/api/decl/1303790)). Indexed status open. Ready reuse: false.

```lean
Prop := ∀ n : ℕ, IsClosed (eigenvalueRegion n)
```

Pinned file `reductions/arxiv-1908.03647.R1.lean` downloaded at index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140` has 128 lines. The declared range L95-L95 lies inside that file. The declaration name ends in `H1`.

- Open leaf `arxiv-1908.03647.R1.H2`, [#1303791] `OMA.R_arxiv_1908_03647_R1.H2` ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/343f8aaeeb4fe2298b43c376de5eaef74ce9f140/reductions/arxiv-1908.03647.R1.lean#L99-L102), [record](https://wiki.lefttosolve.com/api/decl/1303791)). Indexed status open. Ready reuse: false.

```lean
Prop := ∀ n : ℕ, 0 < n → ∀ z ∈ frontier (eigenvalueRegion n), ‖z‖ < 1 → ∃ (v : Fin n → ℂ) (S : Finset (Equiv.Perm (Fin n))), v ≠ 0 ∧ S.Nonempty ∧ Collinear ℝ (Set.range fun p : S => v ∘ p.val) ∧ z • v ∈ convexHull ℝ (Set.range fun p : S => v ∘ p.val)
```

Pinned file `reductions/arxiv-1908.03647.R1.lean` downloaded at index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140` has 128 lines. The declared range L99-L102 lies inside that file. The declaration name ends in `H2`.

Other open declarations are not on the cheapest leaf: [#1065067] `OMA.S_arxiv_1908_03647.main`. Proving the frontier leaf does not write their proofs.

Definitions in the indexed record, not accepted proofs:

- [#1065065] `OMA.S_arxiv_1908_03647.complexSpectrum`: The eigenvalues over the complex numbers of a real square matrix.
- [#1065066] `OMA.S_arxiv_1908_03647.eigenvalueRegion`: The region DSₙ of eigenvalues attained by doubly stochastic matrices.

## Attempts and obstacles

3 root failure reports for `arxiv-1908.03647` were read as untrusted notes. Separate reads for frontier targets `arxiv-1908.03647.R1.H1`, `arxiv-1908.03647.R1.H2` returned no reports.

- Kind `known_barrier` on 2026-12-09. Report id `cf2996bd605fc3ad5d2589ba`. Reported break: Harlev-Johnson-Lim Boundary Conjecture for all n remains open (7.449); root work belongs to R1 steps/PR183893. Reported salvage: none recorded. Reported closeness: triage only.
- Kind `known_barrier` on 2026-12-09. Report id `e71b23deff0f63c82c04f612`. Reported break: Open conjecture; no known proof for n>=5, computational support only. Reported salvage: none recorded. Reported closeness: none.
- Kind `known_barrier` on 2026-12-09. Report id `edbedc8ed5259643bdca0c59`. Reported break: (, literature pass 2026-12-02) New partial result, NOT a full solution: arXiv:2611.30905 (v2, 2026-11-23), "Eigenvalues of doubly stochastic matrices in large orders", proves DS_N = PM_N (union of convex hulls of k-th roots of unity, k <= N) for every N >= 450, and determines DS_5 and DS_6 by computer-assisted proof (DS_6 = PM_6; DS_5 = PM_5 plus segments from 0 to two con. Reported salvage: none recorded.

Implication: the next proof has to change the recorded break. Repeating that step on the same leaf is the obstacle these reports exist to prevent.

## Proof lead

**Alternate lead (scope checked against the indexed signature; the argument was not Lean-checked).**

Leaf `arxiv-1908.03647.R1.H1` is declaration [#1303790]. Its indexed status is open.

Replace the recorded mathematical step, which was not re-run: (, literature pass 2026-12-02) New partial result, NOT a full solution: arXiv:2611.30905 (v2, 2026-11-23), "Eigenvalues of doubly stochastic matrices in large orders", proves DS_N = PM_N (union of convex hulls of k-th roots of unity, k <= N) for every N >= 450, and determines DS…. Use only binders that appear in the indexed signature. Statement definitions, none of them proofs: `complexSpectrum` (#1065065: The eigenvalues over the complex numbers of a real square matrix.); `eigenvalueRegion` (#1065066: The region DSₙ of eigenvalues attained by doubly stochastic matrices.).

Leaf `arxiv-1908.03647.R1.H2` is declaration [#1303791]. Its indexed status is open.

Replace the recorded mathematical step, which was not re-run: (, literature pass 2026-12-02) New partial result, NOT a full solution: arXiv:2611.30905 (v2, 2026-11-23), "Eigenvalues of doubly stochastic matrices in large orders", proves DS_N = PM_N (union of convex hulls of k-th roots of unity, k <= N) for every N >= 450, and determines DS…. Use only binders that appear in the indexed signature. Statement definitions, none of them proofs: `complexSpectrum` (#1065065: The eigenvalues over the complex numbers of a real square matrix.); `eigenvalueRegion` (#1065066: The region DSₙ of eigenvalues attained by doubly stochastic matrices.).

Verified scope: the leaf is [#1303790] in `reductions/arxiv-1908.03647.R1.lean` at wiki index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140`, not a sibling hypothesis and not a different problem that reuses a short name from this signature. Raw HTTP for that file at the index was 200, and at upstream main `5cea6c008058ad4d7992f5928593a8b9e77d2ef5` was 200. No same-statement candidate was checked in the official proof checker. No numerical search was run for this dossier. The salvage sentences above stay reports.

## Verification

Checked 2026-12-09 against wiki index `343f8aaeeb4fe2298b43c376de5eaef74ce9f140` (built 2026-12-09T20:19:51.217Z). The dossier endpoint returned 404. Upstream open-math-agents main was `5cea6c008058ad4d7992f5928593a8b9e77d2ef5`. Formal-conjectures upstream commit recorded by the wiki info endpoint was `9097e2f90e66d2f6244209cb1c07f7120d17ec53`; those blobs were not re-fetched.

Exact root proof path `proofs/arxiv-1908.03647.lean`: index 404, main 404.
Exact leaf proof path `proofs/arxiv-1908.03647.R1.H1.lean`: index 404, main 404.
Exact leaf proof path `proofs/arxiv-1908.03647.R1.H2.lean`: index 404, main 404.
All 2 indexed file path(s) returned HTTP 200 at `343f8aaeeb4fe2298b43c376de5eaef74ce9f140`.

Limits: shared-limiter reads from 2026-12-09T20:39:59Z through 2026-12-09T20:48:45Z, plus one index re-check, recorded no HTTP 503. No claim, lease, release, or proof submission was made. Desk availability and pending submissions were not checked. Declaration identifiers were re-read from this index; older numbers that do not appear here are stale. The alternate lead was not compiled.
