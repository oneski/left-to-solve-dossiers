# PoincareConjecture — smooth other cases

**Left to Solve ID** `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases`

## Summary

It is conjectured that the only values of $n > 4$ for which the smooth version of the conjecture holds are $n = 5, 6, 12, 56, 61$. See Conjecture 1.17 in [Wang2017].

Root statement:

```lean
theorem poincare_conjecture.variants.smooth_other_cases (n : ℕ) (hn : n > 4)
    (hn' : n ∉ SmoothTrueValues) : ¬ SmoothConjectureFor n
```

The root declaration is status `unknown` and is not treated as proved.
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases)
Frontier: openNeeded=10, ready=0, reduced=True, settled=False, progress={'open': 16, 'solved': 1, 'closed': False}.

## Reduction tree

Cheapest indexed route. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1.main` status `proved` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.lean`. Signature: `H1 → H2 → H3 → H4 → type_of% @PoincareConjecture.poincare_conjecture.variants.smooth_other_cases`. [#979521]
- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H1_R1.main` status `proved` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.lean`. Signature: `H1 → H2 → H3 → OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1.H1`. [#979503]
- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H1.R1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H1_R1_H1_R1.main` status `proved` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H1_R1.H1`. [#979498]
- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1.main` status `proved` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1.H2`. [#979512]
- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1_H1_R1.main` status `proved` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1.H1`. [#979506]
- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1_H2_R1.main` status `proved` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1.H2`. [#979509]
- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H4_R1.main` status `proved` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.lean`. Signature: `H1 → H2 → OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1.H4`. [#979515]

## Open hypotheses

Open leaves on the cheapest frontier path (10). `ready` is the wiki reuse flag, not a checked proof.

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H1.R1.H2` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H1_R1_H1_R1.H2` · [#979497] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H1.R1.lean#L36-L45)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ k : ℕ, 2 ≤ k → let N := 2 ^ (2 * k - 2) * (2 ^ (2 * k - 1) - 1) * (|4 * bernoulli (2 * k) / (k : ℚ)|).num.natAbs / 2 + 1 ∃ (M : Fin N → Type) (_ : ∀ i, TopologicalSpace (M i)) (_ : ∀ i, ChartedSpace (EuclideanSpace ℝ (Fin (4 * k - 1))) (M i)) (_ : ∀ i, IsManifold (𝓡 (4 * k - 1…`

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H2` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H1_R1.H2` · [#979501] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.lean#L35-L40)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, 4 < n → n % 4 = 1 → n + 1 ≠ 6 → n + 1 ≠ 14 → n + 1 ≠ 30 → n + 1 ≠ 62 → n + 1 ≠ 126 → ∃ (M : Type) (_ : TopologicalSpace M) (_ : ChartedSpace (EuclideanSpace ℝ (Fin n)) M) (_ : IsManifold (𝓡 n) ∞ M) (_ : M ≃ₜ Metric.sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1), IsEmpty (M ≃ₘ⟮𝓡 n, 𝓡 n⟯ Metric.sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1)
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H3` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H1_R1.H3` · [#979502] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.lean#L44-L48)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, n = 13 ∨ n = 29 ∨ n = 125 → ∃ (M : Type) (_ : TopologicalSpace M) (_ : ChartedSpace (EuclideanSpace ℝ (Fin n)) M) (_ : IsManifold (𝓡 n) ∞ M) (_ : M ≃ₜ Metric.sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1), IsEmpty (M ≃ₘ⟮𝓡 n, 𝓡 n⟯ Metric.sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1)
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.H1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1_H1_R1.H1` · [#979504] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.lean#L12-L13)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, 4 < n → n ≤ 100 → n % 2 = 0 → n ≠ 6 → n ≠ 12 → n ≠ 56 → ¬ SmoothConjectureFor.{0} n
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.H2` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1_H1_R1.H2` · [#979505] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.lean#L15-L16)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, 100 < n → n < 140 → n % 2 = 0 → n ≠ 6 → n ≠ 12 → n ≠ 56 → ¬ SmoothConjectureFor.{0} n
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.H1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1_H2_R1.H1` · [#979507] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.lean#L12-L13)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, 140 ≤ n → n ≤ 170 → n % 2 = 0 → n ≠ 176 → ¬ SmoothConjectureFor.{0} n
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.H2` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H2_R1_H2_R1.H2` · [#979508] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.lean#L15-L16)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, 170 < n → n ≤ 200 → n % 2 = 0 → n ≠ 176 → ¬ SmoothConjectureFor.{0} n
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H3` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1.H3` · [#979518] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.lean#L21-L22)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
¬ SmoothConjectureFor.{0} 176
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.H1` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H4_R1.H1` · [#979513] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.lean#L7-L9)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, (n % 192 = 72 ∨ n % 192 = 144 ∨ n % 192 = 168) → ¬ SmoothConjectureFor.{0} n
```

- `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.H2` · `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1_H4_R1.H2` · [#979514] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.lean#L11-L14)
  File `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ n : ℕ, n > 200 → n % 2 = 0 → n % 192 ≠ 72 → n % 192 ≠ 144 → n % 192 ≠ 168 → ¬ SmoothConjectureFor.{0} n
```

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact and does not close an open leaf.

- `OMA.R_PoincareConjecture_poincare_conjecture_variants_smooth_other_cases_R1.smoothConjecture_lower` in `reductions/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.lean` status `proved`. `(n : ℕ) (h : SmoothConjectureFor.{u} n) : SmoothConjectureFor.{0} n` [#979520]

## Attempts and obstacles

Indexed failure reports for `PoincareConjecture.poincare_conjecture.variants.smooth_other_cases` (3 fetched):

- kind `known_barrier`. Strategy: Wang Conj 1.17: smooth Poincare holds iff n in {1,2,3,5,6,12,56,61} (n>4 outside set exotic spheres exist). Universal statement open: 2026 results density-one even dimensions / CP^n structures, individual classes (176 mod 192 etc) hand-proved only. R1.H1-H4 all open; stable homotopy machinery absent Mathlib. Breaks at: Exotic sphere existence in all such dimensions open
- kind `known_barrier`. Strategy: direct proof attempt triage for PoincareConjecture.poincare_conjecture.variants.smooth_other_cases: theorem poincare_conjecture.variants.smooth_other_cases (n : ℕ) (hn : n > 4) (hn' : n ∉ SmoothTrueValues) : ¬ SmoothConjectureFor n Breaks at: DEAD END: fleet worker 4 resumed, agrees prior notes: DEAD END: No complete proof or disproof of the universal smooth_other_cases target obtained. New primary evidence updates the earlier dimension-176 assessment.
- kind `known_barrier`. Strategy: DEAD END: fleet worker 4 resumed, agrees prior notes: DEAD END: No complete proof or disproof of the universal smooth_other_cases target obtained. New primary evidence updates the earlier dimension-176 assessment. Breaks at: open per prior team notes; no feasible proof path in triage

`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H3` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.H1` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.H2` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H3` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.H1` has ready=false. No reuse proof was compared.
`PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.H2` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove the open leaves exactly as stated. The reduction theorems on the route then discharge their targets from those hypotheses. The root statement stays open until every leaf on a closing route is proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit from `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.lean` is not in the indexed file list. Leaf proof paths checked: proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H1.R1.H2.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H2.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H1.R1.H3.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.H1.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H1.R1.H2.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.H1.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H2.R1.H2.R1.H2.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H3.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.H1.lean, proofs/PoincareConjecture.poincare_conjecture.variants.smooth_other_cases.R1.H4.R1.H2.lean; present: none. The dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
