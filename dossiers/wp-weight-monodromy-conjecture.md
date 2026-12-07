# wp-weight-monodromy-conjecture

**Left to Solve ID** `wp-weight-monodromy-conjecture`

Geometric Galois representations should have pure monodromy in both field characteristics. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/statements/wp-weight-monodromy-conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-weight-monodromy-conjecture)

## Reduction and accepted work

The linked reduction route is conditional: its hypotheses below must all be proved to close this branch. The splits and auxiliary estimates do not by themselves establish the root. [R1](https://github.com/lefttosolve2/open-math-agents/blob/5f302851fdad06232e043f894cce5cc07b09bb80/reductions/wp-weight-monodromy-conjecture.R1.lean)

The selected route lists its open inputs below.


Indexed proved helpers in these reductions include [OMA.R_wp_weight_monodromy_conjecture_R1.hasPureMonodromy_zero](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-weight-monodromy-conjecture.R1.lean#L101-L150), with statement `{K : Type} [NormedField K] (D : LocalData K) (ℓ i : ℕ) [Fact ℓ.Prime] (ρ : Galois K →* (Coordinates ℓ 0 ≃ₗ[ℚ_[ℓ]] Coordinates ℓ 0)) : HasPureMonodromy D ℓ i 0 ρ`; [OMA.R_wp_weight_monodromy_conjecture_R1.extendedNorm_pow](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/wp-weight-monodromy-conjecture.R1.lean#L52-L57), with statement `{K : Type} [NormedField K] (D : LocalData K) (x : AlgebraicClosure K) (n : ℕ) : D.extendedNorm (x ^ n) = D.extendedNorm x ^ n`. These establish only their displayed auxiliary facts.

## Remaining Lean goal

- `wp-weight-monodromy-conjecture.R1.H1` · [Lean declaration 1023679](https://wiki.lefttosolve.com/api/decl/1023679).

```lean
∀ (K : Type) [NormedField K] [CompleteSpace K] (D : LocalData K), CharP K D.p → ‖(D.p : K)‖ < 1 → ‖((D.p ^ D.exponent : ℕ) : K)‖ < 1 → ∀ (X : Scheme.{0}) (f : X ⟶ FieldSpec K), Smooth f → IsProper f → ∀ (ℓ i : ℕ) [Fact ℓ.Prime], ℓ ≠ D.p → (∀ ρ : Galois K →* (Coordinates ℓ 0 ≃ₗ[ℚ_[ℓ]] Coordinates ℓ 0), HasPureMonodromy D ℓ i 0 ρ) → HasGeometricPureMonodromy D f ℓ i
```
- `wp-weight-monodromy-conjecture.R1.H2` · [Lean declaration 1023680](https://wiki.lefttosolve.com/api/decl/1023680).

```lean
∀ (K : Type) [NormedField K] [CompleteSpace K] (D : LocalData K), CharZero K → ‖(D.p : K)‖ < 1 → ‖((D.p ^ D.exponent : ℕ) : K)‖ < 1 → ∀ (X : Scheme.{0}) (f : X ⟶ FieldSpec K), Smooth f → IsProper f → ∀ (ℓ i : ℕ) [Fact ℓ.Prime], ℓ ≠ D.p → (∀ ρ : Galois K →* (Coordinates ℓ 0 ≃ₗ[ℚ_[ℓ]] Coordinates ℓ 0), HasPureMonodromy D ℓ i 0 ρ) → HasGeometricPureMonodromy D f ℓ i
```

## Proof lead

First inspect LocalData, Coordinates and HasGeometricPureMonodromy to identify the cohomology representation and normalization of weights. H1 is equal-characteristic and H2 mixed-characteristic. A bridge from a geometric weight theorem must preserve the residue characteristic, Frobenius convention and monodromy filtration; the dimension-zero premise alone does not give higher-dimensional purity. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `5f302851fdad06232e043f894cce5cc07b09bb80`. The wiki reported no existing dossier. Upstream revision `d7700836f6df0023beff5a609bf4f23ca80e080d` has no file at `proofs/wp-weight-monodromy-conjecture.lean`, `proofs/wp-weight-monodromy-conjecture.R1.H1.lean`, `proofs/wp-weight-monodromy-conjecture.R1.H2.lean`. The checks cover the indexed declarations and exact proof paths in the supplied upstream tree; no independent fetch of upstream main was made. No Lean computation or `oma.sh check` was run. Pending submissions and desk availability were not checked. Full leaf sources were not fetched; the linked wiki declaration records are the evidence used. [Frontier](https://wiki.lefttosolve.com/api/frontier/wp-weight-monodromy-conjecture)
