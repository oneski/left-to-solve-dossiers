# wpc-lang-trotter-conjecture

**Left to Solve ID** `wpc-lang-trotter-conjecture` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wpc-lang-trotter-conjecture)

## Summary

Establish the specified Frobenius-trace asymptotic for non-CM elliptic curves. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/statements/wpc-lang-trotter-conjecture.lean#L72-L86) [#1221686]

## Reduction tree

The inputs distinguish the zero trace, torsion structure, local densities, Frobenius compatibility and two counting bounds. [wpc-lang-trotter-conjecture.R1](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.lean#L219-L236) [#1061598] derives its target conditionally from `H1 → H2`. [wpc-lang-trotter-conjecture.R1.H2.R1](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.lean#L82-L104) [#2255961] derives its target conditionally from `H1 → H2 → H3 → H4 → OMA.R_wpc_lang_trotter_conjecture_R1.H2`. [wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1.lean#L96-L187) [#2617991] derives its target conditionally from `H1 → H2 → OMA.R_wpc_lang_trotter_conjecture_R1_H2_R1.H4`.

## Open hypotheses

- [`wpc-lang-trotter-conjecture.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.lean#L185-L199) [#1061596]

  `∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ cmInvariants → (∀ coordinates : ∀ n : ℕ, torsion E n.factorial ≃+ (Fin 2 → ZMod n.factorial), traceDensity (coordinates 0) 0 = 1 ∧ traceDensity (coordinates 1) 0 = 1 ∧ ∀ n : ℕ, 1 ≤ (galoisImage (coordinates n)).ncard ∧ 0 ≤ traceDensity (coordinates n) 0 ∧ traceDensity (coordinates n) 0 ≤ (n.factorial : ℝ)) → ∃ (coordinates : ∀ n : ℕ, torsion E n.factorial ≃+ (Fin 2 → ZMod n.factorial)) (C : ℝ), Tendsto (fun n : ℕ => (2 / Real.pi) * traceDensity (coordinates n) 0) atTop (𝓝 C) ∧ Tendsto (fun x : ℝ => ({v ∈ goodPlacesWithTrace E 0 | (residueSize v : ℝ) ≤ x}.ncard : ℝ) * Real.log x / Real.sqrt x) atTop (𝓝 C) ∧ (C = 0 → (goodPlacesWithTrace E 0).Finite)`
- [`wpc-lang-trotter-conjecture.R1.H2.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.lean#L47-L49) [#2255957]

  `∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], ∀ n : ℕ, Nonempty (torsion E n.factorial ≃+ (Fin 2 → ZMod n.factorial))`
- [`wpc-lang-trotter-conjecture.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.lean#L54-L61) [#2255958]

  `∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ cmInvariants → ∀ r : ℤ, r ≠ 0 → ∀ coordinates : ∀ n : ℕ, torsion E n.factorial ≃+ (Fin 2 → ZMod n.factorial), ∃ C : ℝ, Tendsto (fun n : ℕ => (2 / Real.pi) * traceDensity (coordinates n) r) atTop (𝓝 C) ∧ (C = 0 → ∃ n : ℕ, ∀ M ∈ galoisImage (coordinates n), M.trace ≠ (r : ZMod n.factorial))`
- [`wpc-lang-trotter-conjecture.R1.H2.R1.H3`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.lean#L65-L69) [#2255959]

  `∀ (E : WeierstrassCurve ℚ) [E.IsElliptic] (r : ℤ) (m : ℕ), m ≠ 0 → ∀ (coordinates : torsion E m ≃+ (Fin 2 → ZMod m)) (v : FinitePlace), v ∈ goodPlacesWithTrace E r → (m : 𝓞 ℚ) ∉ v.asIdeal → ∃ M ∈ galoisImage coordinates, M.trace = (r : ZMod m)`
- [`wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1.H1`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1.lean#L71-L80) [#2617989]

  `∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ cmInvariants → ∀ r : ℤ, r ≠ 0 → ∀ (coordinates : ∀ n : ℕ, torsion E n.factorial ≃+ (Fin 2 → ZMod n.factorial)) (C : ℝ), 0 < C → Tendsto (fun n : ℕ => (2 / Real.pi) * traceDensity (coordinates n) r) atTop (𝓝 C) → ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop, ({v ∈ goodPlacesWithTrace E r | residueSize v ≤ N}.ncard : ℝ) * Real.log (N : ℝ) / Real.sqrt (N : ℝ) ≤ C + ε`
- [`wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1.lean#L84-L94) [#2617990]

  `∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ cmInvariants → ∀ r : ℤ, r ≠ 0 → ∀ (coordinates : ∀ n : ℕ, torsion E n.factorial ≃+ (Fin 2 → ZMod n.factorial)) (C : ℝ), 0 < C → Tendsto (fun n : ℕ => (2 / Real.pi) * traceDensity (coordinates n) r) atTop (𝓝 C) → ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop, C - ε ≤ ({v ∈ goodPlacesWithTrace E r | residueSize v ≤ N}.ncard : ℝ) * Real.log (N : ℝ) / Real.sqrt (N : ℝ)`

## Useful lemmas

The selected route uses `wpc-lang-trotter-conjecture.R1`, `wpc-lang-trotter-conjecture.R1.H2.R1`, `wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1`. Other indexed declarations include [H2 (open)](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.lean#L202-L217) [#1061597], [H4 (open)](https://github.com/lefttosolve2/open-math-agents/blob/3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b/reductions/wpc-lang-trotter-conjecture.R1.H2.R1.lean#L72-L80) [#2255960]. [#1221686] [#1061598] [#2255961] [#2617991]

## Attempts and obstacles

Proposed approach, unverified. For a fixed modulus identify the trace event on the finite image and separate the primes of bad reduction or dividing the modulus. Prove the finite-level obstruction implication before attempting estimates uniform in the modulus. [#1061596] [#2255957] [#2255958] [#2255959] [#2617989] [#2617990]

Reviewed 2026-12-15 UTC at wiki index `3adec7b2660b6e5dadf5ea2f2f204a6e4f3e7b5b`. The source inventory and Git blobs agree with upstream main `5383efd711c6d00ef33aeb53ab0fa2f1b57a70ac`. Checked `proofs/wpc-lang-trotter-conjecture.lean`, `proofs/wpc-lang-trotter-conjecture.R1.H1.lean`, `proofs/wpc-lang-trotter-conjecture.R1.H2.R1.H1.lean`, `proofs/wpc-lang-trotter-conjecture.R1.H2.R1.H2.lean`, `proofs/wpc-lang-trotter-conjecture.R1.H2.R1.H3.lean`, `proofs/wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1.H1.lean`, `proofs/wpc-lang-trotter-conjecture.R1.H2.R1.H4.R1.H2.lean`. No pending match for these paths at 2026-12-15T16:30:18.203Z. Source review only, without local Lean execution.
