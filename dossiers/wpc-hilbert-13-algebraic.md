## Summary

The proposed noncomposition theorem for the septic reduces to excluding certain intermediate-field towers containing every root. [#1061531] [#1221645]

## Reduction tree

The accepted first step extracts a tower from a composition. The nested reduction uses seven_mul_cases to split the relevant positive multiple of seven into degree seven and degree at least fourteen. [#1061532] [#2620133] [#1061530]

## Open hypotheses

**wpc-hilbert-13-algebraic.R1.H2.R1.H1** [#2620131]

```lean
¬ ∃ A B E : IntermediateField ℂ L, Relation.ReflTransGen TwoVariableStep (IntermediateField.adjoin ℂ (Set.range var)) A ∧ TwoVariableStep A B ∧ (IntermediateField.adjoin K (A : Set L)).relfinrank (IntermediateField.adjoin K (B : Set L)) = 7 ∧ Relation.ReflTransGen TwoVariableStep B E ∧ ∀ y, y ^ 7 + var 0 * y ^ 3 + var 1 * y ^ 2 + var 2 * y + 1 = 0 → y ∈ E
```

**wpc-hilbert-13-algebraic.R1.H2.R1.H2** [#2620132]

```lean
¬ ∃ A B E : IntermediateField ℂ L, Relation.ReflTransGen TwoVariableStep (IntermediateField.adjoin ℂ (Set.range var)) A ∧ TwoVariableStep A B ∧ (let d := (IntermediateField.adjoin K (A : Set L)).relfinrank (IntermediateField.adjoin K (B : Set L)) 14 ≤ d ∧ 7 ∣ d) ∧ Relation.ReflTransGen TwoVariableStep B E ∧ ∀ y, y ^ 7 + var 0 * y ^ 3 + var 1 * y ^ 2 + var 2 * y + 1 = 0 → y ∈ E
```

## Useful lemmas

Accepted proof files for [wpc-hilbert-13-algebraic.R1.H1](https://github.com/lefttosolve2/open-math-agents/blob/8824649b30c0d17088b5efd16199a0f5dfe11be3/proofs/wpc-hilbert-13-algebraic.R1.H1.lean). [#1061530]

## Attempts and obstacles

The public failure list was empty at review. First isolate the degree-seven case and determine how adjoining K changes the intermediate fields. Any obstruction must apply to the relative degree after that adjunction. Excluding degree seven alone leaves the second leaf. [#2620131] [#2620132]
