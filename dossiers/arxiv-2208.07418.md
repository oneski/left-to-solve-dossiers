# Word maps on PSO(2r) are nonconstant for r ≥ 4

**Left to Solve ID** `arxiv-2208.07418`

For every r ≥ 4 and every word w in the free product PSO(2r) * F_d that is not an element of PSO(2r), the induced word map on PSO(2r)^d is nonconstant. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2208.07418.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2208.07418)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2208.07418` · [Lean declaration 1040385](https://wiki.lefttosolve.com/api/decl/1040385) (`OMA.S_arxiv_2208_07418.main`).

```lean
∀ (r d : ℕ), 4 ≤ r → ∀ w : Monoid.Coprod (PSO r) (FreeGroup (Fin d)), w ∉ Set.range (Monoid.Coprod.inl : PSO r →* Monoid.Coprod (PSO r) (FreeGroup (Fin d))) → ∃ x y : Fin d → PSO r, wordMap w x ≠ wordMap w y
```

## Proof lead

The paper settles types A_r, B_r, E_6, G_2 using density of word maps' images and semisimple conjugacy classes; the D_r case needs the analogous argument. Formal route: translate the free-product `Monoid.Coprod G (FreeGroup (Fin d))` presentation into an abstract word-map framework, then show the derivative of the word map at a generic tuple is nonzero using the Lie-algebra computation Klyachko style. Mathlib currently lacks `PSO` / `specialOrthogonalGroup` quotient manifold structure; a bridge lemma `wordMap_differentiable` must be added. The `w ∉ range(inl)` condition is essential—without it a constant word trivially fails. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2208.07418.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2208.07418)
