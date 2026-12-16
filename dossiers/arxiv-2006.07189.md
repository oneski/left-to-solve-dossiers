# Lemma 2.8: the piecewise lower bound on the pinned-string drift difference.

**Left to Solve ID** `arxiv-2006.07189`

Lemma 2.8: the piecewise lower bound on the pinned-string drift difference. The exact root is marked proved in the live frontier and is proved by the accepted proof result. [#2148519] [#2212115]

[Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2006.07189) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/statements/arxiv-2006.07189.lean#L7-L13) [#2148519]

## Reduction and accepted work

There are no reduction files: the pinned tree contains only `statements/arxiv-2006.07189.lean` and `proofs/arxiv-2006.07189.lean`. The root [`OMA.S_arxiv_2006_07189.main`](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/statements/arxiv-2006.07189.lean#L7-L13) is recorded with status `solved`, and the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/proofs/arxiv-2006.07189.lean#L5-L48) has status `proved`. The statement file has no auxiliary declarations before `main` at [line 7](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/statements/arxiv-2006.07189.lean#L7). The accepted proof file `proofs/arxiv-2006.07189.lean` has 48 lines (the root namespace) and 1 parsed declarations; the closing [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/proofs/arxiv-2006.07189.lean#L5-L48) occupies lines 5–48. Tactics appearing in that closing proof region include `intro, dsimp, let, have, linarith, rw, ring, positivity, constructor, trans`. No other local declaration name is visibly invoked by the closing proof term.  In the pinned source the closing declaration has result status `proved` and the live frontier reports the exact root as settled. [#2148519] [#2212115]

The live frontier is settled rather than reduced: `settled=true`, `disproved=false`, `openNeeded=0`, `leaves=[]`, and `progress=open:0, solved:1, closed:true`. [#2148519] [#2212115]

## Remaining Lean goal

None open. The frontier has zero leaves and the root proposition is proved by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/proofs/arxiv-2006.07189.lean#L5-L48).

```lean
∀ (x₁ x₂ : ℝ) (h₁ : 0 ≤ x₁) (h₁₂ : x₁ ≤ x₂) (h₂ : x₂ ≤ 1),
    let D := Real.sqrt 2 / Real.pi ^ 2 * (Real.cos (Real.pi * x₁) - Real.cos (Real.pi * x₂))
    (x₁ + x₂ ≤ 1 →
      Real.sqrt 2 / (8 * Real.pi ^ 2) * (x₂ - x₁) * (x₂ + x₁) ≤ D) ∧
    (1 < x₁ + x₂ →
      Real.sqrt 2 / (2 * Real.pi ^ 2) * (x₂ - x₁) * (1 - (x₂ + x₁) / 2) ≤ D)
```

The formal root signature features universal quantification, implication, conjunction, non-strict inequality, strict inequality, equality, and local let bindings. The live brief exposes only a capped prefix of the long root declaration; that prefix matches the pinned source `main` type exactly after whitespace normalization, and the full source type was checked in the statement file for quantifier order, implication direction, and strict versus weak relations. [#2148519] [#2212115]

## Proof lead

No proof work remains for the literal root statement: it is established by accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/proofs/arxiv-2006.07189.lean#L5-L48). For a nearby target, the concrete adaptation entry point is [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/8535c6779f3a883d261b321be159ee6488682d13/proofs/arxiv-2006.07189.lean#L5-L48) together with the pinned statement definitions. This is conditional reuse guidance based on the pinned source, not a new proof or a compile-checked claim. [#2148519] [#2212115]

The formal scope is exactly the Lean declaration in `statements/arxiv-2006.07189.lean` with its local definitions and hypotheses; no semantic strengthening or weakening outside that type was checked, and no reduction files exist for this problem. [#2148519] [#2212115]

## Verification

Checked 2026-12-16 (UTC) against wiki pinned index `b5d040f81ee93e95455fbdb44414df0f69c7784e`, served declaration index `8535c6779f3a883d261b321be159ee6488682d13` and upstream `main` `815662fb870cf23cc7fe3736e374fbf042237cd1`. Exact root proof paths: `statements/arxiv-2006.07189.lean` lines 7–13 for the root declaration and `proofs/arxiv-2006.07189.lean` lines 5–48 for the accepted result; no reduction path exists. Pinned Git blobs: `proofs/arxiv-2006.07189.lean` sha1 `85e6ea7836670747c9c8b08aeebd26d87bb9c2b2` (sha256 `969498bf7590fc2320ae264346aea561ad166c9017c6a974eed5e768dfedec46`); `statements/arxiv-2006.07189.lean` sha1 `f3c8e717fd0bf57a2a53de545a1fb10dc690369a` (sha256 `85ee8e0d5a3a1b02f63599eb228fcf37ada9befd4e5e6bc86f5f4bbc77ffc981`); these bytes were verified identical at the pinned index, the served declaration revision, and upstream `main` `815662fb870cf23cc7fe3736e374fbf042237cd1`. The statement and proof files were parsed and reviewed, root and result types and polarity were matched to the source, citations were matched to live declaration records, and hypothesis statuses and the frontier were reconciled against fresh live reads. Limitations: no independent Lean build or desk check was run, claim status was not checked, and no wiki write was made. [#2148519] [#2212115]
