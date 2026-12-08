# Zero-divisor conjecture for three specific finitely presented groups

**Left to Solve ID** `arxiv-2609.25016`

Claims that for every domain `R` and the three groups `G1, G2, G3` presented by Nielsen–Sølberg's relators `relatorsOne, relatorsTwo, relatorsThree`, the monoid algebra `MonoidAlgebra R Gi` is itself an integral domain. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2609.25016.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2609.25016)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2609.25016` · [Lean declaration 1047194](https://wiki.lefttosolve.com/api/decl/1047194) (`OMA.S_arxiv_2609_25016.main`).

```lean
∀ (R : Type u) [Ring R] [IsDomain R], IsDomain (MonoidAlgebra R G1) ∧ IsDomain (MonoidAlgebra R G2) ∧ IsDomain (MonoidAlgebra R G3)
```

## Proof lead

This is Kaplansky's zero-divisor conjecture restricted to the Nielsen–Sølberg presentations. The standard sufficient condition is that each `Gi` is torsion-free and left-orderable; `MonoidAlgebra R G` is then a domain whenever `R` is (Mathlib: `MonoidAlgebra.instDomain` for ordered groups is not yet there — needs a port of Malcev–Neumann's result or at least `UniqueProds G → NoZeroDivisors (MonoidAlgebra R G)`, which does exist as `MonoidAlgebra.instNoZeroDivisors` under `UniqueProds`). The route: prove each `Gi` has `UniqueProds` using a confluent rewriting system derived from the relator lists; `relatorsThree` (two relators of `FreeGroup Bool`) is the most tractable via small-cancellation `C(6)` analysis. Trap: `MonoidAlgebra R G` being a domain requires `R` nontrivial; for `IsDomain R` Mathlib bakes nontriviality in. These groups being torsion-free is itself open in Nielsen–Sølberg — conditional. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2609.25016.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2609.25016)
