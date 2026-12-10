# wp-nearby-lagrangian-conjecture

**Left to Solve ID** `wp-nearby-lagrangian-conjecture`

## Summary

An exact Lagrangian embedding in a cotangent bundle should be related to the zero section by the Hamiltonian isotopy encoded in the Lean goal.

[Wiki problem](https://wiki.lefttosolve.com/problem/wp-nearby-lagrangian-conjecture) · [Root Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/statements/wp-nearby-lagrangian-conjecture.lean#L71-L82)

## Reduction tree

- `OMA.R_wp_nearby_lagrangian_conjecture_R1.main` [#1135418] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-nearby-lagrangian-conjecture.R1.lean#L183-L194)) derives `wp-nearby-lagrangian-conjecture` from `wp-nearby-lagrangian-conjecture.R1.H1`, `wp-nearby-lagrangian-conjecture.R1.H2`.

## Open hypotheses

- `wp-nearby-lagrangian-conjecture.R1.H1` is open. `OMA.R_wp_nearby_lagrangian_conjecture_R1.H1` [#1135416] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-nearby-lagrangian-conjecture.R1.lean#L152-L165))

```lean
∀ (Q L : Type)
    [TopologicalSpace Q] [T2Space Q] [CompactSpace Q] [ConnectedSpace Q]
    [ChartedSpace (Model 1) Q] [IsManifold (𝓡 1) ∞ Q]
    [TopologicalSpace L] [T2Space L] [CompactSpace L] [ConnectedSpace L]
    [ChartedSpace (Model 1) L] [IsManifold (𝓡 1) ∞ L]
    (e : L → Cotangent 1 Q),
    range e ≠
      range (Bundle.zeroSection (DualModel 1)
        (fun x : Q => TangentSpace (𝓡 1) x →L[ℝ] Bundle.Trivial Q ℝ x)) →
    IsExactLagrangian e →
      HamiltonianIsotopic (range e)
        (range (Bundle.zeroSection (DualModel 1)
          (fun x : Q => TangentSpace (𝓡 1) x →L[ℝ] Bundle.Trivial Q ℝ x)))
```

- `wp-nearby-lagrangian-conjecture.R1.H2` is open. `OMA.R_wp_nearby_lagrangian_conjecture_R1.H2` [#1135417] ([pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/cbca7557de8ea4239ee3de83b0393f888fadec57/reductions/wp-nearby-lagrangian-conjecture.R1.lean#L168-L181))

```lean
∀ (n : ℕ), 2 ≤ n → ∀ (Q L : Type)
    [TopologicalSpace Q] [T2Space Q] [CompactSpace Q] [ConnectedSpace Q]
    [ChartedSpace (Model n) Q] [IsManifold (𝓡 n) ∞ Q]
    [TopologicalSpace L] [T2Space L] [CompactSpace L] [ConnectedSpace L]
    [ChartedSpace (Model n) L] [IsManifold (𝓡 n) ∞ L]
    (e : L → Cotangent n Q),
    range e ≠
      range (Bundle.zeroSection (DualModel n)
        (fun x : Q => TangentSpace (𝓡 n) x →L[ℝ] Bundle.Trivial Q ℝ x)) →
    IsExactLagrangian e →
      HamiltonianIsotopic (range e)
        (range (Bundle.zeroSection (DualModel n)
          (fun x : Q => TangentSpace (𝓡 n) x →L[ℝ] Bundle.Trivial Q ℝ x)))
```

## Useful lemmas

The selected route has no accepted leaf discharge.

## Attempts and obstacles

The failure queries returned no reports for the exact root or the displayed open leaves. [`wp-nearby-lagrangian-conjecture`](https://wiki.lefttosolve.com/api/failures?target=wp-nearby-lagrangian-conjecture) · [`wp-nearby-lagrangian-conjecture.R1.H1`](https://wiki.lefttosolve.com/api/failures?target=wp-nearby-lagrangian-conjecture.R1.H1) · [`wp-nearby-lagrangian-conjecture.R1.H2`](https://wiki.lefttosolve.com/api/failures?target=wp-nearby-lagrangian-conjecture.R1.H2)

**Unverified proof lead.** Start with the one-dimensional cotangent-bundle case and express exact Lagrangian embeddings in the local chart model. The n≥2 branch remains a general nearby-Lagrangian assertion; dimension-one topology does not provide the required higher-dimensional Hamiltonian isotopy.

### Verification

Checked 2026-12-10 UTC at wiki index `cbca7557de8ea4239ee3de83b0393f888fadec57` and upstream `main` `25c7c39350476f8ebf1d93d0aead22d5ac083934`. Compared the pinned declaration files by Git blob ID. The exact proof and reduction inventory checked for pending work was `proofs/wp-nearby-lagrangian-conjecture.R1.H1.lean`, `proofs/wp-nearby-lagrangian-conjecture.R1.H2.lean`, `proofs/wp-nearby-lagrangian-conjecture.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H1.R1.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H1.R2.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H1.R3.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H1.R4.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H2.R1.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H2.R2.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H2.R3.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.H2.R4.lean`, `reductions/wp-nearby-lagrangian-conjecture.R1.lean`, `reductions/wp-nearby-lagrangian-conjecture.R2.lean`, `reductions/wp-nearby-lagrangian-conjecture.R3.lean`, `reductions/wp-nearby-lagrangian-conjecture.R4.lean`, `statements/wp-nearby-lagrangian-conjecture.lean`. The query returned no matches.
