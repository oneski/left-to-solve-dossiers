# Artin's Conjecture on Primitive Roots — part ii power squarefreePart modeq one

**Left to Solve ID** `ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one`

Obtain the predicted Artin density for certain odd proper powers, via ERH and a conditional density theorem. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ArtinPrimitiveRootsConjecture.lean#L232) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one)

## Reduction and accepted work

The selected conditional route is [R1](https://github.com/lefttosolve2/open-math-agents/blob/b5e5328b95fd573da1ae6e0464c7d6c0395b071f/reductions/ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one.R1.lean). Each reduction derives its parent only after all of its inputs are proved; the route is not an unconditional proof.

No accepted sibling proof on this selected route was found in the pinned problem record and upstream proof snapshot. The reductions themselves supply conditional implications.

## Remaining Lean goal

- **`ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one.R1.H1`**: [declaration 801278](https://wiki.lefttosolve.com/api/decl/801278). The Extended Riemann Hypothesis (`ERH.extended_riemann_hypothesis`).

```lean
∀ (K : Type) [Field K] [NumberField K], ExtendedRiemannHypothesis K
```

- **`ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one.R1.H2`**: [declaration 801279](https://wiki.lefttosolve.com/api/decl/801279). Hooley's conditional Artin theorem
(`ArtinPrimitiveRootsConjecture.conditional_artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one`).

```lean
∀ (a m b : ℕ), a = b ^ m → (∀ u v, 1 < u → b ≠ v ^ u) → 1 < m → Odd m → b.squarefreePart ≡ 1 [MOD 4] → HooleyHypothesis a → (S a).HasDensity (ArtinConstant * powCorrectionFactor m * entanglementFactor b m) {p | p.Prime}
```

## Proof lead

H1 is the extended Riemann hypothesis for every number field and is a major unresolved input. For H2 formalize a conditional prime-splitting density argument under HooleyHypothesis, then evaluate the correction factors for odd m and squarefreePart b≡1 mod4. A conditional theorem would address H2 without resolving H1 or proving the root unconditionally. This is an unverified research lead. No new computation or Lean check was run for this dossier.

## Verification

Checked 2026-12-07 against wiki index `b5e5328b95fd573da1ae6e0464c7d6c0395b071f`. The problem record remains open and the wiki dossier endpoint reported no dossier. Upstream `main` snapshot `1e99b5a3aec37484f26b0f846707cc3bc7f14151` was checked for these exact absent proof paths: `proofs/ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one.lean`, `proofs/ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one.R1.H1.lean`, `proofs/ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one.R1.H2.lean`. Accepted links above were checked against that proof-tree snapshot. The pinned declaration records supply goal evidence where full Lean source was not downloaded. Pending submissions and desk availability were not checked. [Frontier](https://wiki.lefttosolve.com/api/frontier/ArtinPrimitiveRootsConjecture.artin_primitive_roots.variants.part_ii_power_squarefreePart_modeq_one)
