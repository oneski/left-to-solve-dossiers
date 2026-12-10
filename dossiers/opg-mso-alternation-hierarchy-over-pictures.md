## Summary

**Left to Solve ID** `opg-mso-alternation-hierarchy-over-pictures`. The conjecture asserts strictness of the monadic second-order quantifier alternation hierarchy on colored square pictures. [#1304744]

```lean
∀ k : ℕ, ∃ colors : ℕ, 0 < colors ∧ ∃ upper : SigmaSentence colors (k + 1), ∀ lower : SigmaSentence colors k, ∃ side : ℕ, 0 < side ∧ ∃ P : Picture side colors, ¬ (upper.Holds P ↔ lower.Holds P)
```

## Reduction tree

- `opg-mso-alternation-hierarchy-over-pictures.R1` derives the root from `H1` [#1131996] and `H2` [#1131997]. [#1131998]
- The accepted `OMA.solution` for `opg-mso-alternation-hierarchy-over-pictures.R1.H1` in `proofs/opg-mso-alternation-hierarchy-over-pictures.R1.H1.lean` has type `OMA.R_opg_mso_alternation_hierarchy_over_pictures_R1.H1`. [#1131996]

## Open hypotheses

- `opg-mso-alternation-hierarchy-over-pictures.R1.H2` [#1131997]

```lean
∀ k : ℕ, 2 ≤ k → ∃ colors : ℕ, 0 < colors ∧ ∃ upper : SigmaSentence colors (k + 1), ∀ lower : SigmaSentence colors k, ∃ side : ℕ, 0 < side ∧ ∃ P : Picture side colors, ¬ (upper.Holds P ↔ lower.Holds P)
```

## Useful lemmas

For the k≥2 leaf, seek a square-preserving translation of a higher-level sentence and its lower-level obstruction. Check the precise semantics of SigmaSentence and the dimensions of the separating picture. An argument producing arbitrary rectangles still needs a padding or restriction lemma preserving both sentences on square pictures. This is a proposed proof route. [#1131997]

## Attempts and obstacles

- Report `f91574138e1309a3520743f9` on `opg-mso-alternation-hierarchy-over-pictures`: The literature triage identified conflicting reports about hierarchy results for colored pictures. The proposed match still depends on whether the separation holds on square pictures with the indexed sentence semantics. [#1131997]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-mso-alternation-hierarchy-over-pictures.lean`, `proofs/opg-mso-alternation-hierarchy-over-pictures.R1.H2.lean`. No independent Lean build was run.
