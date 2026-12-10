## Summary

**Left to Solve ID** `wp-birkhoff`. The conjecture characterizes smooth strictly convex integrable billiard tables as ellipses. [#1305393]

```lean
∀ (Ω : Set (EuclideanSpace ℝ (Fin 2))) (γ : ℝ → EuclideanSpace ℝ (Fin 2)), IsCompact Ω → StrictConvex ℝ Ω → (interior Ω).Nonempty → SmoothBoundary γ (frontier Ω) → (∃ δ > 0, ∀ x ∈ interior Ω, infDist x (frontier Ω) < δ → ∃ D, IsCaustic Ω γ D ∧ x ∈ frontier D) → ∃ A : EuclideanSpace ℝ (Fin 2) ≃ᵃ[ℝ] EuclideanSpace ℝ (Fin 2), Ω = A '' closedBall 0 1
```

## Reduction tree

- `wp-birkhoff.R1` derives the root from `H1` [#1134201] and `H2` [#1134202]. [#1134203]
- The accepted `OMA.solution` for `wp-birkhoff.R1.H1` in `proofs/wp-birkhoff.R1.H1.lean` has type `OMA.R_wp_birkhoff_R1.H1`. [#1134201] [#880588]

## Open hypotheses

- `wp-birkhoff.R1.H2` [#1134202]

```lean
∀ (Ω : Set (EuclideanSpace ℝ (Fin 2))) (γ : ℝ → EuclideanSpace ℝ (Fin 2)), IsCompact Ω → StrictConvex ℝ Ω → (0 : EuclideanSpace ℝ (Fin 2)) ∈ interior Ω → ‖γ 0‖ = 1 → SmoothBoundary γ (frontier Ω) → (∃ δ > 0, ∀ x ∈ interior Ω, infDist x (frontier Ω) < δ → ∃ D, IsCaustic Ω γ D ∧ x ∈ frontier D) → ∃ A : EuclideanSpace ℝ (Fin 2) ≃ᵃ[ℝ] EuclideanSpace ℝ (Fin 2), Ω = A '' closedBall 0 1
```

## Useful lemmas

For the normalized table, derive an invariant foliation for the boundary collar from the caustic hypotheses in the indexed billiard map. A rigidity lemma then has to recover the whole table as an affine image of a disk. Track the reflection law and the boundary normalization separately. This is a proposed proof route. [#1134202]

## Attempts and obstacles

- Report `e40fe92cbc82ff77afc56951` on `wp-birkhoff`: The earlier approach proposed twist maps and Aubry–Mather theory. It provided no rigidity theorem for all tables satisfying the indexed collar hypothesis.
- Report `546b08726f450418cda2e3ba` on `wp-birkhoff`: The direct root triage found only restricted positive cases and no route from collar integrability to the global ellipse classification.
- Report `d50f681c7461143e1e360577` on `wp-birkhoff`: The repeat triage recorded the missing billiard dynamics infrastructure and no formal bridge to an unrestricted rigidity result. [#1134202]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-birkhoff.lean`, `proofs/wp-birkhoff.R1.H2.lean`. No independent Lean build was run.
