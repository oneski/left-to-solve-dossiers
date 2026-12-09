# Shelah's main gap conjecture (uncountable theories, AECs, ℵ₁-saturated models)

**Left to Solve ID** `wp-first-order-theories`

## Summary

The formal root requires three main-gap predicates universally, including the first-order uncountable-theory predicate for every signature, theory and cardinal. The Left to Solve index records an accepted root disproof. [Pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/wp-first-order-theories.lean#L336-L342) [#1221981] [Wiki problem](https://wiki.lefttosolve.com/p/wp-first-order-theories)

## Reduction tree

The indexed root certificate is `OMA.disproof` in `proofs/wp-first-order-theories.lean`. [Pinned Lean disproof](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/proofs/wp-first-order-theories.lean#L8-L13) [#824457] This direct certificate settles the root independently of the alternative reduction.

[Alternate R1 reduction](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/wp-first-order-theories.R1.lean)

## Open hypotheses

The live frontier lists zero remaining hypotheses for this root. [#824457]

## Useful lemmas

Specialize the first conjunct to the empty signature, empty theory, and target cardinal zero. The predicate would then imply that the cardinality of the empty theory is strictly below zero. The contradiction refutes the exact universal statement, and the argument concerns the omitted restrictions on its quantifiers. [#824457]

## Attempts and obstacles

The wiki returned no recorded failed attempts for this problem. [Failure history](https://wiki.lefttosolve.com/api/failures?target=wp-first-order-theories)

### Verification

Checked on 2026-12-09 against wiki index commit `2833412018b05ee918168e6fb62de938663c18a3` and upstream main `5f4875fc64527c55764bf81bf3989cddffb6ac46`. Checked `proofs/wp-first-order-theories.lean`, `reductions/wp-first-order-theories.R1.lean`. The accepted root disproof was read at the indexed revision and matched the upstream file byte for byte. Verification here used the accepted index and source, without a fresh Lean build.
