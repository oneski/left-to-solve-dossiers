# Braid index of exceptional Type 3 pretzel links (Diao–Ernst–Hetyei Conjecture 7.2)

**Left to Solve ID** `arxiv-2407.00238`

A conjecture about the braid index of an explicit family of oriented pretzel links constructed from a prescribed sequence of signed-crossing strips, formalized via polygonal link diagrams, Seifert smoothing and Yamada's characterization of braid index as the minimum Seifert-circle count over diagrams. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/8558497d2b38e06aa2bb677315152456cd50dd7a/statements/arxiv-2407.00238.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2407.00238)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2407.00238` · [Lean declaration 1071025](https://wiki.lefttosolve.com/api/decl/1071025) (`OMA.S_arxiv_2407_00238.main`).

```lean
(∀ (m : ℕ) (a : List ℕ), 1 < m → (∀ k ∈ a, 1 < k) → (∃ k ∈ a, k ≤ m) → AllBraidIndex (largerFamily m a) (2 + a.sum) ∧ AllBraidIndex (mirrorStrips (largerFamily m a)) (2 + a.sum)) ∧ (∀ a : List ℕ, (∀ k ∈ a, 2 ≤ k) → AllBraidIndex (exceptionalFamily a) (1 + (a ++ [2, 1]).sum) ∧ AllBraidIndex (mirrorStrips (exceptionalFamily a)) (1 + (a ++ [2, 1]).sum))
```

## Proof lead

This asks for a sharp lower and upper bound on the braid index of a specific family of pretzel links, in the exceptional Type 3 cases where generic formulas break down. The upper bound is constructive (exhibit a braid); the lower bound uses the Morton–Franks–Williams inequality (HOMFLY degree bound) or Yamada's inequality after producing an optimal diagram. Lean lead: the formalization layer (polygonal links, Seifert graphs via quotient of `StateVertex`, Yamada's `braidIndex`) is heavy — Mathlib lacks any knot-theoretic infrastructure, so the entire diagrammatic framework must be built. Then the specific pretzel computation reduces to a finite combinatorial check on the strip-order Sym_k action. Trap: `braidIndex` uses `sInf` over a set parametrized by diagrams `D j k`; the set is nonempty (every link has some diagram) and bounded below by 1, but proving `sInf = n` requires both a diagram with n Seifert circles and showing no diagram achieves fewer. `OrientedIsotopic` uses continuous ambient isotopy with a monotone-parameter condition — a careful encoding of oriented PL isotopy. This is an unverified research lead.

## Verification

Checked 2026-12-08 against wiki index `8558497d2b38e06aa2bb677315152456cd50dd7a`. The wiki reported no existing dossier. Upstream revision `d99be8a3b5ab3290c57997f6f5548c7e7b83211e` has no file at `proofs/arxiv-2407.00238.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2407.00238)
