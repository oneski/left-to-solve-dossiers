# Birch–Tate conjecture

**Left to Solve ID** `wp-birch-tate-conjecture`

## Summary

The stable Steinberg presentation and its center are described in Weibel,
The K-book, III.5.1–5.2.1. The Birch–Tate formula is VI.8.6.

[Wiki problem](https://wiki.lefttosolve.com/problem/wp-birch-tate-conjecture) · [Pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean).
The source description above is context from the statement, not a proof or an independently verified literature claim.

## Reduction tree

The checked problem response has one indexed file, `statements/wp-birch-tate-conjecture.lean`, and one public open theorem. The route is the root `wp-birch-tate-conjecture` itself; there is no indexed reduction or accepted proof in that response. No intermediate hypothesis is being silently assumed proved.

## Open hypotheses

The sole open node is `wp-birch-tate-conjecture`, declaration `OMA.S_wp_birch_tate_conjecture.main` [#1305386] ([pinned declaration](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean#L52-L56)). Its complete declaration header is:

```lean
theorem main : ∀ (F : Type*) [Field F] [NumberField F] [NumberField.IsTotallyReal F],
    ∃ (N : ℕ+) (z : ℂ), IsGreatest (cyclotomicLevels F) N ∧
      IsDedekindValueAtMinusOne F z ∧ Finite (KTwo (NumberField.RingOfIntegers F)) ∧
      (Nat.card (KTwo (NumberField.RingOfIntegers F)) : ℝ) = ‖((N : ℕ) : ℂ) * z‖
```

The names in this header are resolved in its pinned source context; the statement remains open. Any helper predicates below must retain that namespace and those definitions.

## Useful lemmas

- `OMA.S_wp_birch_tate_conjecture.Generator` [#1305380] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean#L18-L22)): `(R : Type*)`.
- `OMA.S_wp_birch_tate_conjecture.x` [#1305381] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean#L24-L25)): `{R : Type*} (i j : ℕ) (h : i ≠ j) (a : R) : FreeGroup (Generator R)`.
- `OMA.S_wp_birch_tate_conjecture.steinbergRelators` [#1305382] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean#L29-L36)): `(R : Type*) [Ring R] : Set (FreeGroup (Generator R))`.
- `OMA.S_wp_birch_tate_conjecture.KTwo` [#1305383] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean#L39-L39)): `(R : Type*) [Ring R]`.
- `OMA.S_wp_birch_tate_conjecture.cyclotomicLevels` [#1305384] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean#L43-L44)): `(F : Type*) [Field F] : Set ℕ+`.
- `OMA.S_wp_birch_tate_conjecture.IsDedekindValueAtMinusOne` [#1305385] ([pinned definition](https://github.com/lefttosolve2/open-math-agents/blob/55cdf5e46e607ff7f35c31900bf03ecd94a84717/statements/wp-birch-tate-conjecture.lean#L48-L50)): `(F : Type*) [Field F] [NumberField F] (z : ℂ) : Prop`.

These entries describe definitions, not accepted lemmas. No reuse proof was selected, downloaded, or checked; a matching name in another namespace would not establish this goal.

**Unverified proof lead.** Separate the maximal cyclotomic-level assertion, the zeta-value identification, and the finite KTwo cardinality formula. A comparison of this KTwo model with the arithmetic K-group in a Birch–Tate theorem is an essential missing bridge.

## Attempts and obstacles

The exact root failure-history query returned no reports.

### Verification

Checked 2026-12-10 UTC against wiki index `55cdf5e46e607ff7f35c31900bf03ecd94a84717` and upstream main `3c42523dc146e7e43bd56a91baecd89ee8a73c1e`. The exact pinned statement matches upstream and the previous pinned source by Git blob identity. The upstream tree contains no `proofs/wp-birch-tate-conjecture.lean` or root reduction. The pending query returned no matches for the following exact paths: `statements/wp-birch-tate-conjecture.lean`, `proofs/wp-birch-tate-conjecture.lean`, `reductions/wp-birch-tate-conjecture.R1.lean`, `reductions/wp-birch-tate-conjecture.R2.lean`, `reductions/wp-birch-tate-conjecture.R3.lean`, `reductions/wp-birch-tate-conjecture.R4.lean`.
