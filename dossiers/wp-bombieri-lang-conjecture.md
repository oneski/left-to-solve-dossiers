# The weak Bombieri–Lang conjecture over number fields

**Left to Solve ID** `wp-bombieri-lang-conjecture`

Rational points on a geometrically integral variety of general type over a number field should not be Zariski dense. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/wp-bombieri-lang-conjecture.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-bombieri-lang-conjecture)

## Reduction and accepted work

This is a statement-only root: the indexed record has no reduction or accepted proof file.

No accepted proof file is listed on this selected route; the open inputs remain obligations.

## Remaining Lean goal

- **`wp-bombieri-lang-conjecture`** — [declaration 1179047](https://wiki.lefttosolve.com/api/decl/1179047). Pinned context: [statements/wp-bombieri-lang-conjecture.lean](https://github.com/lefttosolve2/open-math-agents/blob/11f4e7370d10c88084285a0edf6fa6345e013807/statements/wp-bombieri-lang-conjecture.lean).

```lean
∀ (K : Type u) [Field K] [NumberField K] (X : Scheme.{u}) (s : X ⟶ Spec (.of K)) [GeometricallyIntegral s] [IsSeparated s] [LocallyOfFiniteType s] [QuasiCompact s], ofGeneralType K s → ¬ Dense (rationalPoints K s)
```

## Proof lead

First match ofGeneralType and rationalPoints with their scheme-theoretic definitions and test the bridge on curves. A curve theorem is only a special case: the goal quantifies over arbitrary dimensions and number fields. A general height or non-density theorem remains the substantive missing ingredient. This is an unverified research lead. No numerical range was tested or Lean checked for this dossier, and no reuse proof is proposed.

## Verification

Checked 2026-12-07 against wiki index `11f4e7370d10c88084285a0edf6fa6345e013807`. The problem and dossier endpoints were downloaded; the wiki reported no dossier and an open problem. The upstream `main` proof-tree snapshot at `17b53fc6e6af43569512a7bbb03f2e8452a7e810` has no file at `proofs/wp-bombieri-lang-conjecture.lean`, `proofs/wp-bombieri-lang-conjecture.lean`. Accepted paths above were checked against that snapshot. Evidence for declarations is the pinned wiki problem record and its declaration records; full Lean sources were not downloaded or compiled. Pending submissions and desk availability were not checked.
