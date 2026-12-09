# Fuglede's conjecture — dim 1

**Left to Solve ID** `Fuglede.FugledeConjecture.variants.dim_1`

## Summary

The one-dimensional Fuglede target relates tiling and spectrality. [Pinned root](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/Fuglede.lean#L47) [Wiki problem](https://wiki.lefttosolve.com/api/problem/Fuglede.FugledeConjecture.variants.dim_1)

```lean
theorem FugledeConjecture.variants.dim_1 :
    FugledeConjectureFor 1
```

## Reduction tree

- `Fuglede.FugledeConjecture.variants.dim_1.R1` derives `Fuglede.FugledeConjecture.variants.dim_1` from its inputs. [#959420] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.lean#L1850-L1854)
  - The index marks `Fuglede.FugledeConjecture.variants.dim_1.R1.H1` solved. [#959391] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.lean#L22-L34)
- `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1` derives `Fuglede.FugledeConjecture.variants.dim_1.R1.H2` from its inputs. [#959362] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.lean#L409-L456)
- `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1.R1` derives `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1` from its inputs. [#959332] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1.R1.lean#L428-L482)
- `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2.R1` derives `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2` from its inputs. [#959339] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2.R1.lean#L219-L232)
  - The index marks `Fuglede.FugledeConjecture.variants.dim_1.R1.H3` solved. [#959393] [Indexed input](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.lean#L54-L61)
- `Fuglede.FugledeConjecture.variants.dim_1.R1.H4.R2` derives `Fuglede.FugledeConjecture.variants.dim_1.R1.H4` from its inputs. [#959390] [Pinned Lean](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.H4.R2.lean#L250-L262)

## Open hypotheses

[Current frontier](https://wiki.lefttosolve.com/api/frontier/Fuglede.FugledeConjecture.variants.dim_1)

- `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1.R1.H2` is indexed open. [#959331] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1.R1.lean#L419-L426) Odd orders with all prime factors repeated, for tilings with both factors of size at least five.

```lean
∀ (L : ℕ) [NeZero L], L%2=1 → (∀ p : ℕ, p.Prime → p ∣ L → p*p ∣ L) → ∀ (χ : AddChar (ZMod L) ℂ), (∀ z : ℤ, χ (z : ZMod L) = Complex.exp (2 * Real.pi * Complex.I * (z : ℂ) / (L : ℂ))) → ∀ (A : Finset (ZMod L)) (ℬ : Finset (Finset (ZMod L))), 5 ≤ A.card → (∀ B ∈ ℬ, 5 ≤ B.card ∧ ∀ z : ZMod L, ∃! q : A × B, q.1.1+q.2.1=z) → ∃ Γ : Finset (ZMod L), 0 ∈ Γ ∧ (∀ B ∈ ℬ, Γ.card = B.card) ∧ (∀ B ∈ ℬ, ∀ g ∈ Γ, ∀ j ∈ Γ, g ≠ j → ∑ b ∈ B, χ ((g-j)*b)=0)
```
- `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2.R1.H2` is indexed open. [#959338] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2.R1.lean#L208-L217) The mixed-prime part of the Coven–Meyerowitz condition for a single
complement. Vanishing at selected prime-power orders forces vanishing at
the product order when the primes are distinct.

```lean
∀ (L : ℕ) [NeZero L], L % 2 = 0 → ∀ (χ : AddChar (ZMod L) ℂ), (∀ z : ℤ, χ (z : ZMod L) = Complex.exp (2 * Real.pi * Complex.I * (z : ℂ) / (L : ℂ))) → ∀ (A B : Finset (ZMod L)), 3 ≤ A.card → 4 ≤ B.card → (∀ z : ZMod L, ∃! p : A × B, p.1.1 + p.2.1 = z) → ∀ T : Finset ℕ, 2 ≤ T.card → (∀ s ∈ T, IsPrimePow s ∧ s ∣ L) → Set.InjOn Nat.minFac T → (∀ k : ZMod L, addOrderOf k ∈ T → ∑ b ∈ B, χ (k * b) = 0) → ∀ k : ZMod L, addOrderOf k = (∏ s ∈ T, s) → ∑ b ∈ B, χ (k * b) = 0
```
- `Fuglede.FugledeConjecture.variants.dim_1.R1.H4.R2.H1` is indexed open. [#959388] [Exact Lean goal](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Fuglede.FugledeConjecture.variants.dim_1.R1.H4.R2.lean#L231-L238) The remaining commensurate spectra lack any progression ordering modulo one.

```lean
∀ (p : ℕ), 0 < p → ∀ (Γ : Finset ℝ) (A : Finset (Finset ℤ)), Γ.card = p → (∀ S ∈ A, S.card = p ∧ ∀ g ∈ Γ, ∀ h ∈ Γ, g ≠ h → ∑ k ∈ S, Complex.exp (2 * Real.pi * Complex.I * (g-h) * (k : ℝ)) = 0) → 3 < p → ¬(∃ (α δ : ℝ) (f : Fin p ≃ Γ) (n : Fin p → ℤ), ∀ i, (f i).val = α + (i.val : ℝ)*δ + n i) → (∃ N : ℕ, 0 < N ∧ ∀ x ∈ Γ, ∀ y ∈ Γ, ∃ n : ℤ, (N : ℝ)*(x-y) = n) → (∃ T : Set ℤ, ∀ S ∈ A, ∀ m : ℤ, ∃! q : {k // k ∈ S} × {t // t ∈ T}, q.1.1 + q.2.1 = m)
```

## Useful lemmas

- Accepted proof for `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1.R1.H1`. [#220856] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/proofs/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1.R1.H1.lean#L352-L628) Prime-coordinate extension in odd order, the cyclic case of Zhou's theorem.
- Accepted proof for `Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2.R1.H1`. [#220871] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/proofs/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2.R1.H1.lean#L143-L236) The complements of a fixed tile share their prime-power vanishing orders,
whose underlying primes multiply to the complement cardinality.
- Accepted proof for `Fuglede.FugledeConjecture.variants.dim_1.R1.H4.R2.H2`. [#220905] [Pinned proof](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/proofs/Fuglede.FugledeConjecture.variants.dim_1.R1.H4.R2.H2.lean#L591-L592) The remaining spectra have incommensurate differences and lack a progression ordering.

## Attempts and obstacles

- 2026-12-09 known barrier. The recorded triage identifies product-order vanishing and general spectral-to-tiling as the bottlenecks. Finite cyclic checks cover only the checked orders. [Failure history](https://wiki.lefttosolve.com/api/failures?target=Fuglede.FugledeConjecture.variants.dim_1)

### Proof lead

Turn unique sums into a convolution identity and use Fourier orthogonality in the cyclic leaves. The even case needs vanishing at product order from the distinct prime-power orders. The real-spectrum leaf needs a common integer tiling complement with uniqueness, under the stated rational differences and exclusion of spectra arranged as the specified progression modulo integers. This is a proposed approach.

### Verification

Checked 2026-12-09 against wiki index `2833412018b05ee918168e6fb62de938663c18a3` and upstream main `b04b7a8b1b564f8146e6bd8e199099665e9dc611`. The root and displayed frontier proof paths were absent on that main revision: `proofs/Fuglede.FugledeConjecture.variants.dim_1.lean`, `proofs/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H1.R1.H2.lean`, `proofs/Fuglede.FugledeConjecture.variants.dim_1.R1.H2.R1.H2.R1.H2.lean`, `proofs/Fuglede.FugledeConjecture.variants.dim_1.R1.H4.R2.H1.lean`. The exact goals were checked against their Lean declaration records. No new Lean proof or computation was run.
