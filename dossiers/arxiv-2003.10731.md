# A pressure identity in the stiff tumor growth limit

**Left to Solve ID** `arxiv-2003.10731` · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2003.10731) · [Lean result](https://github.com/lefttosolve2/open-math-agents/blob/3658578adc2ef1d88d46d4dbb1c3928afc53fbc9/proofs/arxiv-2003.10731.lean#L7612-L7612)

## Summary

Under the stated reaction, initial data and weak solution assumptions, suppose pressure and nutrient converge in L¹ on each finite time cylinder along exponents tending to infinity. The limiting pressure has a spatial gradient square integrable on each cylinder and satisfies the tested complementarity identity. [#1241648] [#1249701]

## Reduction tree

The [statement](https://github.com/lefttosolve2/open-math-agents/blob/3658578adc2ef1d88d46d4dbb1c3928afc53fbc9/statements/arxiv-2003.10731.lean#L149-L174) is proved directly by [`OMA.solution`](https://github.com/lefttosolve2/open-math-agents/blob/3658578adc2ef1d88d46d4dbb1c3928afc53fbc9/proofs/arxiv-2003.10731.lean#L7612-L7612). The proof file targets `type_of% @OMA.S_arxiv_2003_10731.main` without intermediate reductions. [#1241648] [#1249701]

## Open hypotheses

None. The following is the settled statement of `OMA.S_arxiv_2003_10731.main`. [#1241648] [#1249701]

```lean
∀ (d : ℕ) (G : ℝ → ℝ → ℝ) (H K : ℝ → ℝ) (β pH pB cB : ℝ) (n₀ c₀ : ℝ → E d → ℝ) (nLim cLim : E d → ℝ) (n c : ℝ → ST d → ℝ), 0 < d → Reaction G H K β pH pB cB → InitialFamily G H K pH cB n₀ c₀ nLim cLim → (∀ γ : ℝ, 1 < γ → ∀ T : ℝ, 0 < T → ∃ gp gc : ST d → E d, IsWeakSolution γ G H K cB T (n₀ γ) (c₀ γ) (n γ) (c γ) gp gc) → ∀ (γs : ℕ → ℝ) (pInf cInf : ST d → ℝ), (∀ k, 1 < γs k) → Tendsto γs atTop atTop → AEStronglyMeasurable pInf (volume.restrict (Ioi (0 : ℝ) ×ˢ (univ : Set (E d)))) → AEStronglyMeasurable cInf (volume.restrict (Ioi (0 : ℝ) ×ˢ (univ : Set (E d)))) → (∀ T : ℝ, 0 < T → Tendsto (fun k => eLpNorm (fun z => n (γs k) z ^ γs k - pInf z) 1 (volume.restrict (Q d T))) atTop (𝓝 0)) → (∀ T : ℝ, 0 < T → Tendsto (fun k => eLpNorm (fun z => c (γs k) z - cInf z) 1 (volume.restrict (Q d T))) atTop (𝓝 0)) → ∃ g : ST d → E d, (∀ T : ℝ, 0 < T → MemLp g 2 (volume.restrict (Q d T)) ∧ IsSpaceGrad T pInf g) ∧ ∀ ζ : ST d → ℝ, ContDiff ℝ ∞ ζ → HasCompactSupport ζ → tsupport ζ ⊆ Ioi (0 : ℝ) ×ˢ (univ : Set (E d)) → ∫ z in Ioi (0 : ℝ) ×ˢ (univ : Set (E d)), (-(‖g z‖ ^ 2 * ζ z) - pInf z * dx ζ z (g z) + pInf z * G (pInf z) (cInf z) * ζ z) = 0
```

## Useful lemmas

The proof localizes a compactly supported positive-time test to a cylinder whose upper endpoint exceeds a bound on its support. It transfers the finite-time integral identity to all positive times by vanishing outside that cylinder. [#1249701]

## Attempts and obstacles

In checking the localization choose the floor of the support bound plus one for the endpoint. Outside the test support both the test and its spatial derivative vanish locally. Verify agreement of the chosen gradient with the finite-cylinder representative before replacing the squared norm. [#1241648] [#1249701]

**Verification (2026-12-19).** The wiki brief and frontier show a settled root with no open leaves. Blob pins agree at wiki index `3658578adc2ef1d88d46d4dbb1c3928afc53fbc9` and GitHub `main` `735b465fa20539cb522b8f9648d883bbf18c8d4c` for `proofs/arxiv-2003.10731.lean` Git blob `b43894407c554377088ab2d4ee2b8791264753a1`, `statements/arxiv-2003.10731.lean` Git blob `bcd4e10f7c4792d09750673c10e8d1a32c96d584`. Checked declaration records and source lines. No independent Lean build or desk check. [#1249701]
