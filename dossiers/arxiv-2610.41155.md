# arxiv-2610.41155

**Left to Solve ID** `arxiv-2610.41155`

## Summary

The indexed record has no separate prose; the formal root is the Lean statement below.

Root statement:

```lean
∀ d : ℕ, ∀ lambda ∈ partitions d, ∃ b : (Fin (d + 1) → Fin (d + 1)) → Polynomial ℤ, (∀ mu ∈ partitions d, ∀ k : ℕ, 0 ≤ (b mu).coeff k) ∧ let t : Functions (d + 1)
```

The root declaration is status `open` and is not treated as proved. [#1076122]
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/arxiv-2610.41155.lean#L38-L47) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/arxiv-2610.41155)
Frontier: openNeeded=3, ready=0, reduced=True, settled=False, progress={'open': 4, 'solved': 0, 'closed': False}.

## Reduction tree

Cheapest indexed route. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `arxiv-2610.41155.R1` · `OMA.R_arxiv_2610_41155_R1.main` status `proved` in `reductions/arxiv-2610.41155.R1.lean`. Signature: `H1 → H2 → H3 → type_of% @OMA.S_arxiv_2610_41155.main`. [#993202]

## Open hypotheses

Open leaves on the cheapest frontier path (3). `ready` is the wiki reuse flag, not a checked proof.

- `arxiv-2610.41155.R1.H1` · `OMA.R_arxiv_2610_41155_R1.H1` · [#993173] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/arxiv-2610.41155.R1.lean#L23-L48)
  File `reductions/arxiv-2610.41155.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ d : ℕ, 3 ≤ d → let parts : Finset (Fin (d + 1) → Fin (d + 1)) := Finset.univ.filter fun p => Antitone p ∧ (∑ i, (p i).val) = d ∀ lambda ∈ parts, 2 ≤ (lambda 0).val → (lambda 1).val ≤ 1 → ∃ b : (Fin (d + 1) → Fin (d + 1)) → Polynomial ℤ, (∀ mu ∈ parts, ∀ k : ℕ, 0 ≤ (b mu).coeff…`

- `arxiv-2610.41155.R1.H2` · `OMA.R_arxiv_2610_41155_R1.H2` · [#993174] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/arxiv-2610.41155.R1.lean#L50-L75)
  File `reductions/arxiv-2610.41155.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ d : ℕ, 4 ≤ d → let parts : Finset (Fin (d + 1) → Fin (d + 1)) := Finset.univ.filter fun p => Antitone p ∧ (∑ i, (p i).val) = d ∀ lambda ∈ parts, (lambda 0).val = 2 → 2 ≤ (lambda 1).val → ∃ b : (Fin (d + 1) → Fin (d + 1)) → Polynomial ℤ, (∀ mu ∈ parts, ∀ k : ℕ, 0 ≤ (b mu).coeff…`

- `arxiv-2610.41155.R1.H3` · `OMA.R_arxiv_2610_41155_R1.H3` · [#993175] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/arxiv-2610.41155.R1.lean#L77-L102)
  File `reductions/arxiv-2610.41155.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ d : ℕ, 5 ≤ d → let parts : Finset (Fin (d + 1) → Fin (d + 1)) := Finset.univ.filter fun p => Antitone p ∧ (∑ i, (p i).val) = d ∀ lambda ∈ parts, 3 ≤ (lambda 0).val → 2 ≤ (lambda 1).val → ∃ b : (Fin (d + 1) → Fin (d + 1)) → Polynomial ℤ, (∀ mu ∈ parts, ∀ k : ℕ, 0 ≤ (b mu).coeff…`

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact and does not close an open leaf.

- `OMA.R_arxiv_2610_41155_R1.coeff_prod_X_sub_C_pred` in `reductions/arxiv-2610.41155.R1.lean` status `proved`. `{K : Type*} [Field K] : ∀ (m : ℕ) (f : Fin (m + 1) → K), (∏ s : Fin (m + 1), (Polynomial.X - Polynomial.C (f s))).coeff m = - ∑ s : Fin (m + 1), f s` [#993189]
- `OMA.R_arxiv_2610_41155_R1.filter_lt_eq_Ioi` in `reductions/arxiv-2610.41155.R1.lean` status `proved`. `{n : ℕ} (i : Fin n) : Finset.univ.filter (fun j : Fin n => i < j) = Finset.Ioi i` [#993176]
- `OMA.R_arxiv_2610_41155_R1.mvPoly_int_to_functions_injective` in `reductions/arxiv-2610.41155.R1.lean` status `proved`. `(n : ℕ) : Function.Injective ((algebraMap (MvPolynomial (Option (Fin n)) ℚ) (FractionRing (MvPolynomial (Option (Fin n)) ℚ))).comp (MvPolynomial.map (Int.castRingHom ℚ)))` [#993180]

## Attempts and obstacles

The failure index for target `arxiv-2610.41155` returned no reports.
`arxiv-2610.41155.R1.H1` has ready=false. No reuse proof was compared.
`arxiv-2610.41155.R1.H2` has ready=false. No reuse proof was compared.
`arxiv-2610.41155.R1.H3` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/arxiv-2610.41155.lean` is not in the indexed file list. Leaf proof paths checked: proofs/arxiv-2610.41155.R1.H1.lean, proofs/arxiv-2610.41155.R1.H2.lean, proofs/arxiv-2610.41155.R1.H3.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
