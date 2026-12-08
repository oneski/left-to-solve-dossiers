# Reinhardt cardinals

**Left to Solve ID** `wp-reinhardt-cardinals`

## Summary

The root asserts existence of a countable ZF model with a nontrivial elementary self-embedding and the schemes in the expanded language. This describes the formal target, not an accepted proof. See the [wiki problem](https://wiki.lefttosolve.com/problem/wp-reinhardt-cardinals) and [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb/statements/wp-reinhardt-cardinals.lean#L136-L138).

## Reduction tree

The current problem index contains only `statements/wp-reinhardt-cardinals.lean`, with one public open theorem and no indexed reduction or accepted proof. The route is therefore the root `wp-reinhardt-cardinals` itself [#1220252]; there are no distinct reduced leaves or accepted intermediate claims on this indexed route.

## Open hypotheses

The sole open node is `wp-reinhardt-cardinals`, declaration `OMA.S_wp_reinhardt_cardinals.main` [#1220252]. Its exact signature is:

```lean
∃ (E : Membership) (j : ℕ → ℕ), ModelsZFWithEmbedding E j ∧ IsElementaryEmbedding E j ∧ IsNontrivial j
```

This is an obligation to prove, not a usable lemma. The [declaration record](https://wiki.lefttosolve.com/api/decl/1220252) and pinned source specify its namespace and surrounding definitions.

## Useful lemmas

- `OMA.S_wp_reinhardt_cardinals.IsInductive` [#1220246]: definition with signature `(a : ℕ) : Prop`.
- `OMA.S_wp_reinhardt_cardinals.SatisfiesSeparation` [#1220247]: Separation for every formula of the language with `j`, with parameters.
- `OMA.S_wp_reinhardt_cardinals.SatisfiesCollection` [#1220248]: Collection for every formula of the language with `j`, with parameters.
- `OMA.S_wp_reinhardt_cardinals.ModelsZFWithEmbedding` [#1220249]: ZF without the axiom of choice, with Separation and Collection for all formulas
involving `j`: extensionality, empty set, pairing, union, power set, infinity,
foundation and the two schemes.
- `OMA.S_wp_reinhardt_cardinals.IsElementaryEmbedding` [#1220250]: `j` is an elementary embedding of the universe into itself: it preserves the truth
of every formula of the language of set theory (without `j`), with parameters.
- `OMA.S_wp_reinhardt_cardinals.IsNontrivial` [#1220251]: `j` is nontrivial: it is not the identity.

These are definitions, not proved auxiliary lemmas. Names are local to the namespace shown; no cross-problem `OMA.solution` match has been established.

**Unverified proof lead.** First formalize an exact theory-to-structure equivalence for ModelsZFWithEmbedding. Any consistency construction must retain Separation and Collection for formulas mentioning j. Removing those schemes or assuming choice changes the target, so this bridge is only preparation for the unresolved model construction.

## Attempts and obstacles

The read-only failure lookup returned no reported attempts for this problem. This is an empty report list, not evidence that the problem has never been attempted.

The proof lead above has not been implemented or compiled in Lean. No new numerical range was tested, no certificate was checked, and no the official Lean proof checker result is claimed. The missing bridge named in that lead is the obstacle to closing the exact root.

### Verification

Checked 2026-12-08 against wiki index commit `b56f7b7c224a079c0d7aa4a41e2985628bc5e8bb` (index build `2026-12-08T21:02:27.338Z`). Read-only problem, dossier and failure responses were inspected; the dossier endpoint reports no existing dossier. The declaration list is complete and the root remains indexed open.

Pinned upstream `main` revision: `8cd13c46b8e7a359dd0fcc51d7afb2a378f0f8b3`. The local bytes of `statements/wp-reinhardt-cardinals.lean` have Git blob SHA `4c21a27a12fb62f3de6537fb0dfd1a6136f15aee`, matching the entry in the nontruncated statement tree at that revision. The complete pinned proof tree was checked for `proofs/wp-reinhardt-cardinals.lean` and descendant `proofs/wp-reinhardt-cardinals.*` paths; none is present. The pinned reduction tree likewise has no root or descendant reduction path for this ID. This checks the indexed route and pinned repository state, not pending submissions or desk availability; neither was queried. No claim or submission was made.
