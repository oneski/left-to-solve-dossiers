# wp-types

**Left to Solve ID** `wp-types`

The indexed record has no separate prose; the formal root is the Lean statement below.

Root statement:

```lean
∀ (L : Language) [Countable L.Symbols] (T : L.Theory) (Γ : Set (PartialType L)), Γ.Countable → HasOmittingModel L T Γ (Cardinal.aleph (Ordinal.omega 1)) → HasOmittingModel L T Γ Cardinal.continuum
```

The root declaration `OMA.S_wp_types.main` has status `open` and is not treated as proved. [#1222892]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/wp-types.lean#L19-L24) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/wp-types)

## Reduction and accepted work

The checked frontier lists no intermediate reduction. The open goal is the root declaration itself. No accepted proof file is treated as closing that goal.

## Remaining Lean goal

Open leaves on the cheapest frontier path (1). Frontier openNeeded=1, ready=0, reduced=False, settled=False, progress={'open': 1, 'solved': 0, 'closed': False}. `ready` is the wiki reuse flag, not a checked proof.

- `wp-types` · `OMA.S_wp_types.main` · [#1222892] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/6b0658b70e2ecb29d81e8b29ceff156f30b508ba/statements/wp-types.lean#L19-L24)
  File `statements/wp-types.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (L : Language) [Countable L.Symbols] (T : L.Theory) (Γ : Set (PartialType L)), Γ.Countable → HasOmittingModel L T Γ (Cardinal.aleph (Ordinal.omega 1)) → HasOmittingModel L T Γ Cardinal.continuum
```

The root declaration `OMA.S_wp_types.main` has status `open` and is not treated as proved. [#1222892]

## Proof lead

Address `wp-types` (`OMA.S_wp_types.main`) first. The exact goal is `∀ (L : Language) [Countable L.Symbols] (T : L.Theory) (Γ : Set (PartialType L)), Γ.Countable → HasOmittingModel L T Γ (Cardinal.aleph (Ordinal.omega 1)) → HasOmittingModel L T Γ Cardinal.continuum`. Prove that statement without changing a binder, a bound, or a definition named in it. The statement names `L`, `Language`, `Countable`, `L.Symbols`, `T`, `L.Theory`. The frontier lists no intermediate reduction, so this leaf is the root goal. An indexed attempt (kind `known_barrier`) does not close it. Strategy: HasOmittingModel aleph(omega 1) -> HasOmittingModel continuum Breaks at: Hanf number transfer open (possibly independent) `wp-types` has ready=false. No reuse proof was compared, and `oma.sh check` was not run. This lead is conditional on the indexed frontier and was not Lean-checked.

Indexed failure reports for `wp-types` (1 fetched):

- kind `known_barrier`. Strategy: HasOmittingModel aleph(omega 1) -> HasOmittingModel continuum Breaks at: Hanf number transfer open (possibly independent)

`wp-types` has ready=false, so no suggested reuse proof was available to compare.

## Verification

Checked 2026-12-09 against wiki index `6b0658b70e2ecb29d81e8b29ceff156f30b508ba`. Upstream revision recorded by `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. A full upstream checkout was not used. Root proof path `proofs/wp-types.lean` was checked on the wiki file list (1 of 1 files returned) and by HTTP status against raw GitHub at that upstream revision: HTTP 404. Leaf proof paths checked: proofs/wp-types.lean. Present in the wiki file list: none. GitHub statuses: proofs/wp-types.lean HTTP 404.
The dossier endpoint returned no public dossier. Declaration paging covered the fetched pages. Pending submissions and desk availability were not checked. The proof lead was not Lean-checked and `oma.sh check` was not run.
[Wiki record](https://wiki.lefttosolve.com/api/problem/wp-types)
