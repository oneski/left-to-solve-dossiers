# Isomorphisms of compact groups are detected by orthogonal representations

**Left to Solve ID** `arxiv-1809.08921` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1809.08921) · [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/statements/arxiv-1809.08921.lean#L29-L40)

The source is a paper on almost global homotopy theory, and the file formalizes a lemma characterising when two faithful orthogonal representations of compact groups are isomorphic in the sense that the represented groups are isomorphic by a map intertwining the representations through a linear isometry. [#1062735]

## Reduction and accepted work

The root [`OMA.S_arxiv_1809_08921.main`](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/statements/arxiv-1809.08921.lean#L29-L40) is proved directly by the accepted [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/9a2f8ac6d537f83cfeda4ca79257da8d41c637d1/proofs/arxiv-1809.08921.lean#L3-L43); there are no reduction files or intermediate leaves. The main statement is an equivalence: the representations are isomorphic exactly when there is a topological group isomorphism between the groups and a linear isometry between the representation spaces intertwining the two actions. The forward direction restricts the intertwining data, and the backward direction assembles the isomorphism from the given data. [#1062735] [#284468]

## Remaining Lean goal

None. The exact root proposition is proved. [#1062735] [#284468]

```lean
∀ (G H V W : Type*) [Group G] [Group H]
  [TopologicalSpace G] [TopologicalSpace H] [IsTopologicalGroup G] [IsTopologicalGroup H]
  [CompactSpace G] [CompactSpace H]
  [NormedAddCommGroup V] [InnerProductSpace ℝ V]
  [NormedAddCommGroup W] [InnerProductSpace ℝ W]
  (ρ : G →* (V ≃ₗᵢ[ℝ] V)) (τ : H →* (W ≃ₗᵢ[ℝ] W)),
  Function.Injective ρ → Function.Injective τ →
  Continuous (fun p : G × V => ρ p.1 p.2) →
  Continuous (fun p : H × W => τ p.1 p.2) →
  (IsomorphicInD ρ τ ↔ ∃ (u : G ≃ₜ* H) (f : V ≃ₗᵢ[ℝ] W),
    ∀ g v, f (ρ g v) = τ (u g) (f v))
```

## Proof lead

The equivalence is essentially the definition unpacked, and the next step is to prove that the space of such isomorphisms is a torsor under the centraliser of the representation, which is what the homotopy-theoretic application needs. That requires the compactness hypothesis to show the action is proper. [#284468]

## Verification

**Verification (2026-12-15).** Wiki index `9a2f8ac6d537f83cfeda4ca79257da8d41c637d1`. Pinned Git blobs: `statements/arxiv-1809.08921.lean` sha1 `529f4307675baa3a552e873bf0c8b39c4384147a` (sha256 `ca273b32fc2a5610c22a579fe93cf5996c125984229977ffb826f870ce1ae79c`) and `proofs/arxiv-1809.08921.lean` sha1 `dd61eb8c02473c67b5fcc4a1c087376221e2e761` (sha256 `fc0f8cc11924181116620b2e508e7fe6c096dbe129b93343fd19c6cdbebd56fc`); both byte-identical at upstream `main` `cb00cb6bdcc9cbf177526b42c837dad2ce459191`. Statement and accepted proof read in full; brief, frontier and declaration records checked live. Limitations: the claim and the proof are taken as published, so the argument below is a reading of that accepted proof rather than an independent reconstruction; no independent Lean build, kernel check or desk check was run and no wiki write was made. [#1062735] [#284468]
