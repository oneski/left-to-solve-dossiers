# Consistency of OCA with 2^ℵ₀ > ℵ₂ via an internal ZFC model on ℕ

**Left to Solve ID** `wp-is-oca-the-open-coloring-axiom-consistent-with-2-aleph-0-aleph-2`

There exists a binary membership relation E on ℕ such that (ℕ, E) is a model of ZFC where Todorcevic's Open Coloring Axiom holds and the internal continuum has cardinality strictly greater than the internal ℵ₂. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8558497d2b38e06aa2bb677315152456cd50dd7a/statements/wp-is-oca-the-open-coloring-axiom-consistent-with-2-aleph-0-aleph-2.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-is-oca-the-open-coloring-axiom-consistent-with-2-aleph-0-aleph-2)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `wp-is-oca-the-open-coloring-axiom-consistent-with-2-aleph-0-aleph-2` · [Lean declaration 1222283](https://wiki.lefttosolve.com/api/decl/1222283) (`OMA.S_wp_is_oca_the_open_coloring_axiom_consistent_with_2_aleph_0_aleph_2.main`).

```lean
∃ E : Membership, ModelsZFC E ∧ ModelsLargeContinuumOpenColoring E
```

## Proof lead

This asks for a countable ω-model of ZFC + OCA + 2^ℵ₀ > ℵ₂; consistency relative to an inaccessible (or large enough ground model) follows from Todorcevic's work and Moore's result that OCA is consistent with 2^ℵ₀ arbitrarily large, by iterated proper forcing of length ω₂ or larger. Lean cannot carry out forcing yet; the realistic path is to assume Con(ZFC + large cardinal) and build a countable model via Löwenheim–Skolem — but `main` has no consistency hypothesis, so it is unprovable in ZFC alone unless `ModelsZFC E` already embeds the relevant consistency assertion. Trap: `SatisfiesSeparation` and `SatisfiesReplacement` use `setLanguage.Formula`, so the model must satisfy full ZFC not just a fragment; the quantifier over all formulas is uniform. Note that `IsNextCardinal` and `IsOmega` are internal; a countable transitive model provides them via the Mostowski collapse. This is an unverified research lead.

## Verification

Checked 2026-12-08 against wiki index `8558497d2b38e06aa2bb677315152456cd50dd7a`. The wiki reported no existing dossier. Upstream revision `d99be8a3b5ab3290c57997f6f5548c7e7b83211e` has no file at `proofs/wp-is-oca-the-open-coloring-axiom-consistent-with-2-aleph-0-aleph-2.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/wp-is-oca-the-open-coloring-axiom-consistent-with-2-aleph-0-aleph-2)
