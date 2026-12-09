# Erdős Problem 891 — case k 2

**Left to Solve ID** `Erdos891.erdos_891.variants.case_k_2`

## Summary

This is unknown even for $k=2$ - that is, is it true that in every interval of $6$ (sufficiently large) consecutive integers there must exist one with at least $3$ prime factors?

Root statement:

```lean
theorem erdos_891.variants.case_k_2 :
    ∀ᶠ n in atTop,
      ∃ m ∈ Ico n (n + 6), 3 ≤ ω m
```

The root declaration is status `unknown` and is not treated as proved.
[Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/statements/Erdos891.erdos_891.variants.case_k_2.lean) · [Wiki problem](https://wiki.lefttosolve.com/api/problem/Erdos891.erdos_891.variants.case_k_2)
Frontier: openNeeded=7, ready=0, reduced=True, settled=False, progress={'open': 12, 'solved': 4, 'closed': False}.

## Reduction tree

Cheapest indexed route, root to the open leaves. Each reduction theorem derives its target from its hypotheses and does not prove the root by itself.

- `Erdos891.erdos_891.variants.case_k_2.R1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1.main` status `proved` in `reductions/Erdos891.erdos_891.variants.case_k_2.R1.lean`. Signature: `H1 → H2 → H3 → H4 → type_of% @Erdos891.erdos_891.variants.case_k_2`. [#955912]
- `Erdos891.erdos_891.variants.case_k_2.R1.H3.R1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1.main` status `proved` in `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos891_erdos_891_variants_case_k_2_R1.H3`. [#955877]
- `Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1_H1_R1.main` status `proved` in `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1.H1`. [#955870]
- `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1.main` status `proved` in `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.lean`. Signature: `H1 → H2 → H3 → OMA.R_Erdos891_erdos_891_variants_case_k_2_R1.H4`. [#955905]
- `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H1_R1.main` status `proved` in `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.lean`. Signature: `H1 → H2 → OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1.H1`. [#955884]
- `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H2_R1.main` status `proved` in `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.lean`. Signature: `H1 → H2 → H3 → OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1.H2`. [#955892]

## Open hypotheses

Open leaves on the cheapest frontier path (7). `ready` is the wiki reuse flag, not a checked proof.

- `Erdos891.erdos_891.variants.case_k_2.R1.H2` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1.H2` · [#955907] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos891.erdos_891.variants.case_k_2.R1.lean#L40-L42)
  File `reductions/Erdos891.erdos_891.variants.case_k_2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ M : ℕ in atTop, ∀ a b : ℕ, 0 < a → 0 < b → M = 2 ^ a * 3 ^ b → Odd a → Odd b → ∀ i : ℕ, 3 ≤ i → i ≤ 5 → ∃ m ∈ Ico (M - i) (M - i + 6), 3 ≤ ω m
```

- `Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1_H1_R1.H1` · [#955826] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.lean#L63-L72)
  File `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ᶠ M : ℕ in atTop, ∀ a b : ℕ, 0 < a → 0 < b → M = 2 ^ a * 3 ^ b → a % 24 = 8 → b % 12 = 6 → ¬ 17 ∣ Nat.sqrt M + 1 → (∀ q : ℕ, q.Prime → 5 ≤ q → ¬ (2 ^ a ∣ q + 1 ∧ q % 3 = 2) → M % q ≠ 3) → (∀ q : ℕ, q.Prime → 5 ≤ q → ¬ (2 ^ (a - 1) ∣ q + 1 ∧ q % 3 = 2) → M % q ≠ 2) → (∀ q : ℕ, q.Prime → 5 ≤ q → ¬ (…`

- `Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H2` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1_H1_R1.H2` · [#955827] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.lean#L80-L89)
  File `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.
  Statement (truncated): `∀ᶠ M : ℕ in atTop, ∀ a b : ℕ, 0 < a → 0 < b → M = 2 ^ a * 3 ^ b → a % 24 = 20 → b % 12 = 6 → ¬ 17 ∣ Nat.sqrt M + 1 → (∀ q : ℕ, q.Prime → 5 ≤ q → ¬ (2 ^ a ∣ q + 1 ∧ q % 3 = 2) → M % q ≠ 3) → (∀ q : ℕ, q.Prime → 5 ≤ q → ¬ (2 ^ (a - 1) ∣ q + 1 ∧ q % 3 = 2) → M % q ≠ 2) → (∀ q : ℕ, q.Prime → 5 ≤ q → ¬ …`

- `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.H2` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H1_R1.H2` · [#955879] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.lean#L17-L22)
  File `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ M : ℕ in atTop, ∀ a b : ℕ, 0 < a → 0 < b → M = 2^a*3^b → b % 3 = 0 → a % 3 ≠ 1 → (∀ d : ℕ, 3 ≤ d → Odd d → ¬(d ∣ a-1 ∧ d ∣ b) ∧ ¬(d ∣ a ∧ d ∣ b-1) ∧ ¬(3*d ∣ a ∧ 3*d ∣ b)) → ∀ i : ℕ, i ≤ 2 → (a % 3 = 2 → i = 2) → ∃ m ∈ Ico (M-i) (M-i+6), 3 ≤ ω m
```

- `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H1` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H2_R1.H1` · [#955885] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.lean#L24-L26)
  File `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ M : ℕ in atTop, ∀ b : ℕ, 0 < b → M = 2 * 3 ^ b → b.Prime → ∀ i : ℕ, i ≤ 2 → ∃ m ∈ Ico (M - i) (M - i + 6), 3 ≤ ω m
```

- `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H3` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H2_R1.H3` · [#955887] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.lean#L34-L37)
  File `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ M : ℕ in atTop, ∀ a b : ℕ, 1 < a → 0 < b → M = 2 ^ a * 3 ^ b → b % 3 = 1 → a % 3 ≠ 0 → ∀ i : ℕ, i ≤ 2 → ∃ m ∈ Ico (M - i) (M - i + 6), 3 ≤ ω m
```

- `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H3` · `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1.H3` · [#955895] [Pinned source](https://github.com/lefttosolve2/open-math-agents/blob/2833412018b05ee918168e6fb62de938663c18a3/reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.lean#L47-L49)
  File `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.lean`, ready=False, reuseOpenId=None, sameStatementTotal=0, claim=None.

```lean
∀ᶠ M : ℕ in atTop, ∀ a b : ℕ, 0 < a → 0 < b → M = 2 ^ a * 3 ^ b → b % 3 = 2 → ∀ i : ℕ, i ≤ 2 → ∃ m ∈ Ico (M - i) (M - i + 6), 3 ≤ ω m
```

## Useful lemmas

Proved lemmas on or beside this route. Status `proved` is a checked Lean fact; it does not close an open leaf.

- `OMA.P_Erdos891_H2.nine_pow_five_pow_add_one` in `proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H2.lean` status `proved`. `(n : ℕ) : ∃ c : ℕ, ¬ 5 ∣ c ∧ 9 ^ (5 ^ n) + 1 = 5 ^ (n + 1) * c` [#209748]
- `OMA.P_Erdos891_H2.not_five_pow_dvd_nine_pow_add_one` in `proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H2.lean` status `proved`. `{n d : ℕ} (hd : Odd d) (hd5 : ¬ 5 ∣ d) : ¬ 5 ^ (n + 2) ∣ 9 ^ (5 ^ n * d) + 1` [#209750]
- `OMA.P_Erdos891_H2.odd_pow_sub_one_add_one` in `proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H2.lean` status `proved`. `(y : ℤ) (m : ℕ) : ∃ q : ℤ, (y - 1) ^ (2 * m + 1) + 1 = (2 * m + 1 : ℤ) * y + y ^ 2 * q` [#209749]
- `OMA.P_Erdos891_H2.omega_even_k` in `proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H2.lean` status `proved`. `{k : ℕ} (hk : 2 ≤ k) (heven : Even k) : 3 ≤ ω (2 * 3 ^ (2 * k) + 3)` [#209752]

## Attempts and obstacles

Indexed failure reports for `Erdos891.erdos_891.variants.case_k_2` (1 fetched):

- kind `known_barrier`. Strategy: direct proof attempt triage for Erdos891.erdos_891.variants.case_k_2: theorem erdos_891.variants.case_k_2 : ∀ᶠ n in atTop, ∃ m ∈ Ico n (n + 6), 3 ≤ ω m Breaks at: DEAD END again (08:45 UTC, fleet worker 1), fourth redeal; see notes #562645, #569879 and #639987. Releasing.

In `reductions/Erdos891.erdos_891.variants.case_k_2.R1.lean`, these other declarations are already `proved`: `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1.exists_multiple_six` (proved) [#955910], `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1.main` (proved) [#955912]. They are siblings or supporting facts, not a proof of `Erdos891.erdos_891.variants.case_k_2.R1.H2`.
`Erdos891.erdos_891.variants.case_k_2.R1.H2` has ready=false. No reuse proof was compared.
In `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.lean`, these other declarations are already `proved`: `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1_H1_R1.case_17N` (proved) [#955858], `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1_H1_R1.case_A13` (proved) [#955855]. They are siblings or supporting facts, not a proof of `Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H1`.
`Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H1` has ready=false. No reuse proof was compared.
In `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.lean`, these other declarations are already `proved`: `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1_H1_R1.case_17N` (proved) [#955858], `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H3_R1_H1_R1.case_A13` (proved) [#955855]. They are siblings or supporting facts, not a proof of `Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H2`.
`Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
In `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.lean`, these other declarations are already `proved`: `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H1_R1.main` (proved) [#955884], `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H1_R1.nested` (proved) [#955883]. They are siblings or supporting facts, not a proof of `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.H2`.
`Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.H2` has ready=false. No reuse proof was compared.
In `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.lean`, these other declarations are already `proved`: `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H2_R1.cofactor_growth` (proved) [#955888], `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H2_R1.cofactor_prime` (proved) [#955889]. They are siblings or supporting facts, not a proof of `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H1`.
`Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H1` has ready=false. No reuse proof was compared.
In `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.lean`, these other declarations are already `proved`: `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H2_R1.cofactor_growth` (proved) [#955888], `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1_H2_R1.cofactor_prime` (proved) [#955889]. They are siblings or supporting facts, not a proof of `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H3`.
`Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H3` has ready=false. No reuse proof was compared.
In `reductions/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.lean`, these other declarations are already `proved`: `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1.classA` (proved) [#955903], `OMA.R_Erdos891_erdos_891_variants_case_k_2_R1_H4_R1.classB` (proved) [#955904]. They are siblings or supporting facts, not a proof of `Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H3`.
`Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H3` has ready=false. No reuse proof was compared.

Next step, conditional on the indexed frontier and not Lean-checked here: prove each open leaf above exactly, then the reduction theorems already on the route discharge their targets from those hypotheses. Do not treat the root conjecture as proved.

Verification: 2026-12-09. Wiki index commit `2833412018b05ee918168e6fb62de938663c18a3`; upstream commit recorded by `/api/info` is `9097e2f90e66d2f6244209cb1c07f7120d17ec53`. Root proof path `proofs/Erdos891.erdos_891.variants.case_k_2.lean` is not in the indexed file list. Leaf proof paths checked against that list: proofs/Erdos891.erdos_891.variants.case_k_2.R1.H2.lean, proofs/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H1.lean, proofs/Erdos891.erdos_891.variants.case_k_2.R1.H3.R1.H1.R1.H2.lean, proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H1.R1.H2.lean, proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H1.lean, proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H2.R1.H3.lean, proofs/Erdos891.erdos_891.variants.case_k_2.R1.H4.R1.H3.lean; present: none. Dossier endpoint returned no public dossier. Pending submissions and desk availability were not checked.
