## Summary

**Left to Solve ID** `wpc-illumination-conjecture`. The conjecture distinguishes parallelepipeds from other convex bodies by a smaller-copy covering threshold. [#1307156]

```lean
∀ (n : ℕ) (K : Set (EuclideanSpace ℝ (Fin n))), Convex ℝ K → IsCompact K → (interior K).Nonempty → CoveredBy K (2 ^ n) ∧ (¬ CoveredBy K (2 ^ n - 1) ↔ IsParallelepiped K)
```

## Reduction tree

- `wpc-illumination-conjecture.R1` derives the root from `H1` [#1136633] and `H2` [#1136634]. [#1136642]
- `wpc-illumination-conjecture.R1.H2.R1` derives `wpc-illumination-conjecture.R1.H2` from `H1` [#1136630] and `H2` [#1136631]. [#1136632]
- The accepted `OMA.solution` for `wpc-illumination-conjecture.R1.H1` in `proofs/wpc-illumination-conjecture.R1.H1.lean` has type `OMA.R_wpc_illumination_conjecture_R1.H1`. [#1136633] [#885314]
- The accepted `OMA.solution` for `wpc-illumination-conjecture.R1.H2.R1.H1` in `proofs/wpc-illumination-conjecture.R1.H2.R1.H1.lean` has type `OMA.R_wpc_illumination_conjecture_R1_H2_R1.H1`. [#1136630] [#885315]

## Open hypotheses

- `wpc-illumination-conjecture.R1.H2.R1.H2` [#1136631]

```lean
∀ n : ℕ, 3 ≤ n → ∀ K : Set (EuclideanSpace ℝ (Fin n)), Convex ℝ K → IsCompact K → (0 : EuclideanSpace ℝ (Fin n)) ∈ interior K → K ⊆ Metric.closedBall 0 1 → (∃ y ∈ K, ‖y‖ = 1) → ¬ IsParallelepiped K → CoveredBy K (2 ^ n - 1)
```

## Useful lemmas

In the normalized nonparallelepiped branch, construct a finite set of directions that illuminate every boundary support point, then formalize the step from those directions to CoveredBy with at most 2^n−1 copies. Preserve both the unit-ball containment and contact condition when transferring the construction. This is a proposed proof route. [#1136631]

## Attempts and obstacles

- Report `9ec549a7b540e0f5810e3799` on `wpc-illumination-conjecture`: The direct root triage stopped at the uniform dimension-three-and-higher covering assertion.
- Report `7bdaca5db26ecbd33b43e867` on `wpc-illumination-conjecture`: The early handoff deferred to the R1 proposal and supplied no covering construction.
- Report `afa07594a89f8bdd559a94bc` on `wpc-illumination-conjecture`: The re-deal checked the accepted normalization route and the alternate reduction. It left the normalized nonparallelepiped covering bound open. [#1136631]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wpc-illumination-conjecture.lean`, `proofs/wpc-illumination-conjecture.R1.H2.R1.H2.lean`. No independent Lean build was run. Open PR #207533 was checked by exact path and declaration. The proposed R1.H2.R2 map derives R1.H2 from four new inputs. The wiki currently reaches R1.H2 through R1.H2.R1 and its normalized nonparallelepiped leaf.
