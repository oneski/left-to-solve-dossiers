# UP has no complete language

**Left to Solve ID** `PudlakFiniteDomain.up_no_complete_language`

## Summary

The target excludes a language in UP to which every UP language is many-one reducible in the formalized encoding.

[Catalog declaration](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PudlakFiniteDomainConjectures.lean#L162) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PudlakFiniteDomain.up_no_complete_language)

```lean
theorem up_no_complete_language : ¬∃ L : DecisionProblem, IsCompleteFor UP L
```

## Reduction tree

- `PudlakFiniteDomain.up_no_complete_language.R1` [derives](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PudlakFiniteDomain.up_no_complete_language.R1.lean#L31-L35) [#979642] `PudlakFiniteDomain.up_no_complete_language` from `H1`, `H2`.
  - [Accepted proof](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/proofs/PudlakFiniteDomain.up_no_complete_language.R1.H1.lean#L2886-L2887) [#259233] supplies `PudlakFiniteDomain.up_no_complete_language.R1.H1`.

## Open hypotheses

- `PudlakFiniteDomain.up_no_complete_language.R1.H2` · [Exact Lean declaration](https://github.com/lefttosolve2/open-math-agents/blob/c985be9ea169f4d23fe7d3dca52f46515f7f3e44/reductions/PudlakFiniteDomain.up_no_complete_language.R1.lean#L27-L29) [#979641]

```lean
¬∃ L ∈ PudlakFiniteDomain.UP,
    PudlakFiniteDomain.UP = { A | PudlakFiniteDomain.ManyOneReducible A L }
```

## Useful lemmas

The pinned route gives the checked local lemmas and their import context.

## Attempts and obstacles

- `PudlakFiniteDomain.up_no_complete_language`, report [`a1f22e9420877279b34f4d29`](https://wiki.lefttosolve.com/api/failures?target=PudlakFiniteDomain.up_no_complete_language). Strategy. R1 on main Breaks at. Work on R1.H1/H2 Salvage. R1 kernel-accepted (#865024)

### Proof lead

`PudlakFiniteDomain.up_no_complete_language.R1.H2`. Unfold the reduction direction in ManyOneReducible and derive the exact completeness condition on L from the displayed set equality. A contradiction must cover every L in this specific UP class, including the encoding restrictions.

### Source checks

Verified 2026-12-09 against wiki index `c985be9ea169f4d23fe7d3dca52f46515f7f3e44` and [upstream proof tree](https://github.com/lefttosolve2/open-math-agents/tree/5e76f118c5f710bc6975b7fa95fb9c6c8157e19e/proofs), revision `5e76f118c5f710bc6975b7fa95fb9c6c8157e19e`. Exact proof paths checked: `proofs/PudlakFiniteDomain.up_no_complete_language.R1.H2.lean`, `proofs/PudlakFiniteDomain.up_no_complete_language.lean`.
