# Clemens's conjecture: finitely many rational curves of each degree on a generic smooth quintic threefold

**Left to Solve ID** `arxiv-2601.11813`

There is a countable family of proper projective-closed exceptional sets in the space of quintic forms such that off their union every nonzero quintic form defines a smooth quintic threefold on which the rational curves of each degree d ≥ 1 form a finite set. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2601.11813.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2601.11813)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2601.11813` · [Lean declaration 1045393](https://wiki.lefttosolve.com/api/decl/1045393) (`OMA.S_arxiv_2601_11813.main`).

```lean
∃ exceptional : ℕ → Set QuinticCoefficients, (∀ i, ProperProjectiveClosed (exceptional i)) ∧ ∀ a : QuinticCoefficients, a ≠ 0 → (∀ i, a ∉ exceptional i) → SmoothQuintic (quinticForm a) ∧ ∀ d : ℕ, 1 ≤ d → (RationalCurves d (quinticForm a)).Finite
```

## Proof lead

Clemens's conjecture (1986) is proved for d ≤ 11 (Katz, Johnsen–Kleiman, Cotterill, …) and open in general. A Lean formalization at research level is infeasible. First-tier Lean steps: (a) formalize smoothness of the generic quintic via the discriminant variety as one `ProperProjectiveClosed` exception; (b) formalize finiteness of lines (d = 1) on the generic quintic — this is a classical Hilbert-scheme dimension count (2875 lines, each isolated for generic quintic), the combinatorial part of which is Harris's degeneration argument. Mathlib has `MvPolynomial`, `IsHomogeneous`, projective schemes but not Hilbert schemes of curves. State unproved; the `exceptional` sequence lets you accumulate many conditions (smoothness, finite lines, finite conics, …). This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2601.11813.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2601.11813)
