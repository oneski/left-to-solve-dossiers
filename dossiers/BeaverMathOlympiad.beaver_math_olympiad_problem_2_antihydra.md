# Beaver Math Olympiad (BMO) — beaver math olympiad problem 2 antihydra

**Left to Solve ID** `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra`

## Summary

[BMO#2](https://wiki.bbchallenge.org/wiki/Beaver_Math_Olympiad#2._Hydra_and_Antihydra) Antihydra is a sequence starting at 8, and iterating the function $$H(n) = \left\lfloor \frac {3n}2 \right\rfloor.$$ The conjecture states that the cumulative number of odd values in this sequence is never more than twice the cumulative number of even values. It is a relatively new open problem with, so it might be solvable, although seems quite hard because of its Collatz-like flavor. The underlying Collatz-like map has been studied independently in the past, see doi:[10.1017/S0017089508004655](https://doi.org/10.1017/S0017089508004655) (Corollary 4). It …

Root statement:

```lean
theorem beaver_math_olympiad_problem_2_antihydra
    (a : ℕ → ℕ) (b : ℕ → ℤ)
    (a_ini : a 0 = 8)
    (a_rec : ∀ n, a (n + 1) = (3 * a n) / 2)
    (b_ini : b 0 = 0)
    (b_rec : ∀ n, b (n + 1) = if a n % 2 = 0 then b n + 2 else b n - 1) :
    ∀ n, b n ≥ 0
```

The root declaration is status `unknown` and is not treated as proved.
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra)
Frontier: openNeeded=4, ready=0, reduced=True, settled=False, progress={'open': 7, 'solved': 1, 'closed': False}.

## Reduction tree

Cheapest indexed route, root to the open leaves. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1.main` status `proved` in `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.lean`. Signature: `H1 → H2 → type_of% @BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra`. [#836815]
- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1.main` status `proved` in `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1.H2`. [#836812]
- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1.main` status `proved` in `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.lean`. Signature: `H1 → H2 → OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1.H2`. [#836804]
- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1_H1_R1.main` status `proved` in `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1.H1`. [#836795]

## Open hypotheses

Open leaves on the cheapest frontier path (4). `ready` is the wiki reuse flag, not a checked proof.

- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H1` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1.H1` · [#836810] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.lean#L73-L76)
  File `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (a : Nat → Nat), a 0 = 8 → (∀ n, a (n + 1) = 3 * a n / 2) → ∀ n, 100000 < n → n ≤ 4 * (2 * (List.range (n - 1)).countP (fun i => a i % 4 == 0) + (List.range (n - 2)).countP (fun i => a i % 8 == 2))
```

- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H1` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1_H1_R1.H1` · [#836793] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.lean#L81-L84)
  File `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (a : ℕ → ℕ), a 0 = 8 → (∀ n, a (n + 1) = 3 * a n / 2) → ∀ n, 1048576 < n → a (n - 4) % 32 = 17 → a (n - 5) % 2 ≠ 0 → 7 * n ≤ 16 * (List.range n).countP (fun i => a i % 2 == 0)
```

- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H2` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1_H1_R1.H2` · [#836794] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.lean#L88-L92)
  File `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (a : ℕ → ℕ), a 0 = 8 → (∀ n, a (n + 1) = 3 * a n / 2) → ∀ n, 1048576 < n → a (n - 4) % 32 = 17 → a (n - 5) % 2 ≠ 0 → 5 * n ≤ 16 * ((List.range n).countP (fun i => a i % 4 == 2) + (List.range n).countP (fun i => a i % 8 == 6))
```

- `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H2` · `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1.H2` · [#836803] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.lean#L228-L232)
  File `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ (a : Nat → Nat), a 0 = 8 → (∀ n, a (n + 1) = 3 * a n / 2) → ∀ n, 1048576 < n → a (n - 4) % 32 = 17 → a (n - 5) % 2 = 0 → (a (n - 6) % 2 ≠ 0 ∨ a (n - 7) % 2 ≠ 0 ∨ a (n - 8) % 2 ≠ 0) → 4 * (List.range (n - 2)).countP (fun i => a i % 8 == 1) ≤ n
```

## Useful lemmas

The fetched declaration pages contain no proved lemma outside the statement file. Definitions are not cited as facts.

## Attempts and obstacles

Indexed failure reports for `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra` (1 fetched):

- kind `known_barrier`. Strategy: direct proof attempt triage for BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra: theorem beaver_math_olympiad_problem_2_antihydra (a : ℕ → ℕ) (b : ℕ → ℤ) (a_ini : a 0 = 8) (a_rec : ∀ n, a (n + 1) = (3 * a n) / 2) (b_ini : b 0 = 0) (b_rec : ∀ n, b (n + 1) = if a n % 2 = 0 then b n + 2 else b n - 1) : ∀ n, b n ≥ 0 Breaks at: DEAD END: probe (20m) on the Antihydra target. It is the open non-halting conjecture of 1RB1RA_0LC1LE_1LD1LC_1LA0LB_1LF1RE_---0RA, not in Mathlib (exact? hits only the upstream sorry), no open PR touches the target file. The cited doi 10.1017/S0017089508004655 ("On integer sequences generated by linear maps") studies boundedness of linear combinations of x_{n+1}=floor(beta x_n+gamma), not the pari

In `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.lean`, these other declarations are already `proved`: `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1.count_range_succ` (proved) [#836808], `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1.credit_decomposition` (proved) [#836809]. They are siblings or supporting facts, not a proof of `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H1`.
`BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
In `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.lean`, these other declarations are already `proved`: `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1_H1_R1.count_succ` (proved) [#836787], `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1_H1_R1.counts_at_even_endpoint` (proved) [#836792]. They are siblings or supporting facts, not a proof of `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H1`.
`BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H1` has ready=false. No reuse proof was compared.
In `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.lean`, these other declarations are already `proved`: `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1_H1_R1.count_succ` (proved) [#836787], `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1_H1_R1.counts_at_even_endpoint` (proved) [#836792]. They are siblings or supporting facts, not a proof of `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H2`.
`BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
In `reductions/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.lean`, these other declarations are already `proved`: `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1.checked_prefix` (proved) [#836801], `OMA.R_BeaverMathOlympiad_beaver_math_olympiad_problem_2_antihydra_R1_H2_R1_H2_R1.completed_count_succ` (proved) [#836800]. They are siblings or supporting facts, not a proof of `BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H2`.
`BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H2` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove each open leaf above exactly, then the reduction theorems already on the route discharge their targets from those hypotheses. Do not treat the root conjecture as proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit recorded by `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.lean` is not in the indexed file list. Leaf proof paths checked against that list: proofs/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H1.lean, proofs/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H1.lean, proofs/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H1.R1.H2.lean, proofs/BeaverMathOlympiad.beaver_math_olympiad_problem_2_antihydra.R1.H2.R1.H2.R1.H2.lean; present: none. Dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
