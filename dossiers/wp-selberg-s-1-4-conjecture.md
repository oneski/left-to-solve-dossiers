## Summary

**Left to Solve ID** `wp-selberg-s-1-4-conjecture`. The root excludes positive Laplacian eigenvalues below one quarter for the indexed congruence-subgroup eigenfunctions. [#1306603]

```lean
∀ (Γ : Subgroup SL(2, ℤ)), CongruenceSubgroup.IsCongruenceSubgroup Γ → ∀ (f : ℂ → ℂ) (eigenvalue : ℝ), 0 < eigenvalue → ContDiffOn ℝ ∞ f {z : ℂ | 0 < z.im} → (∃ z : ℍ, f (z : ℂ) ≠ 0) → (∀ (g : Γ) (z : ℍ), f (((g : SL(2, ℤ)) • z : ℍ) : ℂ) = f (z : ℂ)) → (∀ g : SL(2, ℤ), IntegrableOn (fun z : ℍ => ‖f ((g • z : ℍ) : ℂ)‖ ^ 2) ModularGroup.fd) → (∀ z : ℍ, (-(z.im ^ 2)) • Laplacian.laplacian f (z : ℂ) = eigenvalue • f (z : ℂ)) → 1 / 4 ≤ eigenvalue
```

## Reduction tree

- `wp-selberg-s-1-4-conjecture.R1` derives the root from `H1` [#1135668] and `H2` [#1135669]. [#1135670]

## Open hypotheses

- `wp-selberg-s-1-4-conjecture.R1.H1` [#1135668]

```lean
∀ (Γ : Subgroup SL(2, ℤ)), CongruenceSubgroup.IsCongruenceSubgroup Γ → ∀ (f : ℂ → ℂ) (eigenvalue : ℝ), 0 < eigenvalue → eigenvalue < 975 / 4096 → ContDiffOn ℝ ∞ f {z : ℂ | 0 < z.im} → (∀ z : ℂ, 0 < z.im → (f z).im = 0) → (∃ z : ℍ, f (z : ℂ) ≠ 0) → (∃ z₁ z₂ : ℍ, f (z₁ : ℂ) ≠ f (z₂ : ℂ)) → (∀ (g : Γ) (z : ℍ), f (((g : SL(2, ℤ)) • z : ℍ) : ℂ) = f (z : ℂ)) → (∀ g : SL(2, ℤ), IntegrableOn (fun z : ℍ => ‖f ((g • z : ℍ) : ℂ)‖ ^ 2) ModularGroup.fd) → (∀ z : ℍ, (-(z.im ^ 2)) • Laplacian.laplacian f (z : ℂ) = eigenvalue • f (z : ℂ)) → False
```

- `wp-selberg-s-1-4-conjecture.R1.H2` [#1135669]

```lean
∀ (Γ : Subgroup SL(2, ℤ)), CongruenceSubgroup.IsCongruenceSubgroup Γ → ∀ (f : ℂ → ℂ) (eigenvalue : ℝ), 975 / 4096 ≤ eigenvalue → eigenvalue < 1 / 4 → ContDiffOn ℝ ∞ f {z : ℂ | 0 < z.im} → (∀ z : ℂ, 0 < z.im → (f z).im = 0) → (∃ z : ℍ, f (z : ℂ) ≠ 0) → (∃ z₁ z₂ : ℍ, f (z₁ : ℂ) ≠ f (z₂ : ℂ)) → (∀ (g : Γ) (z : ℍ), f (((g : SL(2, ℤ)) • z : ℍ) : ℂ) = f (z : ℂ)) → (∀ g : SL(2, ℤ), IntegrableOn (fun z : ℍ => ‖f ((g • z : ℍ) : ℂ)‖ ^ 2) ModularGroup.fd) → (∀ z : ℍ, (-(z.im ^ 2)) • Laplacian.laplacian f (z : ℂ) = eigenvalue • f (z : ℂ)) → False
```

## Useful lemmas

Establish the correspondence between the smooth, invariant, integrable functions in the leaf and the analytic automorphic spectrum, with the exact Laplacian normalization and measure. This bridge is needed to apply a spectral bound below 975/4096. The interval from that bound up to one quarter still needs a stronger exclusion. This is a proposed proof route. [#1135668] [#1135669]

## Attempts and obstacles

- Report `56ff5dd520efc9ef172eeccf` on `wp-selberg-s-1-4-conjecture`: The direct approach identified the automorphic spectral conjecture and did not establish the full quarter bound.
- Report `f9155695ec55ccaee6d58814` on `wp-selberg-s-1-4-conjecture`: The re-deal identified the lower known spectral threshold and left the interval above it unresolved. The definition match to the indexed eigenfunctions still has to be formalized even for the lower threshold. [#1135668] [#1135669]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/wp-selberg-s-1-4-conjecture.lean`, `proofs/wp-selberg-s-1-4-conjecture.R1.H1.lean`, `proofs/wp-selberg-s-1-4-conjecture.R1.H2.lean`. No independent Lean build was run. Open PR #220171 was checked by exact path and declaration. The proposed R2 map derives the root from three inputs. The wiki selected the indexed R1 split at 975/4096.
