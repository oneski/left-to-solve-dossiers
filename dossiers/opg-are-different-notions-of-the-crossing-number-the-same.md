## Summary

**Left to Solve ID** `opg-are-different-notions-of-the-crossing-number-the-same`. The root asks whether crossing number and pair crossing number agree. [#1304013]

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V), cr G = pcr G
```

## Reduction tree

- `opg-are-different-notions-of-the-crossing-number-the-same.R1` derives the root from `H1` [#1130406] and `H2` [#1130407]. [#1130408]
- The accepted `OMA.solution` for `opg-are-different-notions-of-the-crossing-number-the-same.R1.H1` in `proofs/opg-are-different-notions-of-the-crossing-number-the-same.R1.H1.lean` has type `OMA.R_opg_are_different_notions_of_the_crossing_number_the_same_R1.H1`. [#1130406] [#873061]

## Open hypotheses

- `opg-are-different-notions-of-the-crossing-number-the-same.R1.H2` [#1130407]

```lean
∀ (V : Type) [Fintype V] (G : SimpleGraph V), 0 < pcr G → cr G ≤ pcr G
```

## Useful lemmas

For the positive pair-crossing branch, seek a normalization that removes repeated intersections between the same pair of edges without increasing the total number of crossings or creating new crossing pairs. Verify properness and preserve the vertex placement constraints of the indexed drawing definition. This is a proposed proof route. [#1130407]

## Attempts and obstacles

- Report `dc24c602cd4f6448efb07a54` on `opg-are-different-notions-of-the-crossing-number-the-same`: The triage separated the accepted zero case from the positive pair-crossing inequality. It did not find a drawing surgery controlling repeated intersections. [#1130407]

Checked 2026-12-10 against wiki index `cfa750bce968b6cda228a86a84b8e414d77839a1` and upstream main `bf6001ed4897f9780f831c32e28784894ec10787`. Compared the hash-verified tracked sources and checked these absent proof paths: `proofs/opg-are-different-notions-of-the-crossing-number-the-same.lean`, `proofs/opg-are-different-notions-of-the-crossing-number-the-same.R1.H2.lean`. No independent Lean build was run. Open PR #240037 was checked by exact path and declaration. The proposed reduction targets R1.H1, which is already discharged. The open R1.H2 inequality still stands.
