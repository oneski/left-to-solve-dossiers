# Weakly semiample cotangent bundles and infinite fundamental group

**Left to Solve ID** `arxiv-2406.04139` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2406.04139) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/statements/arxiv-2406.04139.lean#L84-L91)

Esposito and Mistretta conjecture that a compact connected Kähler manifold of general type zero with weakly semiample cotangent bundle has infinite fundamental group at every point. The Lean root states the implication from not being of general type and weakly semiample cotangent to infiniteness of the fundamental group. [#2118886]

## Reduction and accepted work

The root proposition is open: no reduction file and no accepted proof of it is indexed, so the whole problem is the single Lean declaration below. [#2118886]

No reduction or accepted proof is indexed. The statement is a direct implication between the geometric predicates `IsOfGeneralType` and `HasWeaklySemiampleCotangent` and the group-theoretic conclusion, so the formal bottleneck is the theory of symmetric differentials and their chart transition laws.

## Remaining Lean goal

The frontier reports one open leaf at progress `{"open": 1, "solved": 0, "closed": false}`. Open leaf **`OMA.S_arxiv_2406_04139.main`** — [declaration record](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/statements/arxiv-2406.04139.lean#L84-L90) in [pinned source](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/statements/arxiv-2406.04139.lean). [#2118886]

```lean
∀ (n : ℕ) (X : Type u) [TopologicalSpace X] [T2Space X]
    [SecondCountableTopology X] [CompactSpace X] [ConnectedSpace X]
    [ChartedSpace (Coordinates n) X] [IsManifold (ComplexModel n) ω X],
  ¬ IsOfGeneralType X n → HasWeaklySemiampleCotangent X n →
    ∀ x : X, Infinite (FundamentalGroup X x)
```

## Proof lead

A concrete plan is to adapt the paper's bundle argument: show that a finite fundamental group forces enough symmetric differentials to make the manifold of general type, and formalize the contradiction through the semiampleness hypothesis. The first lemma should relate the space of symmetric differentials on the universal cover to invariant sections on the base. [#2118886]

## Verification

**Verification (2026-12-15).** Wiki index `0441e3862bd9656e2bd79e1929a1f1a6dc3c648c`, served brief revision `9a2f8ac6d537f83cfeda4ca79257da8d41c637d1`. Pinned Git blobs: `statements/arxiv-2406.04139.lean` sha1 `57f0655e473b3f502487f01e238022abcc87c97d` (sha256 `67c99bd39e30f3806d6c3b25e654124203653c7e6df0646fbb4733c9fbc239e8`) and no further proof or reduction blob is indexed, all byte-identical at upstream `main` `cc8ad009f0b3d38816d2aec513bb619ad4a45215` by tree metadata. The statement was read in full; the indexed proof and reduction declarations were checked against the wiki records; brief, frontier and declaration records were checked live. No independent Lean build or desk check was run and no wiki write was made. [#2118886]
