# arxiv-2611.16672

**Left to Solve ID** `arxiv-2611.16672`

## Summary

Fernando, Ghiloni and Pawłucki, Theorem 1.10, in the four formulations
for compact and locally compact sets, with and without an auxiliary map.

[Wiki problem](https://wiki.lefttosolve.com/problem/arxiv-2611.16672) · [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L120-L134).

## Reduction tree

The current problem response lists only `statements/arxiv-2611.16672.lean`: there is no indexed reduction route or accepted proof in this response. The root `arxiv-2611.16672` is itself the sole open leaf [#1074218]. The namespace-specific definitions must be retained when matching a helper theorem.

## Open hypotheses

Exact open node: `arxiv-2611.16672`. Declaration `OMA.S_arxiv_2611_16672.main` [#1074218], [declaration record](https://wiki.lefttosolve.com/api/decl/1074218). Its complete indexed signature is:

```lean
(∀ (n : ℕ) (A : Set (Space n)) (E : Set (Set (Space n))), 1 ≤ n → n ≤ 3 → CompactInput A (fun S : E => S.val) → CompactTriangulation A (fun S : E => S.val) (fun _ => (0 : Space 0))) ∧ (∀ (n m : ℕ) (A : Set (Space n)) (E : Set (Set (Space n))) (f : A → Space m), 1 ≤ n → n ≤ 2 → CompactInput A (fun S : E => S.val) → Continuous f → DefinableGraph false univ f → CompactTriangulation A (fun S : E => S.val) f) ∧ (∀ (n : ℕ) (A : Set (Space n)) (E : Set (Set (Space n))), 1 ≤ n → n ≤ 3 → LocalInput A (fun S : E => S.val) (fun _ => (0 : Space 0)) → LocalTriangulation A (fun S : E => S.val) (fun _ => (0 : Space 0))) ∧ (∀ (n m : ℕ) (A : Set (Space n)) (E : Set (Set (Space n))) (f : A → Space m), 1 ≤ n → n ≤ 2 → LocalInput A (fun S : E => S.val) f → LocalTriangulation A (fun S : E => S.val) f)
```

The definitions and conventions in the linked statement are part of this goal. No reduction hypothesis has been assumed as a proved lemma.

## Useful lemmas

- `OMA.S_arxiv_2611_16672.Space` [#1074199]: Defined with signature `(n : ℕ)`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L10-L10).
- `OMA.S_arxiv_2611_16672.unitCube` [#1074200]: Defined with signature `(n : ℕ) : Set (Space n)`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L12-L13).
- `OMA.S_arxiv_2611_16672.AnalyticSymbol` [#1074201]: Generators of the restricted analytic expansion of the real field, with
global exponential present when the first index is true. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L17-L23).
- `OMA.S_arxiv_2611_16672.OrderSymbol` [#1074202]: Defined with signature `ℕ → Type`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L25-L26).
- `OMA.S_arxiv_2611_16672.analyticLanguage` [#1074203]: Defined with signature `(exp : Bool) : Language`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L28-L30).
- `OMA.S_arxiv_2611_16672.instance_L32` [#1074204]: Defined with signature `(exp : Bool) : (analyticLanguage exp).Structure ℝ`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L32-L42).
- `OMA.S_arxiv_2611_16672.DefinableSet` [#1074205]: Defined with signature `(exp : Bool) {n : ℕ} (A : Set (Space n)) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L44-L45).
- `OMA.S_arxiv_2611_16672.DefinableGraph` [#1074206]: Defined with signature `(exp : Bool) {n m : ℕ} {A : Set (Space n)} (D : Set (Space n)) (f : A → Space m) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L47-L51).
- `OMA.S_arxiv_2611_16672.LocallyDefinableSet` [#1074207]: Defined with signature `(exp : Bool) {n : ℕ} (Ω A : Set (Space n)) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L53-L54).
- `OMA.S_arxiv_2611_16672.LocallyDefinableGraph` [#1074208]: Defined with signature `(exp : Bool) {n m : ℕ} {A : Set (Space n)} (Ω : Set (Space n)) (f : A → Space m) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L56-L58).
- `OMA.S_arxiv_2611_16672.Complex` [#1074209]: Defined with signature `(n : ℕ)`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L60-L60).
- `OMA.S_arxiv_2611_16672.hull` [#1074210]: Defined with signature `{n : ℕ} (s : Finset (Space n)) : Set (Space n)`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L62-L63).
- `OMA.S_arxiv_2611_16672.LocallyFiniteOn` [#1074211]: Defined with signature `{n : ℕ} {ι : Type} (Ω : Set (Space n)) (A : ι → Set (Space n)) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L65-L67).
- `OMA.S_arxiv_2611_16672.SmoothOnFace` [#1074212]: A smooth extension of the restriction to the whole closed simplex. For a
triangulating map its derivative must be injective on the tangents of the
relative interior. A compatible auxiliary map only needs the extension. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L72-L78).
- `OMA.S_arxiv_2611_16672.Compatible` [#1074213]: Defined with signature `{n : ℕ} {ι : Type} {A : Set (Space n)} (K : Complex n) (h : K.space ≃ₜ A) (E : ι → Set (Space n)) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L80-L86).
- `OMA.S_arxiv_2611_16672.CompactTriangulation` [#1074214]: Compact version of a strong triangulation, including compatibility with
an auxiliary map when required. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L90-L95).
- `OMA.S_arxiv_2611_16672.LocalTriangulation` [#1074215]: Defined with signature `{n m : ℕ} {ι : Type} (A : Set (Space n)) (E : ι → Set (Space n)) (f : A → Space m) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L97-L104).
- `OMA.S_arxiv_2611_16672.CompactInput` [#1074216]: Defined with signature `{n : ℕ} {ι : Type} (A : Set (Space n)) (E : ι → Set (Space n)) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L106-L109).
- `OMA.S_arxiv_2611_16672.LocalInput` [#1074217]: Defined with signature `{n m : ℕ} {ι : Type} (A : Set (Space n)) (E : ι → Set (Space n)) (f : A → Space m) : Prop`. [Pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/arxiv-2611.16672.lean#L111-L116).

**Unverified proof lead.** Separate the four clauses and the compact versus local inputs. Establish a compatible finite triangulation lemma in the stated low dimensions before handling definable maps and locally finite extensions. This is a proposed route, not a Lean-checked argument; no candidate reuse proof was imported or checked with the official checker.

## Attempts and obstacles

The read-only failure endpoint returned no reported attempts for this problem. This is an absence of indexed reports, not evidence that an approach succeeds.

The proposed construction or missing theorem in the proof lead remains to be established. No computation or new Lean proof was performed for this dossier, and no submitted or accepted proof is asserted.

### Verification

Checked 2026-12-08 against wiki index `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (built `2026-12-08T21:02:27.338Z`). The problem, missing-dossier, and failures responses were read serially through the shared limiter. The full local `statements/arxiv-2611.16672.lean` bytes match blob `68df87ddb93e6a6dfccab8e433112a3af4373068` in the statement tree pinned at upstream revision `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The nontruncated pinned proof tree was checked for exact root/leaf path `proofs/arxiv-2611.16672.lean`; that path is absent. This is a pinned snapshot check, not a claim about later upstream changes. No desk availability or pending-submission check was made. No claim, lease, or wiki submission was created.
