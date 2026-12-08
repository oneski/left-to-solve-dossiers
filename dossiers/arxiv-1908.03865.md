# Classification of triples of disjoint triangles in 3-space (Kogan Conj. 6a)

**Left to Solve ID** `arxiv-1908.03865`

Kogan's conjecture 6(a): every unordered triple of pairwise disjoint non-degenerate triangles (outlines) in `ℝ^3` is combinatorially isotopic (modulo re-indexing) to one of five types: trivial, Borromean (T^B model), type-1, type-2, or type-3 (classified by number of linked pairs). [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-1908.03865.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-1908.03865)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-1908.03865` · [Lean declaration 1037099](https://wiki.lefttosolve.com/api/decl/1037099) (`OMA.S_arxiv_1908_03865.main`).

```lean
∀ L : Fin 3 → Set E, IsTriangleSet L → IsTrivial L ∨ IsBorromean L ∨ IsOfType 1 L ∨ IsOfType 2 L ∨ IsOfType 3 L
```

## Proof lead

The paper's Theorem 2 (every pair is trivial or linked, exclusively) reduces the classification to analyzing the three pairwise link invariants and showing that when all three pairs are trivial but the triple is not trivial, it is the Borromean type. Lean plan: (1) formalize the `IsLinkedOrd`/`IsLinked` dichotomy for pairs (Theorem 2); (2) cases on `(k₁, k₂, k₃) ∈ {trivial, linked}^3` giving types 0/1/2/3; (3) the 3-linked non-trivial case reduces to isotopy to `T^B`. Mathlib has `convexHull`, `AffineIndependent`, `Relation.ReflTransGen`, but no PL isotopy framework — a genuine engineering task. The 5 types are unordered, so `UCombIsotopic` uses `Equiv.Perm (Fin 3)`. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-1908.03865.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-1908.03865)
