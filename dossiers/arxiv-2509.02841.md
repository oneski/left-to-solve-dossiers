# Strong-tableau lower bound for chromatic-symmetric-function elementary coefficients ((3+1)-free)

**Left to Solve ID** `arxiv-2509.02841`

For every finite (3+1)-free poset `V`, the chromatic symmetric function expands in elementary symmetric polynomials with coefficients bounded below by the number of `strong tableaux` on the shape associated to the partition. [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/db8e14c76273a10ba83031a530acc7013d906632/statements/arxiv-2509.02841.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2509.02841)

## Reduction and accepted work

The checked wiki record contains the root statement and no reduction or accepted proof file. The open goal is the root declaration itself.

## Remaining Lean goal

- `arxiv-2509.02841` · [Lean declaration 1044727](https://wiki.lefttosolve.com/api/decl/1044727) (`OMA.S_arxiv_2509_02841.main`).

```lean
∀ (V : Type) [PartialOrder V] [Fintype V], IsThreePlusOneFree V → ∃ c : (Fintype.card V).Partition → ℤ, chromaticPolynomial V = ∑ μ, MvPolynomial.C (c μ) * MvPolynomial.esymmPart _ ℤ μ ∧ ∀ μ, (Nat.card {T : Cells μ ≃ V // IsStrong T} : ℤ) ≤ c μ
```

## Proof lead

This is the Stanley–Stembridge e-positivity direction strengthened by Guay-Paquet/Abreu–Nigro-type tableaux; the full statement with the strong-tableau lower bound is a recent conjecture (Dahlberg et al., Conjecture 1.3 of 2509.02841). For Lean, the first supporting lemma is Stanley's symmetric-function formula `X_G = Σ_μ c_μ e_μ`, which would need `Mathlib`'s nascent symmetric-function API plus a (3+1)-free-specific derivation. The real content is `Nat.card {strong tableau} ≤ c_μ`. Traps: `chromaticPolynomial` here is built with `MvPolynomial`, summed over colorings by elements of `Fin (Fintype.card V)` not integers — careful, this is a proper polynomial representation, not an evaluation. `IsStrong` has three clauses: column increase, row non-descent, and a matching between consecutive columns via incomparable pairs — formalizing even the base cases (one-column shapes) requires the bijection framework. This is an unverified research lead.

## Verification

Checked 2026-12-07 against wiki index `db8e14c76273a10ba83031a530acc7013d906632`. The wiki reported no existing dossier. Upstream revision `d3b1933a9c2d34036bcfd130ce02211b57c31ed1` has no file at `proofs/arxiv-2509.02841.lean`. The checks cover the indexed declarations and exact proof paths. The proposed lead was not Lean-checked. Pending submissions and desk availability were not checked. [Wiki record](https://wiki.lefttosolve.com/api/problem/arxiv-2509.02841)
