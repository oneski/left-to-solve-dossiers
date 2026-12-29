# Is inherent ambiguity decidable for bounded context-free languages?

**Left to Solve ID** `bounded-cfl-inherent-ambiguity-decidable`

Decide inherent ambiguity for grammars promised to generate bounded languages. [#4037303]

[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/statements/bounded-cfl-inherent-ambiguity-decidable.lean#L112-L119) · [Wiki problem](https://wiki.lefttosolve.com/problem/bounded-cfl-inherent-ambiguity-decidable)

## Reduction and accepted work

The frontier goes directly to [`OMA.S_bounded_cfl_inherent_ambiguity_decidable.main`](https://github.com/lefttosolve2/open-math-agents/blob/3e46e788e37ec2f1dc97639d9641e4924cf388c8/statements/bounded-cfl-inherent-ambiguity-decidable.lean#L112-L119) [#4037303]. The index lists no intervening reduction or accepted root proof.

## Remaining Lean goal

Open node `bounded-cfl-inherent-ambiguity-decidable` [#4037303]. The required statement is

```lean
∃ f : EncCFG → Bool, Computable f ∧ ∀ G : EncCFG, ValidCFG G → IsBoundedLang (language G) → (f G = true ↔ IsInherentlyAmbiguous G)
```

## Proof lead

Proposed approach (unverified). Investigate a representation by exponent tuples for a bounded expression. Distinct tuples can encode one word, so first construct a canonical cross-section before testing disjointness of linear pieces. The total computable function also needs a terminating branch outside the promise. [#4037303]

## Verification

2026-12-28 · Wiki index `3e46e788e37ec2f1dc97639d9641e4924cf388c8`. Compared the current brief, frontier, cited signatures and statuses with the pinned Lean files. No Lean replay.
