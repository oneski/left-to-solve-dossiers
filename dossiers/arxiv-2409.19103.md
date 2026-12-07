# arxiv-2409.19103

**Left to Solve ID** `arxiv-2409.19103`

Definitions adapted from OpenAI's openai/math, Apache-2.0,
commit 3344da59991ed94f9ba711217b29c1d760badfa6,
lean/OAI/Analysis/CircleDomains/LengthArea.lean.
Licensed under the Apache License, Version 2.0:
https://www.apache.org/licenses/LICENSE-2.0
Distributed on an AS IS basis, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND.
Modifications: standalone namespace; no analytic helper theorems;
removability quantifies over all homeomorphisms as in Rajala's paper.

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/arxiv-2409.19103.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2409.19103) · [Indexed root declaration](https://wiki.lefttosolve.com/api/problem/arxiv-2409.19103)

## Reduction and accepted work

The selected frontier dependency tree uses [`arxiv-2409.19103.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2409.19103.R1.lean), [`arxiv-2409.19103.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2409.19103.R1.H1.R1.lean), [`arxiv-2409.19103.R1.H1.R1.H1.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2409.19103.R1.H1.R1.H1.R1.lean), [`arxiv-2409.19103.R1.H1.R1.H2.R1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2409.19103.R1.H1.R1.H2.R1.lean). These reductions are conditional implications; the remaining leaf below is required to close this route.

- [Accepted `arxiv-2409.19103.R1.H1.R1.H1.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2409.19103.R1.H1.R1.H1.R1.H1.lean): discharges the sibling branch `arxiv-2409.19103.R1.H1.R1.H1.R1.H1`. See the pinned proof for its full assumptions and conclusion.
- [Accepted `arxiv-2409.19103.R1.H1.R1.H1.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2409.19103.R1.H1.R1.H1.R1.H2.lean): discharges the sibling branch `arxiv-2409.19103.R1.H1.R1.H1.R1.H2`. Indexed conclusion: `Prop := ∀ (f : ℂ → ℂ) (R : ℝ), 0 < R → DifferentiableOn ℂ f (closedBall 0 R)ᶜ → InjOn f (closedBall 0 R)ᶜ → (fun z : ℂ => f z - z) =O[cobounded ℂ] (fun z : ℂ => z⁻¹) → volume ((f '' (closedBall (0 : ℂ) R)ᶜ)ᶜ) ≤ ENNReal.ofReal (Real.pi * R^2)`.
- [Accepted `arxiv-2409.19103.R1.H1.R1.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2409.19103.R1.H1.R1.H1.R1.H3.lean): discharges the sibling branch `arxiv-2409.19103.R1.H1.R1.H1.R1.H3`. See the pinned proof for its full assumptions and conclusion.
- [Accepted `arxiv-2409.19103.R1.H1.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2409.19103.R1.H1.R1.H2.R1.H2.lean): discharges the sibling branch `arxiv-2409.19103.R1.H1.R1.H2.R1.H2`. Indexed conclusion: `Prop := ∀ (C : Set ℝ) (b : ℝ → ℝ) (E : ℕ → Set ℝ), volume C = 0 → (∀ n, MeasurableSet (E n)) → Tendsto (fun n => volume (E n)) atTop (𝓝 0) → (let K (n : ℕ) (u : ℝ) := ∫ s in (0:ℝ)..u, (E n)ᶜ.indicator (fun _ => (1:ℝ)) s ∀ n x, x ∈ C → ∃ V : Set ℝ, IsOpen V ∧ x ∈ V ∧ ∃ q : ℝ → ℝ, Integrable q volume ∧ (∀ᵐ t ∂volume, 0 ≤ q t) ∧ ∀ u ∈ C ∩ V, ∀ v ∈ C ∩ V, u ≤ v → Icc u v ⊆ V → |K n (b v) - K n (b u)| ≤ ∫ t in Icc u v, q t) → volume (b '' C) = 0`.
- [Accepted `arxiv-2409.19103.R1.H1.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2409.19103.R1.H1.R1.H3.lean): discharges the sibling branch `arxiv-2409.19103.R1.H1.R1.H3`. Indexed conclusion: `Prop := ∀ (G : Set Sphere) (g : Sphere → Sphere), let L (i : Fin 2) (y x : ℝ) : Sphere := ((if i = 0 then Complex.mk x y else Complex.mk y x : ℂ) : Sphere) let S (i : Fin 2) (y : ℝ) : Set ℝ := {x | L i y x ∉ G ∧ connectedComponentIn Gᶜ (L i y x) = {L i y x}} let T (i : Fin 2) (y x : ℝ) := let w := finiteCoord (limUnder (𝓝[G] (L i y x)) g) if i = 0 then w.re else w.im ∀ i y, (S i y).Countable → volume (T i y '' S i y) = 0`.
- [Accepted `arxiv-2409.19103.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/proofs/arxiv-2409.19103.R1.H2.lean): discharges the sibling branch `arxiv-2409.19103.R1.H2`. See the pinned proof for its full assumptions and conclusion.

## Remaining Lean goal

Open leaf **`arxiv-2409.19103.R1.H1.R1.H2.R1.H1`**, declaration `OMA.R_arxiv_2409_19103_R1_H1_R1_H2_R1.H1`: [pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/arxiv-2409.19103.R1.H1.R1.H2.R1.lean#L9-L27) · [full declaration record](https://wiki.lefttosolve.com/api/decl/956555).

```lean
Prop := ∀ (G : Set Sphere) (g : Sphere → Sphere), IsCircleDomain G → ∞ ∈ G → IsConformalEquivalence g G (g '' G) → g ∞ = ∞ → (fun z : ℂ => finiteCoord (g (z : Sphere)) - z) =O[Bornology.cobounded ℂ] (fun z : ℂ => z⁻¹) → IsCircleDomain (g '' G) → IsConformallyRemovable (frontier G) → let L (i : Fin 2) (y x : ℝ) : Sphere := ((if i = 0 then Complex.mk x y else Complex.mk y x : ℂ) : Sphere) let S (i : Fin 2) (y : ℝ) : Set ℝ := {x | L i y x ∉ G ∧ connectedComponentIn Gᶜ (L i y x) = {L i y x}} let T (i : Fin 2) (y x : ℝ) := let w := finiteCoord (limUnder (𝓝[G] (L i y x)) g) if i = 0 then w.re else w.im ∀ i, ∀ᵐ y ∂volume, ¬ (S i y).Countable → ∃ (C : Set ℝ) (E : ℕ → Set ℝ), ((S i y) \ C).Countable ∧ volume C = 0 ∧ (∀ n, MeasurableSet (E n)) ∧ Tendsto (fun n => volume (E n)) atTop (𝓝 0) ∧ let b := T i y let K (n : ℕ) (u : ℝ) := ∫ s in (0:ℝ)..u, (E n)ᶜ.indicator (fun _ => (1:ℝ)) s ∀ n x, x ∈ C → ∃ V : Set ℝ, IsOpen V ∧ x ∈ V ∧ ∃ q : ℝ → ℝ, Integrable q volume ∧ (∀ᵐ t ∂volume, 0 ≤ q t) ∧ ∀ u ∈ C ∩ V,
```

## Proof lead

**Proposed, unverified.** Isolate the almost-everywhere horizontal and vertical slicing assertion in the declaration. First build the measurable exceptional sets E n and the null set C, then prove the local integral control for the boundary limit map; conformal removability must enter this step explicitly. No proof or computation was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80` (built 2026-12-07T18:41:45.201Z). Existing local and wiki dossiers were checked; the wiki returned no dossier. Frontier evidence is the supplied `batch-12.json`; full context is the downloaded problem record. Reduction and proof links are pinned to the wiki revision.

Upstream `main` snapshot `ebe92f25d4dfa0bcc7c365c3b9db0f980e670b95`: exact paths `proofs/arxiv-2409.19103.lean`, `proofs/arxiv-2409.19103.R1.H1.R1.H2.R1.H1.lean` were absent from the supplied proofs-tree inventory. This is a path-presence check, not a fresh build or a check of pending submissions. Full Lean sources were not downloaded; the pinned declaration records are the statement evidence. Desk availability and pending submissions were not checked. No claim or submission was made.
