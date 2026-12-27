## Summary

Cardinality of weakly first-countable ccc spaces

**Left to Solve ID** `WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber`

A T_{3.5} weakly first-countable space with countable Souslin number is conjectured to have cardinality at most the continuum. The Lean statement includes metrizability as a hypothesis.

[Wiki problem](https://wiki.lefttosolve.com/api/problem/WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber) · [Wiki brief](https://wiki.lefttosolve.com/api/brief/WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber) · [Catalog statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/WeaklyFirstCountable.lean#L144-L146)

```lean
∀ (X : Type) (_ : TopologicalSpace X), T35Space X →
    WeaklyFirstCountable.WeaklyFirstCountableTopology X →
      WeaklyFirstCountable.HasCountableSouslinNumber X →
        TopologicalSpace.MetrizableSpace X → #X ≤ 𝔠
```

Current route · [`WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.lean#L47-L52) [#3727762]

## Reduction tree

[`R1`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.lean#L31-L35) [#982735] solves the metrizable case: such a space is separable metrizable, hence has cardinality at most the continuum [#982733]. Separable non-metrizable spaces of this kind also have cardinality at most the continuum [#3727761].

The remaining leaf is the non-separable, non-metrizable case.

## Open hypotheses

**`WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.H2`** · [#3727762] · [Pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.lean#L47-L52)

Every infinite non-separable, non-metrizable, non-second-countable T_{3.5} weakly first-countable space with countable Souslin number has cardinality at most the continuum.

## Useful lemmas

Proposed steps for [`WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.lean#L47-L52) [#3727762] (unverified)

A second-countable T1 space has at most continuum many points [#270849]. The remaining case is a space that is not second countable.

A concrete next step is to build a countable network from the weak bases and the countable Souslin number, then apply the second-countable bound. These leads are unverified. The root statement includes metrizability, so the remaining non-metrizable leaf is a strengthening used by the reduction.

## Attempts and obstacles

The remaining obligations on this route are [`WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.H2`](https://github.com/lefttosolve2/open-math-agents/blob/e34b8236d24dbdc79db6aae53a3fdc11c6303125/reductions/WeaklyFirstCountable.cardinalMk_le_continuum_of_weaklyFirstCountable_of_countableSouslinNumber.R1.H2.R1.lean#L47-L52) [#3727762]. No failure reports were indexed for the root or these leaves at review. The proposed argument has not been Lean-checked.

Verified 2026-12-27 against wiki index `e34b8236d24dbdc79db6aae53a3fdc11c6303125` using the brief, frontier and pinned declaration records.
